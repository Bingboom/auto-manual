# Differences from the published page (git-20261104-9d3b811e)

The published page was projected from the `.ai` master (SHA-256 `9d3b811e…`) through phase2 data. This edition follows the current single-language PDF (`0f03a8a3…`). Physical page numbers refer to that PDF.

## Copy

| PDF p. | Published page | This edition (as printed) |
| --- | --- | --- |
| 10 | UPS CAUTION had three items | Fourth item added: "The UPS function works only when a single unit is connected directly to a wall outlet.Do not connect multiple portable power stations in series (cascade connection). In a cascaded setup, the UPS function will not operate: the unit may fail to switch over" |
| 18 | "…Ensure that the open-circuit voltage (Voc) of the connected solar panels is within the Jackery DC Input Module's DC input voltage range (16V–60V)…" | "It is recommended to use the Jackery solar panel to charge the Jackery FridgeGuard. Ensure that the open-circuit voltage (V<sub>oc</sub>) of the solar panel falls within the Jackery FridgeGuard's DC input voltage range (36.8V-56V). Jackery is not responsible for any losses caused by using solar panels from other brands." |
| 17 | Heading "CHARGING VIA AC WALL OUTLET" | Removed: the PDF prints no such heading (AC picture and CAUTION follow the Note directly) |
| 17 | Callout label "NOTE" | "Note" |
| 18 | "…poor contact, or device malfunction." | "…or device malfunction" (no period, as printed) |
| 5 | "…outdoors,e.g. Home RVs…" one line | "…outdoors， e.g. Home RVs…" (full-width comma) and the "※ This device is not waterproof…" sentence on its own line |
| 4 | "Charging temperature: -4°F to 113°F (-20°C to 45°C )" | "…(-20°C to 45°C );" |
| 17 | "**Clean the filter regularly:**" | "**Clean the filter regularly**：" (full-width colon, not bold) |
| 20 | "AC Output in Bypass Mode①" / "① The product can…" | "AC Output in Bypass Mode¹" / "1.The product can…"; AC Output value keeps its printed line break |
| 2 | Heading "IMPORTANT" | "US IMPORTANT" with the printed region badge |
| 10 | UPS explanation as one paragraph | Three printed paragraphs |
| 19 | FF sub-headings plain, "(Voc)" | "In high/low temperature condition:" bold, "(V<sub>oc</sub>)" |
| 24 | No contact chapter | JACKERY INC., address, phone (US), e-mail, website and QR |

## Artwork

- p11 vertical-stand result picture and p12 wall-mounted result picture ("wood stud") were missing; added as complete raster crops of the native panels.
- p24 contact QR added (raster crop).
- Symbol table glyphs now bind the shared FridgeGuard-family vector variants (as JBP-1000B-SIL); the FCC mark is the shared SVG.
- All other artwork is byte-identical to the published page.

## Unchanged

Everything else (safety, symbols, FCC, inbox, LCD table, operations, installation steps, connections, maintenance, troubleshooting, specifications, storage, warranty, App setup) matches the PDF word for word; `validate_source.py` proves it line by line.
