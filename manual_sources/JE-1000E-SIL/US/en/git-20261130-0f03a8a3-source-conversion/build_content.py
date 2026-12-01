"""Bind the JE-1000E-SIL US transcription to shared Web components.

Run from the repository root:

    python manual_sources/JE-1000E-SIL/US/en/git-20261130-0f03a8a3-source-conversion/build_content.py

``source/transcription.json`` is the reviewed line-by-line text of the
authoritative raster PDF (physical pages 2 and 4-24). This module decides
which shared component carries each printed block, in printed order, and
writes ``source/en/content.json`` for ``rebuild.py``.

Plain copy, callouts, specification tables and embedded-label figures are
built here from transcription lines. Complex components of the published
page (symbol tables, FCC, inbox, LCD tables, power operation, live-label
installation/UPS/charging figures, troubleshooting, warranty, App download)
are reused from ``source/reused_components.json`` as layout templates: every
transcription line they carry is claimed here and must occur in the reused
component, after the recorded corrections. Every transcription line must be
bound exactly once; ``validate_source.py`` re-checks the rendered HTML.
"""
from __future__ import annotations

from copy import deepcopy
from html import escape
import json
from pathlib import Path
import re
import sys
import unicodedata

from bs4 import BeautifulSoup

PACKAGE = Path(__file__).resolve().parent
ROOT = next(parent for parent in PACKAGE.parents if (parent / "build.py").is_file())
sys.path.insert(0, str(ROOT))

from tools.component_specs.adapters import web_callout_classes  # noqa: E402
from tools.component_specs.app import app_inline_control_component_spec  # noqa: E402
from tools.component_specs.callout import callout_component_spec  # noqa: E402
from tools.component_specs.reference_figure import reference_figure_component_spec  # noqa: E402
from tools.component_specs.spec_table import spec_table_component_spec  # noqa: E402
from tools.manual_ir.components import component_flow_node  # noqa: E402
from tools.web.composite_hashing import reference_source_fragment_sha256  # noqa: E402
from tools.web.frozen_ai_flow import node, root, table, text  # noqa: E402
from tools.web.frozen_ai_table_components import _spec_carrier  # noqa: E402

LANGUAGE = "en"
SOURCE_SHA256 = "0f03a8a32c0b57aa77bf202e255f21a346c364ee55b3da9bc29313f1586e91e5"

# Corrections applied to the reused templates so they follow the new PDF.
# (component key, text in the published page, text printed in the PDF, physical page)
# Strings are matched in the JSON serialization of the reused node.
CORRECTIONS: list[tuple[str, str, str, int]] = [
    ("troubleshooting", r'line\">In high temperature condition:</div>',
     r'line\"><strong>In high temperature condition:</strong></div>', 19),
    ("troubleshooting", r'line\">In low temperature condition:</div>',
     r'line\"><strong>In low temperature condition:</strong></div>', 19),
    ("troubleshooting", "open-circuit voltage (Voc) of the connected solar panel. The product allows a maximum DC "
     "input voltage of 56V.</div>",
     "open-circuit voltage (V<sub>oc</sub>) of the connected solar panel. The product allows a maximum DC "
     "input voltage of 56V.</div>", 19),
]


def attrs(css: str) -> dict:
    return {"html": {"attributes": {"class": css}}}


def norm(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKC", value).casefold())


class Lines:
    """Transcription lookup that records every bound id, so coverage is total."""

    def __init__(self) -> None:
        source = json.loads((PACKAGE / "source/transcription.json").read_text(encoding="utf-8"))
        self.rows = {line["id"]: line for page in source["pages"] if page["web"] for line in page["lines"]}
        self.used: list[str] = []

    def __call__(self, key: str) -> str:
        if key in self.used:
            raise ValueError("transcription line bound twice: " + key)
        self.used.append(key)
        return self.rows[key]["text"].replace("^1", "¹")

    def claim(self, keys: list[str], carrier: dict, name: str) -> None:
        """Bind lines a reused component already carries; prove each one is there."""
        corpus = norm(" ".join(_strings(carrier)))
        for key in keys:
            value = self(key)
            if self.rows[key].get("kind") != "artwork-label" and norm(value) not in corpus:
                raise ValueError(f"{name}: reused component lacks transcription line {key}")

    def inline(self, key: str) -> list[dict]:
        """Text children with printed bold spans as strong and V_oc as subscript."""
        value = self(key)
        children: list[dict] = []
        for part in re.split(r"(\*\*.+?\*\*)", _mark(value, self.rows[key].get("strong", []))):
            if not part:
                continue
            if part.startswith("**"):
                children.append(node("strong", [text(part[2:-2])]))
                continue
            for index, piece in enumerate(part.split("V_oc")):
                if index:
                    children += [text("V"), node("subscript", [text("oc")])]
                if piece:
                    children.append(text(piece))
        return children


def _strings(value: object) -> list[str]:
    """String values of a reused spec in order (keys excluded), HTML reduced to text."""
    if isinstance(value, str):
        return [BeautifulSoup(value, "html.parser").get_text(" ")]
    if isinstance(value, dict):
        return [s for item in value.values() for s in _strings(item)]
    if isinstance(value, list):
        return [s for item in value for s in _strings(item)]
    return []


def _mark(value: str, spans: list[str]) -> str:
    for span in spans:
        value = value.replace(span, f"**{span}**", 1)
    return value


T = Lines()


# --- flow helpers -----------------------------------------------------------

def p(key: str) -> dict:
    return node("paragraph", T.inline(key))


def para(key: str) -> dict:
    return root(p(key))


def strong_para(key: str) -> dict:
    return root(node("paragraph", [node("strong", [text(T(key))])]))


def heading(key: str, level: int, anchor: str | None = None) -> dict:
    return root(node("heading", [text(T(key))], level=level, **({"anchor": anchor} if anchor else {})))


def items(keys: list[str]) -> list[dict]:
    return [node("list_item", [p(k)]) for k in keys]


def bullets(keys: list[str]) -> dict:
    return root(node("list", items(keys), ordered=False))


def group(children: list[dict], css: str | None = None) -> dict:
    flat = [deepcopy(c) for b in children for c in (b["children"] if b["kind"] == "root" else [b])]
    for item in flat:
        item.pop("schema_version", None)
    return root(node("group", flat, role="container", **({"presentation": attrs(css)} if css else {})))


def fragment_sha256(ref: str, reference_id: str, alt: str) -> str:
    """The shared renderer's source-fragment hash of a captionless semantic image."""
    soup = BeautifulSoup("", "html.parser")
    semantic = soup.new_tag("div", attrs={"class": "hb-reference-semantic",
                                          "data-reference-id": f"{reference_id}.semantic"})
    semantic.append(soup.new_tag("img", attrs={"alt": alt, "class": "hb-reference-art", "src": ref}))
    return reference_source_fragment_sha256(
        component={"id": reference_id, "image_key": reference_id, "captions_embedded": True},
        semantic=semantic, caption_labels=[], composite_locale=None)


def figure(ref: str, reference_id: str, page: int, label_keys: list[str], label: str) -> dict:
    """Complete native panel; printed labels stay in the art, its alt and metadata."""
    labels = [T(key) for key in label_keys]
    alt = label + (": " + " / ".join(labels) if labels else "")
    spec = reference_figure_component_spec(
        reference_id=reference_id, accessibility_label=alt, caption_mode="embedded",
        captions=(), adjacent_copy=None, source_art_ref=ref, source_art_locale_policy="exact",
        source_fragment_sha256=fragment_sha256(ref, reference_id, alt),
        source_ref=f"native-pdf/page-{page}/{reference_id}", language=LANGUAGE, image_key=reference_id,
        metadata={"embedded_labels": labels, "physical_page": page},
    )
    return component_flow_node(spec, carrier_flow=(root(node("image", source=ref, alt=alt)),), root=True)


def leaves(item: dict) -> list[str]:
    if item.get("kind") == "text":
        return [item["text"].strip()] if item["text"].strip() else []
    return [part for child in item.get("children", []) for part in leaves(child)]


def callout(label_key: str, body: list[dict], *, variant: str, page: int) -> dict:
    """The shared HB-CALLOUT-STRIP carrier with the printed label and body order."""
    label = T(label_key)
    list_items = [" ".join(leaves(item)) for block in body if block["kind"] == "list" for item in block["children"]]
    spec = callout_component_spec(label=label, body="\n".join(part for b in body for part in leaves(b)),
                                  items=list_items, variant=variant, language=LANGUAGE,
                                  source_ref=f"native-pdf/page-{page}/{label_key}")
    carrier = table([[node("table_cell", [text(label)], header=False, presentation=attrs("manual-callout-label")),
                      node("table_cell", body, header=False, presentation=attrs("manual-callout-body"))]],
                    css_class=f"manual-callout-table {web_callout_classes(spec)['table']}")
    return root(component_flow_node(spec, carrier_flow=[carrier]))


def callout_list(label_key: str, keys: list[str], *, variant: str, page: int) -> dict:
    return callout(label_key, [node("list", items(keys), ordered=False)], variant=variant, page=page)


REUSED = {row["key"]: row for row in json.loads(
    (PACKAGE / "source/reused_components.json").read_text(encoding="utf-8"))["components"]}


def reused(key: str, lines: list[str]) -> dict:
    data = deepcopy(REUSED[key]["node"])
    dumped = json.dumps(data, ensure_ascii=False)
    for name, old, new, _page in CORRECTIONS:
        if name == key:
            if old not in dumped:
                raise ValueError(f"{key}: correction source text not found: {old}")
            dumped = dumped.replace(old, new)
    data = json.loads(dumped)
    T.claim(lines, data["component_spec"], key)
    data["schema_version"] = "manual-flow/v2"
    return data


# --- chapters ---------------------------------------------------------------

def preface() -> list[dict]:
    head = root(node("heading", [
        node("inline_group", [text(T("pre.region"))], presentation=attrs("hb-preface-region")),
        text(" "), node("inline_group", [text(T("pre.h"))]),
    ], level=1, anchor="preface", presentation=attrs("hb-preface-heading")))
    return [head, group([para(f"pre.p{i}") for i in range(1, 5)], "hb-preface-prose")]


def nested_item(key: str, subs: list[str]) -> dict:
    return node("list_item", [p(key), node("list", items(subs), ordered=False)])


def safety() -> list[dict]:
    lead = callout("safety.warn.label", [p("safety.warn.lead")], variant="warning", page=4)
    columns = group([group([bullets([f"safety.l{i}" for i in range(1, 7)])]),
                     group([bullets([f"safety.l{i}" for i in range(7, 12)])])], "hb-safety-columns")
    left = [node("list_item", [p("opi.l1")]), node("list_item", [p("opi.l2")]),
            nested_item("opi.l3", ["opi.l3a", "opi.l3b"]), nested_item("opi.l4", ["opi.l4a", "opi.l4b"]),
            *items([f"opi.l{i}" for i in range(5, 14)])]
    right = [bullets(["opi.l14", "opi.l15", "opi.l16"]), strong_para("opi.ground.h"), bullets(["opi.ground"]),
             strong_para("opi.gwarn.h"), bullets(["opi.gwarn"])]
    operating = group([group([root(node("list", left, ordered=False))]), group(right)], "hb-safety-columns")
    danger = callout("danger.label", [p("danger.p1"), p("danger.p2")], variant="danger", page=5)
    return [heading("safety.h", 1, "safety"), strong_para("safety.banner"), lead, columns,
            heading("opi.h", 2), heading("opi.save", 3), operating, danger,
            heading("maint.h", 2), para("maint.p")]


def symbols() -> list[dict]:
    signal = ["sym.th1", "sym.th2"] + [k for i in range(1, 5) for k in (f"sym.s{i}", f"sym.s{i}.m")]
    return [heading("sym.h", 1, "symbols"), reused("symbol-signal", signal),
            reused("symbol-icon", [f"sym.i{i}" for i in range(1, 8)] + ["fig.sym.li"])]


def fcc() -> list[dict]:
    """The printed FCC mark heads this block. The shared HB-SPECIAL-FCC section keeps an
    "FCC" h1 for navigation and assistive technology only; its CSS never paints it."""
    keys = ["fcc.o1", "fcc.o2", "fcc.o3", "fcc.note", "fcc.p2", "fcc.p3", "fcc.m1", "fcc.m2", "fcc.m3", "fcc.m4",
            "fcc.mod"]
    return [root(node("heading", [text("FCC")], level=1, anchor="fcc")), reused("fcc", keys)]


def inbox() -> list[dict]:
    return [heading("box.h", 1, "inbox"),
            reused("inbox", ["box.c1", "box.c2", "box.c3", "box.c4", "box.tip.label", "box.tip"])]


def overview() -> list[dict]:
    return [heading("ov.h", 1, "overview"),
            figure("assets/overview.png", "overview", 6, [f"fig.ov.{i}" for i in range(1, 12)],
                   "Product overview")]


def lcd() -> list[dict]:
    rows = ["lcd.n1", "lcd.d1", "lcd.n2a", "lcd.n2b", "lcd.d2", "lcd.n3", "lcd.d3", "lcd.n4a", "lcd.d4a",
            "lcd.n4b", "lcd.d4b", "fig.lcd.icons", "lcd.n5a", "lcd.n5b", "lcd.d5"]
    rows += [k for i in range(6, 13) for k in (f"lcd.n{i}", f"lcd.d{i}")]
    return [heading("lcd.h", 1, "lcd"),
            figure("assets/lcd_map.png", "lcd-map", 7, ["fig.lcd.map"], "LCD screen"),
            reused("lcd-icons", rows)]


def operations() -> list[dict]:
    power = ["ops.on", "ops.on.d", "ops.off", "ops.off.d", "ops.3s", "ops.standby", "ops.standby.d",
             "ops.standby.n"]
    modes = [f"lm.s{s}" for s in (1, 2)] + [f"lm.s{s}.{k}{i}" for s in (1, 2) for i in (1, 2, 3) for k in ("a", "d")]
    return [heading("ops.h", 1, "operations"), heading("ops.power.h", 2), reused("power-operation", power),
            heading("ops.lcd.h", 2), reused("lcd-mode", modes)]


def ups() -> list[dict]:
    warning = callout("ups.warning.label", [p("ups.w1"), p("ups.w2"),
                                            node("list", items(["ups.w2.i1", "ups.w2.i2", "ups.w2.i3"]),
                                                 ordered=False), p("ups.w3")], variant="warning", page=10)
    return [heading("ups.h", 1, "ups"), para("ups.intro"),
            reused("ups-figure", ["ups.step1", "ups.step2", "ups.step3"]),
            para("ups.p1"), para("ups.p2"), para("ups.p3"),
            callout_list("ups.caution.label", ["ups.c1", "ups.c2", "ups.c3", "ups.c4"], variant="caution", page=10),
            warning]


def installation() -> list[dict]:
    return [heading("inst.h", 1, "installation"),
            callout_list("inst.caution.label", ["inst.c1", "inst.c2"], variant="caution", page=11),
            heading("stand.h", 2), para("stand.p"),
            reused("stand-preparation", ["stand.prep"]),
            figure("assets/stand_result.png", "stand-result", 11, [], "Product installed on the vertical stand"),
            reused("stand-1", ["stand.1"]), reused("stand-2", ["stand.2"]), reused("stand-3", ["stand.3"]),
            heading("wall.h", 2), para("wall.p"),
            figure("assets/wood_result.png", "wood-result", 12, ["fig.wall.stud"],
                   "Product mounted on a wooden wall"),
            heading("wood.h", 3),
            reused("wood-prepare", ["wood.prep", "wood.sold"]), reused("wood-1", ["wood.1"]),
            reused("wood-2-3", ["wood.2", "wood.3", "wood.3.stud"]),
            reused("wood-4-5", ["wood.4", "wood.4.stud", "wood.5", "wood.5.stud", "wood.5.gap"]),
            reused("wood-6", ["wood.6"]),
            heading("conc.h", 3),
            reused("concrete-prepare", ["conc.prep", "conc.sold"]), reused("concrete-1", ["conc.1"]),
            reused("concrete-2", ["conc.2"]),
            reused("concrete-3-4", ["conc.3", "conc.4", "conc.4.depth", "conc.4.dia", "conc.4.gap"]),
            reused("concrete-5-6", ["conc.5", "conc.6", "conc.6.depth", "conc.6.dia"]),
            reused("concrete-7-8", ["conc.7", "conc.8"])]


def connections() -> list[dict]:
    return [heading("conn.h", 1, "connections"), heading("conn.bp.h", 2), para("conn.p"),
            figure("assets/battery.png", "battery-pack", 16, [], "Jackery FridgeGuard connected to a battery pack"),
            callout_list("conn.caution.label", ["conn.c1"], variant="caution", page=16)]


def maintenance() -> list[dict]:
    return [heading("mnt.h", 1, "maintenance"), para("mnt.p"),
            figure("assets/maintenance.png", "filter", 17, ["fig.mnt.filter"], "Filter cleaning"),
            callout_list("mnt.tip.label", ["mnt.t1", "mnt.t2"], variant="tip", page=17)]


def charging() -> list[dict]:
    return [heading("chg.h", 1, "charging"), para("chg.p1"), para("chg.p2"), strong_para("chg.first"),
            callout_list("chg.note.label", ["chg.n1", "chg.n2"], variant="note", page=17),
            figure("assets/ac.png", "ac-charging", 17, [], "Charging via AC wall outlet"),
            callout_list("chg.caution.label", ["chg.c1"], variant="caution", page=18),
            heading("solar.h", 2), para("solar.p"),
            reused("solar-figure", ["fig.solar.dc", "solar.panel", "solar.sold"]), para("solar.voc"),
            heading("car.h", 2), para("car.p"),
            reused("car-figure", ["fig.car.dc", "car.vehicle", "car.sold"])]


def troubleshooting() -> list[dict]:
    keys = ["ts.th1", "ts.th2", "ts.c1", "ts.r1", "ts.c2", "ts.r2", "ts.c3", "ts.r3", "ts.c4"]
    keys += [f"ts.r4.{i}" for i in range(1, 6)] + ["ts.c5"] + [f"ts.r5.{i}" for i in range(1, 4)]
    keys += ["ts.c6", "ts.r6", "ts.c7", "ts.r7.1", "ts.r7.2", "ts.c8", "ts.r8.h"]
    keys += [f"ts.r8.{i}" for i in range(1, 6)] + ["ts.r9.h"] + [f"ts.r9.{i}" for i in range(1, 6)]
    return [heading("ts.h", 1, "troubleshooting"), para("ts.p"), reused("troubleshooting", keys)]


def spec_table(title_key: str, prefix: str, count: int) -> dict:
    title = T(title_key)
    rows = [(T(f"{prefix}{i}.l"), T(f"{prefix}{i}.v")) for i in range(1, count + 1)]
    spec = spec_table_component_spec(section_title=title, rows=rows, source_ref=f"native-pdf/page-20/{prefix}",
                                     language=LANGUAGE)
    return component_flow_node(spec, carrier_flow=_spec_carrier(title, rows), root=True)


def specifications() -> list[dict]:
    return [heading("spec.h", 1, "specifications"), spec_table("spec.g.h", "spec.g", 7),
            spec_table("spec.i.h", "spec.i", 2), spec_table("spec.o.h", "spec.o", 4),
            spec_table("spec.e.h", "spec.e", 2), para("spec.fn")]


def storage() -> list[dict]:
    return [heading("stor.h", 1, "storage"),
            group([para("stor.p1"), bullets(["stor.l1", "stor.l2", "stor.l3"]), para("stor.p2")], "hb-text-panel")]


def warranty() -> list[dict]:
    """Printed title pills become headings; the shared cards carry the copy."""
    return [heading("war.h", 1, "warranty"),
            reused("warranty-lead", ["war.lead", "war.note"]),
            heading("war.lim.h", 2), reused("warranty-limited", ["war.lim1", "war.lim2"]),
            heading("war.per.h", 2),
            reused("warranty-years", [f"war.y{n}.{k}" for n in (1, 2) for k in "nutb"]),
            heading("war.rep.h", 2), reused("warranty-repair", ["war.rep"]),
            heading("war.orig.h", 2), reused("warranty-original", ["war.orig"]),
            heading("war.excl.h", 2),
            reused("warranty-exclusions", ["war.excl.lead"] + [f"war.excl{i}" for i in range(1, 5)]),
            heading("war.int.h", 2), reused("warranty-interpretation", ["war.int"])]


def app() -> list[dict]:
    before, after = T("app.s21").split(" [+] ")
    plus = app_inline_control_component_spec(
        accessibility_label="+", paragraph_html=f"{escape(before)} <strong>+</strong> {escape(after)}",
        paragraph_text=f"{before} + {after}", source_ref="native-pdf/page-22/add-button", language=LANGUAGE,
        metadata={"visual_recovery": "printed-plus-button"})
    plus_carrier = node("paragraph", [text(before + " "), node("strong", [text("+")]), text(" " + after)])
    bound = callout("app.n1.label", [p("app.n1"), node("list", items(["app.n1.i1", "app.n1.i2"]), ordered=False)],
                    variant="note", page=23)
    return [heading("app.h", 1, "app"),
            heading("app.dl.h", 2), reused("app-download", ["fig.app.badges", "app.dl.p1", "app.dl.p2"]),
            heading("app.add.h", 2), root(component_flow_node(plus, carrier_flow=(plus_carrier,))),
            para("app.s22"),
            figure("assets/app_1_2.png", "app-add-device", 22, ["fig.app.12"], "App screenshots"),
            figure("assets/app_power.png", "app-power-button", 22, ["fig.app.power"], "Main Power Button"),
            para("app.s23"), bound, para("app.s24"),
            callout("app.n2.label", [p("app.n2")], variant="note", page=23),
            para("app.s25"),
            figure("assets/app_3_5.png", "app-wifi", 23, ["fig.app.35"], "App screenshots"),
            para("app.shots"),
            callout("app.n3.label", [p("app.n3")], variant="note", page=23),
            heading("app.unbind.h", 2), para("app.unbind"),
            heading("app.notes.h", 2), heading("app.n41.h", 3), bullets(["app.n41"]),
            heading("app.n42.h", 3), bullets(["app.n42"])]


def contact() -> list[dict]:
    return [heading("contact.h", 1, "contact"), para("contact.addr"), para("contact.phone"),
            para("contact.email"), para("contact.web"),
            figure("assets/contact_qr.png", "contact-qr", 24, [], "Jackery contact QR code")]


CHAPTERS = (
    ("preface", "US IMPORTANT", preface, [2]),
    ("safety", "IMPORTANT SAFETY INFORMATION", safety, [4, 5]),
    ("symbols", "MEANING OF SYMBOLS", symbols, [5]),
    ("fcc", "FCC", fcc, [5]),
    ("inbox", "WHAT'S IN THE BOX", inbox, [6]),
    ("overview", "PRODUCT OVERVIEW", overview, [6]),
    ("lcd", "LCD SCREEN", lcd, [7, 8]),
    ("operations", "OPERATIONS", operations, [9]),
    ("ups", "UNINTERRUPTIBLE POWER SUPPLY (UPS)", ups, [10]),
    ("installation", "INSTALLATION", installation, [11, 12, 13, 14, 15, 16]),
    ("connections", "CONNECTIONS", connections, [16]),
    ("maintenance", "MAINTENANCE", maintenance, [17]),
    ("charging", "CHARGING", charging, [17, 18]),
    ("troubleshooting", "TROUBLESHOOTING", troubleshooting, [19]),
    ("specifications", "SPECIFICATIONS", specifications, [20]),
    ("storage", "STORAGE", storage, [20]),
    ("warranty", "WARRANTY", warranty, [21]),
    ("app", "APP SETUP", app, [22, 23]),
    ("contact", "JACKERY INC.", contact, [24]),
)


def build() -> dict:
    chapters = [{"id": cid, "title": title, "physical_pages": pages, "nodes": make()}
                for cid, title, make, pages in CHAPTERS]
    missing = [k for k in T.rows if k not in T.used]
    if missing:
        raise ValueError("transcription lines not bound: " + ", ".join(missing))
    return {"model": "JE-1000E-SIL", "region": "US", "language": LANGUAGE,
            "title": "Jackery FridgeGuard User Manual", "source_sha256": SOURCE_SHA256,
            "chapters": chapters}


def main() -> None:
    content = build()
    path = PACKAGE / "source/en/content.json"
    path.write_text(json.dumps(content, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"chapters": len(content["chapters"]), "lines": len(T.used)}))


if __name__ == "__main__":
    main()
