# JE-1000F US en — differences

Two lists: (A) content changes against the page this package replaces (Hello-Docs route `JE-1000F/US/en/md`, `manual_je1000f_us.md`, version 2.5, built from `review/JE-1000F-US` by the data+template route), and (B) deliberate Web layout decisions against the PDF. Page numbers are physical PDF pages. Source typing errors are kept verbatim and listed in `source_manifest.json:source_concerns`.

## A. Content changes against the replaced page

Added (absent from the replaced page):

- p11 Energy Saving Mode **WARNING** callout (refrigerators, routers, security cameras, aquarium air pumps).
- p14 UPS **CAUTION** bullet: the UPS function works only with a single unit on a wall outlet; no cascade connection.
- p14 UPS **WARNING** (data servers or medical devices; equipment list; pacemaker implant recipients).
- p22 back-cover contact block (JACKERY INC., address, phone, mail, web, QR).

Changed to the printed wording (replaced page → PDF):

- p4 「overheating」 → 「overheats」 (w1.l5); temperature sub-lines now 「- Charging temperature: 32°F to 113°F (0°C to 45°C )」 / 「- Discharging temperature: 14°F to 113°F (-10°C to 45°C )」 (was 「… / 0°C to 45°C」); the two ventilation sub-lines keep their printed leading 「-」; 「connecting them」 → 「connecting it」; 「conditions. Place」 → 「conditions, place」.
- p5 DANGER: 「e.g., Home, RVs」 → 「e.g. Home RVs」; the ※ sentence is its own line. Signal labels lose the text glyph 「⚠」 and use the own-PDF glyph.
- p6 FCC: NOTE and 「These limits …」 are separate paragraphs as printed; in-box card 「Documents」 → 「Doucuments」 (as printed).
- p7 overview ratings as printed (no unit spaces, 「Max」): e.g. 「30 W max., 5 V⎓3 A …」 → 「30W Max, 5V⎓3A …」, 「12 V / 10 A max.」 → 「12V⎓10A Max」, 「120 V~ 60 Hz, 12.5 A max., 1500 W Rated」 → 「120V~ 60Hz, 12.5A, 1500W Rated」, PV/Car and AC input likewise.
- p8–9 LCD table renumbered to the printed ①–㉕ (㉒ = high and low temperature; the replaced page numbered 1–20 and 22–27 and swapped Low Battery / Remaining Battery Percentage); Low Battery Off 「not below 20%」 → 「above 20%」; Energy Saving Mode row loses 「The setting is retained when the device is powered off.」 (not printed).
- p11 DC/USB CAUTION 「Only connect Jackery Explorer 1000」 → 「Only connect the Jackery Explorer 1000」; energy-saving paragraph values as printed (「25W」, 「1H, 2 H」).
- p12 energy-saving disable text: 「the POWER button」 → 「the main POWER button」.
- p13 LCD screen 「Press the POWER button.」 → 「PPress the POWER button.」 (as printed); key-combination labels as printed under each button (Power Button / AC Power Button …, row 3 「DC/USB Power Button」 「AC Power Button」 under AC / DC/USB art, row 4 「Main POWER button」 「LED Lignt button」), function 「Wi-Fi and Bluetooth」 → 「Wi-Fi & Bluetooth」; UPS 「Jackery Explorer 1000 will」 → 「the Explorer 1000 will」, 「12 A」 → 「12A」.
- p14 charging NOTE temperatures as printed: 「from 32°F to 113°F (0°C to 45°C)」 (was 「… / 0°C to 45°C」).
- p15 the solar section keeps two figures (SolarSaga 200 × 2, then SolarSaga 100 Air × 4) with the connector paragraph between them.
- p16 V<sub>oc</sub> paragraph: 「of Jackery Explorer 1000」 → 「of the Jackery Explorer 1000」.
- p17 F6 step 5 「5. 5. Restart the product.」 (as printed); F7 step 2 「If you charge the product via a solar panel, check … of the connected solar panel.」; F9 「DC/USB ports」 → 「USB ports」.
- p18 specifications as printed: capacity 「1024 Wh (20Ah/51.2V⎓)」, AC input 「Charge Mode: … 15A max」 / 「Bypass Mode①: … 12A max.」, DC8020 values without PV/Car prefixes, 3 × AC 「12.5A Max … 1500W in Total, 3000W Surge Peak」, separate 「USB-C 30W」 / 「USB-C 100W」 rows (was 「2 × USB-C」), lowercase 「max」 values, footnote 「①. The product can charge …」 after the trademark line.
- p19 exclusion 「Jackery's warranty …」 → 「ackery's warranty …」 (as printed); interpretation 「the right to the final interpretation of the above customer after-sales policy」 → 「the right to final interpretation of the above after-sales policy」.
- p20–21 App: 「2.1 Click the + button」 → 「2.1 Click the button + to add your device;」; 「network configuration mode」 → 「network configuring mode」; control-panel label 「POWER Button」 → 「Main Power Button」; NOTE 「Press and hold POWER button + DC / USB power button」 → 「Press and hold the POWER button and DC/USB power button」; 「in the 2.4 GHz band」 → 「in 2.4 GHz band」; 「Jackery App can connect」 → 「Jackery app can connect」; 「Settings」 / 「Unbind」 not bold (printed regular); 4.1 title 「Wi-Fi & Bluetooth:」; 4.1–4.3 bullets 「Hold the DC/USB power button and the AC power button …」 (was 「Hold DC / USB power button + AC power button …」); 4.3 is a bullet as printed.

## B. Web layout decisions

- Cover (p1) and paper TOC (p3) excluded; printed page numbers replaced by Web navigation (as in the precedents).
- Operation, UPS, charging and App drawings are complete own-PDF panels; copy printed inside the POWER, AC, DC/USB, ENERGY SAVING, LED and AC-charging panels is stripped from the art and set as native overlay text at its printed position (`source/geometry.css`, positions only).
- Grounding WARNING and DANGER frames keep the own-PDF frame and glyph; the label and body are native text in one row as printed.
- The signal table is a native table with the own-PDF white glyph (declared `shared_component_exceptions` row, as in the JHP-1000A release).
- Key-combination row 3 keeps the printed art order (AC button left, DC/USB right) under the printed labels.
- Dense panels and frames pan inside their own container on phones (≤760 px); the page itself never scrolls sideways.
- The shared Web font renders an 「x」 between digits as 「×」 (spec dimensions 「31.4 x 20.1 x 23.4 cm」); the Markdown and IR keep the printed letter x.
