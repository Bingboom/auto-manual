# JE-1000F JP — content changes against the replaced page and Web layout decisions

Source: 「【Jackery ポータブル電源 1000 New】说明书-JP.pdf」 (16-0102-000373, V2, SHA-256 `f6570286…`). Replaced page:
`manual_sources/JE-1000F/JP/ja/git-20260930-d88b32fe-jp-reviewed` (reviewed v23 DOM of the 2026-06-05 V1.0 PDF), route
`JE-1000F/JP/ja/md`, `manual_je1000f_jp.md`. Physical PDF page numbers are given as p<N> (printed number = N − 2).

## Content changes against the replaced page

Measured line by line (NFKC, whitespace-insensitive): 524 of the 575 Web lines of this transcription already occur on the
replaced page; the rest, and the replaced page's copy that is not in this PDF, are:

| PDF page | Change |
| --- | --- |
| p4 | Recycling box gains the third column panel of this edition (電池および蓄電池… three paragraphs, second crossed-bin mark). Present on the old page in a different layout; now as printed. |
| p10 | LCD ① Wi-Fi / ② Bluetooth states now 「接続済。」「…準備ができました。」「…接続解除済。」 (old: 接続されています / 接続の準備中です / 切断されています). |
| p10 | LCD ⑦ UPS機能: bypass-mode wording in three lines (点灯時：…バイパスモード… / 商用電源が突然停電した場合、製品は10ミリ秒以内に… / 消灯時：…内蔵バッテリーから給電されます。) replaces the パススルー充電 wording. |
| p10 | LCD ⑬: 「…を介して充電されています。」 (old 「充電されます。」). |
| p11 | LCD ⑮ battery-saving description: 「バッテリー節約モードが有効になると、充電および放電の制限が適用され、…」 (old 「…設定時は、バッテリー残量が既定値に設定されるため、…」). |
| p11 | LCD ㉑ lead line: 「ACまたはDC/USB出力ボタンを押して出力をオンにしたとき：」 (old 「ACまたはDC出力をACまたはDC/USB電源ボタンを押してオンにしたとき：」). |
| p11 | LCD ⑳ discharge timer states printed with bold オン：/オフ： and the line 「本設定は、デバイスの電源を切ると保持されません。」 as printed. |
| p20 | Car-charging lead: second line 「（車載充電入力：11V～16V、最大 8A）」 as printed (old 「最大8A」). |
| p22 | Size 「約 314 x 201 x 233.5 mm (約10.6 kg）」 (old 「約314 × 201 × 236 mm」). |
| p22 | Cycle life 「…充放電後も初期容量の70％以上を維持」 (old 「容量の70％」). |
| p22 | Input pass-through row 「パススルー①：100V-120V~ 50Hz/60Hz，最大15A」; old footnote ① 「この数値は最大充電電力の参考値です…」 removed (not in this PDF); old ② pass-through footnote is now ①. |
| p22 | Output table as printed: 3×ACポート / AC出力（パススルー）① 「100V-120V~ 50Hz/60Hz，最大15A」 (old 「…最大1500W」) / USB-C 30Wポート / USB-C 100Wポート (old one 「2×USB-Cポート」 row) / 1×USB-Aポート / シガーソケット出力. |
| p25 | App section headings carry the printed 「1.」「2.」「3.」「4.」 numbering; 2.1 keeps the inline 「+」 control. |
| p8–p26 | All artwork is replaced by complete panels of this PDF (or byte-identical reuse where the content is the same), see `asset_decisions.json`. |

Everything else (charging plan / TOU / battery-saving / charging-power-limit LCD rows, USB-C PS3 and IEC 62368-1 caution,
emergency fast charge, two-DC-input solar rules, warranty, App manual, UPS cautions, energy-saving table) was already on
the replaced page in an older wording or layout; it now follows this PDF line by line.

## Deliberate Web layout differences from the printed manual

Wording is never changed. These are layout decisions only.

1. Cover (p1), paper TOC (p2) and back cover App text/badges/QR (p27) are not on the Web page; printed page numbers are dropped.
2. Chapter titles are shared h2 strips and ● subsection titles shared h3 headings; 緊急急速充電モード： and the App 4.1–4.3 lead lines are h4.
3. The 絵表示について box prints no header row; the shared HB-TABLE-SYMBOL-SIGNAL draws its 表示/意味 header and HB-TABLE-SYMBOL-ICON its 記号/意味 header (component chrome, not source text). 説明 and ヒント rows carry no triangle, as printed.
4. The 絵表示の説明 table keeps both printed columns (5 + 5 rows). Every symbol is the canonical file of its operator-confirmed shared symbol group; four canonicals differ from the printed glyph beyond 2% and are released through their listed captions (same as JE-1000G JP).
5. Each pictogram row of the 警告/注意 grids (p4–p5) becomes one HB-CALLOUT-STRIP with the band label; the row pictogram is not repeated, and the two-column grids read left column then right column. The row titles are printed in the regular face in this edition and stay regular.
6. The recycling box (Li-ion 32 and two crossed-bin marks) and the 省エネモード port table are declared plain tables (`shared_component_exceptions`); the default-setting cell keeps its two-row span.
7. The inline 12H mark printed in the 省エネモード note is a native vector icon inline in the text.
8. In-panel body copy (standby bubble, 前提 pills, 50Hz/60Hz text box, LED mode line and step texts, UPS bubble, energy-saving text, table and notes) is native Web text next to the panel art; the art keeps its button labels, captions and step numbers.
9. The ①–③ in-box card numbers are not repeated (the shared inbox card carries no marker; card order kept).
10. The 1–25 number column of the LCD table is the shared numbered HB-TABLE-LCD-ICON (㉒ repeated on the 低温インジケーター row as printed); ⑮'s sub-note sits under its name.
11. The key-combination, auto-resume and LCD-screen tables are HB-TABLE-KEY-COMBINATIONS, HB-TABLE-AUTO-RESUME and HB-TABLE-LCD-MODE; the plus sign and clock glyph are component chrome.
12. Warranty titled cards are a heading (the printed pill) plus HB-WARRANTY-SECTION; the lead, 免責事項 and contact panels are the shared hb-text-panel. Leading 「・」 bullets are carried by the list marker.
13. 備考 / ご注意 / 説明 side boxes become HB-CALLOUT-STRIP note / caution with the printed label.
14. Figure captions and leader labels printed inside panels stay in the panel art and are carried as alt text and IR metadata.
15. On phones, the overview views, LCD map and App panel pan sideways inside the figure; plain tables scroll inside the shared table wrapper. The shared theme upper-cases Latin letters in some headings (e.g. 50HZ/60HZ); the source text is unchanged.
16. The page title keeps the replaced page's 「Jackery ポータブル電源 1000 New（JE-1000F）取扱説明書」 so the site navigation still tells JE-1000F from JE-1000G (both print 「Jackery ポータブル電源 1000 New 取扱説明書」 on the cover; the model is printed in the cover 型番 line).
