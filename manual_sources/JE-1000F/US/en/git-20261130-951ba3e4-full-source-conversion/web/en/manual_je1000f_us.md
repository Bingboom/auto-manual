<style>
/* JE-1000F US: page-local geometry and type size only (method of the same-family US release).
   Colours, borders and panels come from the shared Web theme (prepared-document shared-style gate). */

/* Complete source panels keep a readable print width; dense ones pan on phones. */
#furo-main-content .hb-reference-figure { max-width: 48rem; margin-inline: auto; }
#furo-main-content .hb-reference-figure[data-reference-id="app-add"] { max-width: 24rem; }
#furo-main-content .hb-reference-figure[data-reference-id="app-results"] { max-width: 36rem; }
#furo-main-content .hb-reference-figure[data-reference-id="led-light"] { max-width: 40rem; }
#furo-main-content .hb-reference-figure[data-reference-id="lcd-map"] { max-width: 36rem; }
@media (max-width: 760px) {
  #furo-main-content .hb-reference-figure[data-reference-id="overview-front"],
  #furo-main-content .hb-reference-figure[data-reference-id="overview-right"],
  #furo-main-content .hb-reference-figure[data-reference-id="app-panel"] { overflow-x: auto; }
  #furo-main-content .hb-reference-figure[data-reference-id="overview-front"] > *,
  #furo-main-content .hb-reference-figure[data-reference-id="overview-right"] > *,
  #furo-main-content .hb-reference-figure[data-reference-id="app-panel"] > * { min-width: 34rem; }
}

/* This edition: the complete desktop three-column table fits the content rail. */
@media (min-width: 761px) {
  #furo-main-content .hb-key-combination-table:has(.hb-key-button-pair) {
    min-width: 0;
    width: 100%;
  }
}

/* Original source spatial relationships, with native editable text. */
#furo-main-content [data-source-layout~="source-two-columns"] { display:grid; grid-template-columns:1fr 1fr; gap:1.5rem; align-items:start; }
#furo-main-content [data-source-layout~="source-two-columns"] > * { min-width:0; margin-top:0; }
#furo-main-content [data-source-layout~="source-risk-band"] { display:flex; gap:1rem; align-items:center; }
#furo-main-content [data-source-layout~="source-risk-band"] > img { width:2.3rem; }
#furo-main-content [data-source-layout~="source-risk-band"] h3 { margin:0; }
#furo-main-content [data-source-layout~="source-figure-scroll"] { overflow-x:auto; }
#furo-main-content [data-source-layout~="source-paint"] { position:relative; container-type:inline-size; min-width:36rem; }
#furo-main-content [data-source-layout~="source-paint"] .hb-reference-figure { margin:0; max-width:none; }
#furo-main-content [data-source-layout~="source-paint"] img { width:100%; display:block; }
#furo-main-content [data-source-layout~="source-overlay"] { position:absolute; font-size:1.9cqw; line-height:1.45; padding:.8cqw; }
#furo-main-content [data-source-layout~="source-overlay"] p { margin:0; font-size:inherit; line-height:inherit; }
#furo-main-content [data-source-layout~="standby"] { left:40%; top:56%; width:56%; }
#furo-main-content [data-source-layout~="prerequisite"] { left:2.2%; top:3.4%; width:60%; font-weight:600; }
#furo-main-content [data-source-layout~="led-modes"] { left:3.8%; top:5.4%; width:89%; }
#furo-main-content [data-source-layout~="led-step-1"] { left:71.5%; top:43%; width:25%; }
#furo-main-content [data-source-layout~="led-step-2"] { left:71.5%; top:61%; width:25%; }
#furo-main-content [data-source-layout~="led-step-3"] { left:71.5%; top:78.5%; width:25%; }
#furo-main-content [data-source-layout~="eco-disable"] { left:3.2%; top:4.6%; width:93.6%; }
#furo-main-content [data-source-layout~="charging-caption"] { left:6%; top:84%; width:88%; font-size:1.6cqw; }
#furo-main-content [data-source-layout~="source-contact"] { display:flex; align-items:center; gap:2rem; }
#furo-main-content [data-source-layout~="source-contact"] [data-reference-id="contact-qr"] { width:6rem; margin:0; }
@media (max-width:760px) { #furo-main-content [data-source-layout~="source-two-columns"] {grid-template-columns:1fr;} }

#furo-main-content [data-source-layout~="source-overlay"].hb-text-panel { margin:0; }

/* The exact source frames remain artwork; their original words stay editable. */
#furo-main-content [data-source-layout~="source-frame"], #furo-main-content [data-source-layout~="source-contact-frame"] {position:relative;container-type:inline-size;}
#furo-main-content [data-source-layout~="source-frame"]>img, #furo-main-content [data-source-layout~="source-contact-frame"]>img {display:block;width:100%;margin:0;}
#furo-main-content [data-source-layout~="source-copy"] {position:absolute;line-height:1.14;}
#furo-main-content [data-source-layout~="source-copy"] p {font-size:inherit;line-height:inherit;margin:0;}
#furo-main-content [data-source-layout~="source-copy-warning-card"] {left:30%;top:8%;width:67%;font-size:4.4cqw;}
#furo-main-content [data-source-layout~="source-copy-warning-card"] p:first-child {font-size:6cqw;margin:0 0 .6cqw;}
#furo-main-content [data-source-layout~="source-copy-risk-frame"] {left:11.6%;top:17%;width:86%;font-size:2.4cqw;}
/* Own p5: the label sits beside the glyph and the body to its right (one row, not stacked). */
#furo-main-content [data-source-layout~="source-copy-grounding-frame"], #furo-main-content [data-source-layout~="source-copy-danger-frame"] {left:9.2%;top:5%;width:89.8%;height:90%;display:flex;align-items:center;gap:1.4cqw;font-size:1.85cqw;line-height:1.08;}
#furo-main-content [data-source-layout~="source-copy-grounding-frame"] > p, #furo-main-content [data-source-layout~="source-copy-danger-frame"] > p {flex:0 0 15.2cqw;font-size:3.2cqw;margin:0;white-space:nowrap;}
#furo-main-content [data-source-layout~="source-frame-body"] {flex:1 1 auto;min-width:0;}
#furo-main-content [data-source-layout~="source-contact-frame"] {min-width:36rem;}
#furo-main-content [data-source-layout~="source-contact-phone"], #furo-main-content [data-source-layout~="source-contact-mail"], #furo-main-content [data-source-layout~="source-contact-site"] {position:absolute;line-height:1.2;}
#furo-main-content [data-source-layout~="source-contact-frame"] p {margin:0;font-size:inherit;line-height:inherit;}
#furo-main-content [data-source-layout~="source-contact-phone"] {left:9.6%;top:26%;width:44%;font-size:4.4cqw;font-weight:700;white-space:nowrap;}
#furo-main-content [data-contact-country="true"] {font-size:2.4cqw;font-weight:400;}
#furo-main-content [data-source-layout~="source-contact-mail"] {left:62%;top:24%;width:24%;font-size:2.6cqw;}
#furo-main-content [data-source-layout~="source-contact-site"] {left:62%;top:53%;width:24%;font-size:2.6cqw;}

#furo-main-content [data-source-pill-title="true"] {display:block;width:100%;margin:1rem 0 .6rem;}
#furo-main-content [data-source-plain-title="true"] {font-size:1.08rem;margin:.6rem 0;}
#furo-main-content [data-source-layout~="source-preface-title"] {display:flex;align-items:center;gap:.8rem;margin:.75rem 0;}
#furo-main-content [data-source-layout~="source-preface-title"] p {margin:0;}
#furo-main-content [data-source-layout~="source-preface-title"] .hb-prose-pill {font-size:1rem;padding:.1rem .2rem;}
#furo-main-content [data-source-layout~="source-frame"] {margin:.75rem 0;}

#furo-main-content [data-source-heading-key="app.s1.h"]::before,
#furo-main-content [data-source-heading-key="app.s2.h"]::before,
#furo-main-content [data-source-heading-key="app.s3.h"]::before,
#furo-main-content [data-source-heading-key="app.s4.h"]::before {display:block !important;}

#furo-main-content [data-source-signal="true"] .hb-signal-badge img {width:1.2rem;height:auto;margin:0;}
#furo-main-content .hb-key-duration img {width:1.4rem;height:auto;margin:0 .3rem 0 0;}

#furo-main-content [data-source-layout~="source-overlay"].hb-text-panel::before,
#furo-main-content [data-source-layout~="source-overlay"].hb-text-panel::after {display:none;}
#furo-main-content .hb-spec-label {font-weight:400;}
#furo-main-content .hb-subbar[data-source-heading-key] {text-transform:none;}
@media (min-width:761px) {
 #furo-main-content .hb-lcd-mode-composition {grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:.8rem;padding:.8rem;}
 #furo-main-content table.hb-lcd-mode-table {min-width:0;width:100%;}
}

@media (max-width:760px) {
 #furo-main-content [data-source-layout~="source-paint"] {min-width:44rem;}
 #furo-main-content [data-source-layout~="source-frame"]:not([data-source-layout~="source-warning-card"]) {min-width:44rem;}
}

/* Own source p6: text wraps around its FCC mark; NOTE/limits keep their paragraph boundary. */
#furo-main-content .hb-fcc-column {display:block;font-size:.82rem;line-height:1.3;}
#furo-main-content .hb-fcc-opening,#furo-main-content .hb-fcc-opening-copy {display:contents;}
#furo-main-content .hb-fcc-mark {float:left;width:30%!important;margin:0 .5rem .1rem 0!important;}
#furo-main-content .hb-fcc-column p {white-space:pre-line;margin:0 0 .25rem!important;}
#furo-main-content .hb-fcc-column ul {display:block;margin:.3rem 0 .65rem!important;}
#furo-main-content .hb-fcc-grid {gap:1.2rem;}

/* Own p18 prints the circled footnote mark ① raised; keep it inside its line box. */
#furo-main-content sup.hb-spec-reference {line-height:0;}

</style>

<div class="container" data-source-layout="source-preface-title"><p class="hb-prose-pill">EN</p><p aria-level="2" class="container" data-source-plain-title="true" id="native-important" role="heading"><strong>IMPORTANT</strong></p></div>

<p>Congratulations on your new Jackery Explorer 1000. Please read this manual carefully before using the product, particularly the relevant precautions to ensure proper use. Keep this manual in an accessible place for future reference.</p>

<p>In compliance with laws and regulations, the right of final interpretation of this document and all related documents of this product resides with the Company. Although every effort has been made to ensure the accuracy of this manual, Jackery Inc. assumes no responsibility for any errors that may appear.</p>

<p>Please note that no further notifications will be given in case of any update, revision, or termination. For the latest version of the product manuals, visit support.jackery.com.</p>

<p>* The images are for reference purposes only. Please refer to the actual product.</p>

<span id="native-safety"></span>

## IMPORTANT SAFETY INFORMATION

<div class="container" data-source-layout="source-figure-scroll"><div class="container" data-source-layout="source-frame source-risk-frame"><img alt="" src="assets/source-risk-frame.png"/><div class="container" data-source-layout="source-copy source-copy-risk-frame"><p><strong>INSTRUCTIONS PERTAINING TO RISK OF FIRE, ELECTRIC SHOCK, OR INJURY TO PERSONS</strong></p></div></div></div>

<div class="container" data-source-layout="source-two-columns"><div class="container" data-source-layout="source-column"><div class="container" data-source-layout="source-frame source-warning-card"><img alt="" src="assets/source-warning-card.png"/><div class="container" data-source-layout="source-copy source-copy-warning-card"><p><strong>WARNING</strong></p><p><strong>Always follow these basic precautions when using this product.</strong></p></div></div><ul><li><p>Read all the instructions before using the product.</p></li><li><p>Do not allow children to play on the product. Close supervision of children is necessary when the product is used near children.</p></li><li><p>Avoid placing hands or fingers inside the product.</p></li><li><p>Stop using the product immediately if it has been physically damaged or modified. Improper use of the product may cause unpredictable behavior, leading to fire, explosion, or injury.</p></li><li><p>If any of the following are observed, including but not limited to overheats, emits unusual odors or smoking, leaks, or burns, stop using the product immediately and contact the dealer or our Customer Support.</p></li><li><p>Never attempt to open, repair, or modify the product. Any tampering, reassembly, or modification of the</p></li></ul></div><div class="container" data-source-layout="source-column"><p>product can result in electric shock, fire, or battery damage.</p><ul><li><p>Be aware that liquid ejected from the product may cause irritation or burns. Inappropriate or abusive use may lead to battery leakage. Avoid direct contact with leaking liquid. If the liquid contacts your eyes, seek medical help immediately. If it contacts other body parts, flush with running water and consult a medical professional without delay.</p></li><li><p>Do not expose the product to fire or excessive temperatures. Doing so may result in an explosion if the temperature exceeds 130°C (265°F).</p></li><li><p>Any use of unrecommended or non-supplied materials or parts with the product may result in a risk of fire, electric shock, or personal injury.</p></li><li><p>Do not leave the battery charging unattended for long periods. Always monitor the charging process to ensure safe operation.</p></li><li><p>To reduce the risk of electric shock, unplug the product from any power source before attempting any technical service or troubleshooting.</p></li></ul></div></div>

<p aria-level="2" class="hb-prose-pill" data-source-pill-title="true" role="heading">OPERATING INSTRUCTIONS</p>

<p aria-level="2" class="container" data-source-plain-title="true" role="heading"><strong>SAVE THESE INSTRUCTIONS</strong></p>

<div class="container" data-source-layout="source-two-columns"><ul><li><p>Stop using the product immediately if it shows signs of damage. Discontinue use and contact customer support for assistance.</p></li><li><p>Do not charge the battery in extremely hot or cold environments and strictly adhere to the product's specified operating temperature ranges :</p><p>- Charging temperature: 32°F to 113°F (0°C to 45°C )</p><p>- Discharging temperature: 14°F to 113°F (-10°C to 45°C )</p></li><li><p>To ensure proper air circulation, keep the product vents uncovered. The area where the product is used must have adequate airflow in a cool, dry environment to prevent overheating.</p><p>-Charging in damp or poorly ventilated spaces may cause safety hazards.</p><p>-Water can cause short circuits or damage to the charger, leading to safety risks.</p></li><li><p>Unplug the power cord from a power outlet during a storm.</p></li><li><p>Immediately turn off the product by pressing the power button if it has fallen, been dropped, or exposed to vibrations.</p></li><li><p>Ensure the device(s) are powered off before connecting it to the product.</p></li><li><p>Do not charge the product using a damaged or broken charging cord or plug.</p></li></ul><ul><li><p>Do not use the product to charge any device with a damaged or broken cable or plug.</p></li><li><p>Always unplug the charging cord by pulling the plug, not the cord, to reduce the risk of damage.</p></li><li><p>Ensure the product is properly secured when transporting it in a moving vehicle.</p></li><li><p>DO NOT place the unit upside down or on its side during use or storage.</p></li><li><p>DO NOT place the product on the floor or at a height less than 18 inches (457 mm) above the floor during operation in a workshop or repair facility.</p></li><li><p>DO NOT use the product's accessories with other devices or equipment.</p></li><li><p>Solar charge time depends on weather conditions, place your solar panel where it will get as much direct sunlight as possible.</p></li><li><p>GROUNDING INSTRUCTION-This product must be grounded. If it should malfunction or breakdown, grounding provides a path of least resistance for electric current to reduce the risk of electric shock. This product is equipped with a cord having an equipment grounding conductor and a grounding plug. The plug must be plugged into an outlet that is properly installed and grounded in accordance with all local codes and ordinances.</p></li></ul></div>

<div class="container" data-source-layout="source-figure-scroll"><div class="container" data-source-layout="source-frame source-grounding-frame"><img alt="" src="assets/source-grounding-frame.png"/><div class="container" data-source-layout="source-copy source-copy-grounding-frame"><p><strong>WARNING</strong></p><div class="container" data-source-layout="source-frame-body"><p><strong>Improper connection of the equipment grounding conductor is able to result in a risk of electric shock. Check with a qualified electrician if you are in doubt as to whether the product is properly grounded. Do not modify the plug provided with the product – if it will not fit the outlet, have a proper outlet installed by a qualified electrician.</strong></p></div></div></div></div>

<div class="container" data-source-layout="source-figure-scroll"><div class="container" data-source-layout="source-frame source-danger-frame"><img alt="" src="assets/source-danger-frame.png"/><div class="container" data-source-layout="source-copy source-copy-danger-frame"><p><strong>DANGER</strong></p><div class="container" data-source-layout="source-frame-body"><p><strong>This device is intended for indoor use only (Please place this device in a similar indoor environment when using it outdoors, e.g. Home RVs, tents, cabins, etc.).</strong></p><p><strong>※ This device is not waterproof or dustproof. Keep away from rain and humid environments during use.</strong></p></div></div></div></div>

<p aria-level="2" class="hb-prose-pill" data-source-pill-title="true" role="heading">USER MAINTENANCE INSTRUCTIONS</p>

<p>During the lifecycle of energy storage products, a certain degree of capacity and energy degradation is expected. As the number of charge and discharge cycles increases and storage time extends, this degradation will gradually intensify, which is a normal phenomenon consistent with the natural aging of battery cells.</p>

<span id="native-meaning-of-symbols"></span>

## MEANING OF SYMBOLS

<div class="hb-symbol-signal-composition"><table class="hb-symbol-signal-table" data-source-signal="true"><thead><tr><th>Symbol</th><th>Meaning</th></tr></thead><tbody><tr><td class="hb-symbol-signal-label-cell"><span class="hb-signal-badge"><img alt="" src="assets/source-signal-glyph.png"/><span class="hb-signal-label">WARNING</span></span></td><td class="hb-symbol-signal-meaning-cell"><p>Hazardous practices that may result in severe injury, death, and/or property damage.</p></td></tr><tr><td class="hb-symbol-signal-label-cell"><span class="hb-signal-badge"><img alt="" src="assets/source-signal-glyph.png"/><span class="hb-signal-label">CAUTION</span></span></td><td class="hb-symbol-signal-meaning-cell"><p>Hazardous practices that may result in personal injury and/or property damage.</p></td></tr><tr><td class="hb-symbol-signal-label-cell"><span class="hb-signal-badge"><img alt="" src="assets/source-signal-glyph.png"/><span class="hb-signal-label">NOTE</span></span></td><td class="hb-symbol-signal-meaning-cell"><p>Hazardous practices that may result in equipment damage, data loss, performance deterioration, or unanticipated results.</p></td></tr><tr><td class="hb-symbol-signal-label-cell"><span class="hb-signal-badge"><img alt="" src="assets/source-signal-glyph.png"/><span class="hb-signal-label">TIP</span></span></td><td class="hb-symbol-signal-meaning-cell"><p>Supplements the important information or operation tips in the text.</p></td></tr></tbody></table></div>

<figure aria-label="MEANING OF SYMBOLS" class="hb-symbol-pair-composition" data-component-id="HB-TABLE-SYMBOL-ICON"><div class="hb-symbol-pair-grid"><div class="hb-symbol-panel hb-symbol-panel-1"><table class="hb-symbol-panel-table"><colgroup><col class="hb-symbol-col-icon"/><col class="hb-symbol-col-meaning"/></colgroup><thead><tr><th class="hb-symbol-icon-heading" scope="col">Symbol</th><th class="hb-symbol-meaning-heading" scope="col">Meaning</th></tr></thead><tbody><tr><td class="hb-symbol-icon"><img alt="Warning and Caution Symbols. Alerts individuals to information that must be read to avoid potential hazards or risks." class="hb-symbol-art" src="assets/symbol-01.svg"/></td><td class="hb-symbol-meaning">Warning and Caution Symbols. Alerts individuals to information that must be read to avoid potential hazards or risks.</td></tr><tr><td class="hb-symbol-icon"><img alt="Read the user manual before operation." class="hb-symbol-art" src="assets/symbol-02.svg"/></td><td class="hb-symbol-meaning">Read the user manual before operation.</td></tr><tr><td class="hb-symbol-icon"><img alt="Risk of electric shock" class="hb-symbol-art" src="assets/symbol-03.svg"/></td><td class="hb-symbol-meaning">Risk of electric shock</td></tr><tr><td class="hb-symbol-icon"><img alt="Battery charging" class="hb-symbol-art" src="assets/symbol-04.svg"/></td><td class="hb-symbol-meaning">Battery charging</td></tr><tr><td class="hb-symbol-icon"><img alt="Explosive material" class="hb-symbol-art" src="assets/symbol-05.svg"/></td><td class="hb-symbol-meaning">Explosive material</td></tr><tr><td class="hb-symbol-icon"><img alt="Heavy object" class="hb-symbol-art" src="assets/symbol-06.svg"/></td><td class="hb-symbol-meaning">Heavy object</td></tr></tbody></table></div><div class="hb-symbol-panel hb-symbol-panel-2"><table class="hb-symbol-panel-table"><colgroup><col class="hb-symbol-col-icon"/><col class="hb-symbol-col-meaning"/></colgroup><thead><tr><th class="hb-symbol-icon-heading" scope="col">Symbol</th><th class="hb-symbol-meaning-heading" scope="col">Meaning</th></tr></thead><tbody><tr><td class="hb-symbol-icon"><img alt="Do not dismantle the product." class="hb-symbol-art" src="assets/symbol-07.svg"/></td><td class="hb-symbol-meaning">Do not dismantle the product.</td></tr><tr><td class="hb-symbol-icon"><img alt="Keep the product away from fire." class="hb-symbol-art" src="assets/symbol-08.svg"/></td><td class="hb-symbol-meaning">Keep the product away from fire.</td></tr><tr><td class="hb-symbol-icon"><img alt="Keep away from children." class="hb-symbol-art" src="assets/symbol-09.svg"/></td><td class="hb-symbol-meaning">Keep away from children.</td></tr><tr><td class="hb-symbol-icon"><img alt="This symbol indicates that a lithium-ion (Li-ion) battery is inside the product and should be disposed of or recycled properly." class="hb-symbol-art" src="assets/symbol-10.svg"/></td><td class="hb-symbol-meaning">This symbol indicates that a lithium-ion (Li-ion) battery is inside the product and should be disposed of or recycled properly.</td></tr><tr><td class="hb-symbol-icon"><img alt="This symbol indicates that the product shall not be disposed of as household waste, and should be delivered to a designated collection facility for recycling. Proper disposal and recycling can help protect the environment. For more information about the disposal and recycling of this product, contact your local community, disposal service, or dealer." class="hb-symbol-art" src="assets/symbol-11.png"/></td><td class="hb-symbol-meaning">This symbol indicates that the product shall not be disposed of as household waste, and should be delivered to a designated collection facility for recycling. Proper disposal and recycling can help protect the environment. For more information about the disposal and recycling of this product, contact your local community, disposal service, or dealer.</td></tr></tbody></table></div></div></figure>

<span id="native-fcc"></span>

## FCC

<figure aria-label="FCC" class="hb-fcc-composition" data-component-id="HB-SPECIAL-FCC"><div class="hb-fcc-grid"><div class="hb-fcc-column hb-fcc-column-left"><div class="hb-fcc-opening"><img alt="FCC" class="hb-fcc-mark" loading="lazy" src="assets/fcc-mark.svg"/><div class="hb-fcc-opening-copy"><div class="line-block"><div class="line">This device complies with part 15 of the FCC Rules. Operation is subject to the following two conditions:</div><div class="line">(1) This device may not cause harmful interference, and (2) this device must accept any interference received, including interference that may cause undesired operation.</div></div></div></div><p><strong>NOTE:</strong> This equipment has been tested and found to comply with the limits for a Class B digital device, pursuant to part 15 of the FCC Rules.
These limits are designed to provide reasonable protection against harmful interference in a residential installation. This equipment generates, uses, and can radiate radio frequency energy and, if not installed and used in accordance with the instructions, may cause harmful interference to radio communications. However, there is no guarantee that radio interference will not occur in a particular installation.</p></div><div class="hb-fcc-column hb-fcc-column-right"><p>If this equipment does cause harmful interference to radio or television reception, which can be determined by turning the equipment off and on, the user is encouraged to try to correct the interference by one or more of the following measures:</p><ul class="simple"><li><p>Reorient or relocate the receiving antenna.</p></li><li><p>Increase the separation between the equipment and receiver.</p></li><li><p>Connect the equipment into an outlet on a circuit different from that to which the receiver is connected.</p></li><li><p>Consult the dealer or an experienced radio/TV technician for help.</p></li></ul><p><strong>MODIFICATION:</strong> Any changes or modifications not expressly approved by the grantee of this device could void the user's authority to operate the device.</p></div></div></figure>

<span id="native-whats-in-the-box"></span>

## WHAT'S IN THE BOX

<figure aria-label="WHAT'S IN THE BOX" class="hb-inbox-composition" data-card-count="3" data-component-id="HB-SPECIAL-INBOX" data-inbox-variant="three-card-responsive"><ol class="hb-inbox-grid"><li class="hb-inbox-card" data-item-number="1"><img alt="Jackery Explorer 1000" class="hb-inbox-art" src="assets/inbox-unit.png"/><div class="hb-inbox-label"><p>Jackery Explorer 1000</p></div></li><li class="hb-inbox-card" data-item-number="2"><img alt="AC Charging Cable" class="hb-inbox-art" src="assets/inbox-cable.png"/><div class="hb-inbox-label"><p>AC Charging Cable</p></div></li><li class="hb-inbox-card" data-item-number="3"><img alt="Doucuments" class="hb-inbox-art" src="assets/inbox-documents.png"/><div class="hb-inbox-label"><p>Doucuments</p></div></li></ol><div class="hb-inbox-tip" role="note"><div class="hb-inbox-tip-label">TIPS</div><div class="hb-inbox-tip-body">The car charging cable is not included but is available for purchase separately on our website. For assistance, please contact Jackery customer service.</div></div></figure>

<span id="native-product-overview"></span>

## PRODUCT OVERVIEW

### FRONT VIEW

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="overview-front" data-source-fragment-sha256="f9a3095eaf39aaef3762ba99d9d7a60d32b782538f4f91fd254fa03df8c11c8d" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="overview-front.semantic"><img alt="Power Button / DC 12V Port / 12V⎓10A Max / USB-C 30W Output / 30W Max, 5V⎓3A, 9V⎓3A, 12V⎓2.5A, 15V⎓2A, 20V⎓1.5A / USB-C 100W Output / 100W Max, 5V⎓3A, 9V⎓3A, 12V⎓3A, 15V⎓3A, 20V⎓5A / USB-A 18W Output / 18W Max, 5-6V⎓3A, 6-9V⎓2A, 9-12V⎓1.5A / DC/USB Power Button / LCD / LED Light Button / LED Light / AC Power Button / AC Output / 120V~ 60Hz, 12.5A, 1500W Rated / Total Output / 1500W Rated, 3000W Surge Peak" class="hb-reference-art hb-composite-art" src="assets/overview-front.png"/></div></figure>

### RIGHT SIDE VIEW

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="overview-right" data-source-fragment-sha256="0790c66d6a28271a0ea417648132a1a1084c85625e6c4d351e12f5149f569906" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="overview-right.semantic"><img alt="Handle / DC Input (2×DC8020 Ports) / PV: 16-60V⎓12A Max, Double to 21A / 400W Max / Car: 11-16V⎓8A Max, Double to 8A Max / AC Input / 100V-120V~60 Hz, 15A Max" class="hb-reference-art hb-composite-art" src="assets/overview-right.png"/></div></figure>

<span id="native-lcd-display"></span>

## LCD DISPLAY

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="lcd-map" data-source-fragment-sha256="a25f42291a3413b4760c64566a59c112b3d0229d4763b1cb81a59c86b6d5830e" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="lcd-map.semantic"><img alt="LCD DISPLAY" class="hb-reference-art hb-composite-art" src="assets/lcd-map.png"/></div></figure>

<figure aria-label="LCD DISPLAY" class="hb-lcd-table-composition" data-component-id="HB-TABLE-LCD-ICON" tabindex="0"><table class="hb-lcd-icon-table"><colgroup><col class="hb-lcd-col-number"/><col class="hb-lcd-col-icon"/><col class="hb-lcd-col-name"/><col class="hb-lcd-col-description"/></colgroup><tbody><tr><td class="hb-lcd-number">①</td><td class="hb-lcd-icon"><img alt="Wi-Fi" class="hb-lcd-icon-art" src="assets/lcd-wifi.svg"/></td><td class="hb-lcd-name">Wi-Fi</td><td class="hb-lcd-description"><strong>On:</strong> Wi-Fi connected.<br/><strong>Blink:</strong> Ready to connect to Wi-Fi.<br/><strong>Off:</strong> Wi-Fi disconnected.</td></tr><tr><td class="hb-lcd-number">②</td><td class="hb-lcd-icon"><img alt="Bluetooth" class="hb-lcd-icon-art" src="assets/lcd-bluetooth.svg"/></td><td class="hb-lcd-name">Bluetooth</td><td class="hb-lcd-description"><strong>On:</strong> Bluetooth connected.<br/><strong>Blink:</strong> Ready to connect to Bluetooth.<br/><strong>Off:</strong> Bluetooth disconnected.</td></tr><tr><td class="hb-lcd-number">③</td><td class="hb-lcd-icon"><img alt="Quiet Charging Mode" class="hb-lcd-icon-art" src="assets/lcd-quiet-charging.svg"/></td><td class="hb-lcd-name">Quiet Charging Mode</td><td class="hb-lcd-description"><strong>On:</strong> The noise during charging is significantly minimized, while the charging power is reduced and the charging speed slows down.<br/><strong>Off:</strong> Quiet Charging Mode is disabled.<br/>Enable/disable this feature in the Jackery app.<br/>The setting is retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">④</td><td class="hb-lcd-icon"><img alt="Charging Plan" class="hb-lcd-icon-art" src="assets/lcd-charging-plan.svg"/></td><td class="hb-lcd-name">Charging Plan</td><td class="hb-lcd-description">Customizes the charging time of the Jackery Explorer 1000. Suitable for situations with fluctuating electricity prices, it allows for charging plans based on peak and off-peak electricity times, reducing electricity costs.<br/>Enable/disable this feature in the Jackery App. The setting is retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">⑤</td><td class="hb-lcd-icon"><img alt="Self-powered Mode" class="hb-lcd-icon-art" src="assets/lcd-self-powered.svg"/></td><td class="hb-lcd-name">Self-powered Mode</td><td class="hb-lcd-description">Maximizes the use of solar energy and reduces reliance on grid electricity by prioritizing stored solar energy, reducing electricity costs. The power station must be connected to both solar panels and the grid simultaneously, with the load power limited by bypass power.<br/>Enable/disable this feature in the Jackery App. The setting is retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">⑥</td><td class="hb-lcd-icon"><img alt="TOU Mode" class="hb-lcd-icon-art" src="assets/lcd-tou.svg"/></td><td class="hb-lcd-name">TOU Mode</td><td class="hb-lcd-description"><strong>On:</strong> TOU mode is enabled (default backup SOC: 60%). During peak periods, the product prioritizes discharging the battery to reduce peak electricity costs when the stored energy exceeds the backup SOC. During off peak periods, the product charges the battery from the grid to achieve peak shaving and valley filling.<br/><strong>Off:</strong> TOU mode is disabled. The product does not follow the TOU (time of use) strategy and operates according to the default power supply and charging logic.<br/>Enable/disable this feature in the Jackery App. The setting is retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">⑦</td><td class="hb-lcd-icon"><img alt="UPS" class="hb-lcd-icon-art" src="assets/lcd-ups.svg"/></td><td class="hb-lcd-name">UPS</td><td class="hb-lcd-description"><strong>On:</strong> The product is operating in bypass mode. Loads connected to the AC ports consume power from the grid instead of the power station. If the grid suddenly fails, the product automatically switches to its battery power within 10 ms.<br/><strong>Off:</strong> The product is not in bypass mode. Loads connected to the AC ports are powered by the internal battery of the power station.</td></tr><tr><td class="hb-lcd-number">⑧</td><td class="hb-lcd-icon"><img alt="AC Power Indicator" class="hb-lcd-icon-art" src="assets/lcd-ac-power.svg"/></td><td class="hb-lcd-name">AC Power Indicator</td><td class="hb-lcd-description">The AC output (pure sine wave) is on.</td></tr><tr><td class="hb-lcd-number">⑨</td><td class="hb-lcd-icon"><img alt="Output Voltage and Frequency" class="hb-lcd-icon-art" src="assets/lcd-output-voltage-frequency.svg"/></td><td class="hb-lcd-name">Output Voltage and Frequency</td><td class="hb-lcd-description">Displays the output voltage and frequency when the AC output is turned on.</td></tr><tr><td class="hb-lcd-number">⑩</td><td class="hb-lcd-icon"><img alt="Input Power" class="hb-lcd-icon-art" src="assets/lcd-input-power.svg"/></td><td class="hb-lcd-name">Input Power</td><td class="hb-lcd-description">Displays the input power in watts.</td></tr><tr><td class="hb-lcd-number">⑪</td><td class="hb-lcd-icon"><img alt="Remaining Charge Time" class="hb-lcd-icon-art" src="assets/lcd-remaining-charge-time.svg"/></td><td class="hb-lcd-name">Remaining Charge Time</td><td class="hb-lcd-description">Displays the remaining charging time.</td></tr><tr><td class="hb-lcd-number">⑫</td><td class="hb-lcd-icon"><img alt="AC Wall Charging Indicator" class="hb-lcd-icon-art" src="assets/lcd-ac-wall-charging.svg"/></td><td class="hb-lcd-name">AC Wall Charging Indicator</td><td class="hb-lcd-description">The product is charged via the AC Input using grid power.</td></tr><tr><td class="hb-lcd-number">⑬</td><td class="hb-lcd-icon"><img alt="Car Charging Indicator" class="hb-lcd-icon-art" src="assets/lcd-car-charging.svg"/></td><td class="hb-lcd-name">Car Charging Indicator</td><td class="hb-lcd-description">The product is charged via the DC Input (DC8020) using DC 12V (car charging).</td></tr><tr><td class="hb-lcd-number">⑭</td><td class="hb-lcd-icon"><img alt="Solar Charging Indicator" class="hb-lcd-icon-art" src="assets/lcd-solar-charging.svg"/></td><td class="hb-lcd-name">Solar Charging Indicator</td><td class="hb-lcd-description">The product is charged via the DC Input (DC8020) using solar panel(s).</td></tr><tr><td class="hb-lcd-number">⑮</td><td class="hb-lcd-icon"><img alt="Battery Saving Mode" class="hb-lcd-icon-art" src="assets/lcd-battery-saving.svg"/></td><td class="hb-lcd-name">Battery Saving Mode</td><td class="hb-lcd-description"><strong>On:</strong> Battery Saving Mode is enabled. Charge and discharge limits are applied to help extend battery lifespan.<br/><strong>Off:</strong> Battery Saving Mode is disabled.<br/>Enable/disable this feature in the Jackery App. The setting is retained when the device is powered off.<br/>When this feature is enabled, the product occasionally performs a full charge and discharge cycle to calibrate the SOC.</td></tr><tr><td class="hb-lcd-number">⑯</td><td class="hb-lcd-icon"><img alt="Charging Power Limit" class="hb-lcd-icon-art" src="assets/lcd-charging-power-limit.svg"/></td><td class="hb-lcd-name">Charging Power Limit</td><td class="hb-lcd-description"><strong>On:</strong> Charging Power limit is enabled in the Jackery app.<br/><strong>Off:</strong> Charging Power limit is disabled in the Jackery app.<br/>The setting is retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">⑰</td><td class="hb-lcd-icon"><img alt="Battery Power Indicator" class="hb-lcd-icon-art" src="assets/lcd-battery-power.svg"/></td><td class="hb-lcd-name">Battery Power Indicator</td><td class="hb-lcd-description">When the product is being charged, the orange circle around the battery percentage will light up in sequence.<br/>When charging other devices, the orange circle will stay on.</td></tr><tr><td class="hb-lcd-number">⑱</td><td class="hb-lcd-icon"><img alt="Low Battery Indicator" class="hb-lcd-icon-art" src="assets/lcd-low-battery.svg"/></td><td class="hb-lcd-name">Low Battery Indicator</td><td class="hb-lcd-description"><strong>On:</strong> The battery level is below 20%.<br/><strong>Blink:</strong> The battery level is below 5%.<br/><strong>Off:</strong> The battery level is above 20% or the product is charging.</td></tr><tr><td class="hb-lcd-number">⑲</td><td class="hb-lcd-icon"><img alt="Remaining Battery Percentage" class="hb-lcd-icon-art" src="assets/lcd-remaining-battery-percentage.svg"/></td><td class="hb-lcd-name">Remaining Battery Percentage</td><td class="hb-lcd-description">Displays the remaining battery percentage.</td></tr><tr><td class="hb-lcd-number">⑳</td><td class="hb-lcd-icon"><img alt="Discharge Timer" class="hb-lcd-icon-art" src="assets/lcd-discharge-timer.svg"/></td><td class="hb-lcd-name">Discharge Timer</td><td class="hb-lcd-description"><strong>On:</strong> A discharge timer is set.<br/><strong>Off:</strong> No discharge timer is set.<br/>Enable/disable this feature in the Jackery App. The setting is not retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">㉑</td><td class="hb-lcd-icon"><img alt="Energy Saving Mode" class="hb-lcd-icon-art" src="assets/lcd-energy-saving.svg"/></td><td class="hb-lcd-name">Energy Saving Mode</td><td class="hb-lcd-description">When the AC or DC output is turned on by pressing the AC or DC/USB power button:<br/><strong>On:</strong> Energy Saving Mode is enabled.<br/><strong>Off:</strong> Energy Saving Mode is disabled.</td></tr><tr><td class="hb-lcd-number" rowspan="2">㉒</td><td class="hb-lcd-icon"><img alt="High Temperature Indicator" class="hb-lcd-icon-art" src="assets/lcd-high-temperature.svg"/></td><td class="hb-lcd-name">High Temperature Indicator</td><td class="hb-lcd-description">High temperature protection is triggered. The product may stop functioning until its temperature returns to the normal operating range.</td></tr><tr><td class="hb-lcd-icon"><img alt="Low Temperature Indicator" class="hb-lcd-icon-art" src="assets/lcd-low-temperature.svg"/></td><td class="hb-lcd-name">Low Temperature Indicator</td><td class="hb-lcd-description">Low temperature protection is triggered. The product may stop functioning until its temperature returns to the normal operating range.</td></tr><tr><td class="hb-lcd-number">㉓</td><td class="hb-lcd-icon"><img alt="Fault code" class="hb-lcd-icon-art" src="assets/lcd-fault-code.svg"/></td><td class="hb-lcd-name">Fault code</td><td class="hb-lcd-description">A product error has occurred. Please refer to the Troubleshooting section for details.</td></tr><tr><td class="hb-lcd-number">㉔</td><td class="hb-lcd-icon"><img alt="Output Power" class="hb-lcd-icon-art" src="assets/lcd-output-power.svg"/></td><td class="hb-lcd-name">Output Power</td><td class="hb-lcd-description">Displays the output power in watts.</td></tr><tr><td class="hb-lcd-number">㉕</td><td class="hb-lcd-icon"><img alt="Remaining Discharge Time" class="hb-lcd-icon-art" src="assets/lcd-remaining-discharge-time.svg"/></td><td class="hb-lcd-name">Remaining Discharge Time</td><td class="hb-lcd-description">Displays the remaining discharging time.</td></tr></tbody></table></figure>

<span id="native-operations"></span>

## OPERATIONS

### POWER ON/OFF

<div class="container" data-source-layout="source-figure-scroll"><div class="container" data-source-layout="source-paint source-power-on-off"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="power-on-off" data-source-fragment-sha256="38a162468bf230c2b910cb4545dd83da6f8a39ae3e87dc9df4623fe835c40fdc" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="power-on-off.semantic"><img alt="POWER / On / Press once / Off / Press and hold for 3s / 3s" class="hb-reference-art hb-composite-art" src="assets/power-on-off.png"/></div></figure><div class="container hb-text-panel" data-source-layout="source-overlay standby"><p><strong>Default standby time:</strong> 2 hours</p><p>The product will automatically shut down after 2 hours of inactivity, with no charging or discharging.</p><p>*The standby time can be set in the Jackery App.</p></div></div></div>

<p>When Energy Saving Mode is enabled, the product will automatically shut down after 12 hours if the AC or DC/USB power button is ON but the product is neither charging nor discharging.</p>

### AC OUTPUT ON/OFF

<div class="container" data-source-layout="source-figure-scroll"><div class="container" data-source-layout="source-paint source-ac-output"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="ac-output" data-source-fragment-sha256="cfb447f876b58cf2d7f7e527820ded57a41a26702bcec97bd889d7b939896261" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="ac-output.semantic"><img alt="AC / On / Press once / Off / Press once" class="hb-reference-art hb-composite-art" src="assets/ac-output.png"/></div></figure><div class="container hb-text-panel" data-source-layout="source-overlay prerequisite"><p><strong>Prerequisite: The product is powered on.</strong></p></div></div></div>

### DC/USB OUTPUT ON/OFF

<div class="container" data-source-layout="source-figure-scroll"><div class="container" data-source-layout="source-paint source-dc-usb-output"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="dc-usb-output" data-source-fragment-sha256="666702d714d9765b250e8667f599043c17c31b60b61beba813283e7cc1f4b70d" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="dc-usb-output.semantic"><img alt="DC/USB / On / Press once / Off / Press once" class="hb-reference-art hb-composite-art" src="assets/dc-usb-output.png"/></div></figure><div class="container hb-text-panel" data-source-layout="source-overlay prerequisite"><p><strong>Prerequisite: The product is powered on.</strong></p></div></div></div>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><ul><li><p>USB-C 100W is a USB-PD Power Source 3 (PS3) high-power output port. If the connected user device or accessory does not meet safety requirements, there may be a fire risk. Before using these ports, ensure that the connected device or accessory has fire safety protection.</p></li><li><p>Only connect the Jackery Explorer 1000 to devices or accessories that comply with clauses 6.3, 6.4, and 6.5 of IEC/EN/UL 62368-1 (or other equivalent standards).</p></li><li><p>To obtain maximum output power, use the USB-C to USB-C 5A cable (20V DC/5A, 100W).</p></li></ul></td></tr></tbody></table>

<p>The product can charge your car battery using the Jackery 12V automobile battery charging cable, which is sold separately and available on our website.</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><ul><li><p>The DC 12V port is only compatible with 12V car batteries and not suitable for 24V systems.</p></li><li><p>Do not start the car while the product is charging the car battery through the 12V DC output port, as this may damage the product.</p></li><li><p>This feature is intended for emergency use only and cannot charge a dead or damaged car battery.</p></li></ul></td></tr></tbody></table>

### ENERGY SAVING MODE

<p>To prevent unnecessary battery consumption from forgetting to turn off the output, the product enables Energy Saving Mode by default. When the AC or DC/USB output is turned on, the Energy Saving Mode icon will be displayed on the LCD screen. In this mode, if no device is connected or the connected device's power consumption is below a certain threshold (25W AC output or 2W DC/USB output), the corresponding output will automatically turns off after the set time. The default setting is 12 hours. The Energy Saving Mode duration can be set in the Jackery App to 1H, 2 H, 8 H, 12 H or 24 H. If it is set to Never Off, Energy Saving Mode will be disabled.</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">WARNING</td><td class="manual-callout-body"><p>When Energy Saving Mode is enabled, the product automatically turns off the AC output if the connected device's power consumption remains low for the configured period. When powering devices that require continuous power, such as refrigerators, routers, security cameras, or aquarium air pumps, we recommend turning off Energy Saving Mode to prevent unexpected power loss from interrupting their operation.</p></td></tr></tbody></table>

<div class="container" data-source-layout="source-figure-scroll"><div class="container" data-source-layout="source-paint source-energy-saving"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="energy-saving" data-source-fragment-sha256="c91185fc68ff5224f3540fb018acce805e0f4c1bc8d4f6efdfb50d85f8a71928" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="energy-saving.semantic"><img alt="POWER / AC / 3s / On/Off / Press and hold both buttons for more than 3 seconds" class="hb-reference-art hb-composite-art" src="assets/energy-saving.png"/></div></figure><div class="container hb-text-panel" data-source-layout="source-overlay eco-disable"><p>To disable the energy saving mode, press and hold both the AC power button and the main POWER button for more than 3 seconds. Once Energy Saving Mode is disabled, the icon will no longer appear on the LCD screen, and the product will not automatically turn off the AC or USB output.</p><p>When powering low-power devices (AC ≤ 25 W or DC/USB ≤ 2 W), disable Energy Saving Mode to prevent the output from shutting down automatically during operation.</p></div></div></div>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">NOTE</td><td class="manual-callout-body"><p>Energy Saving Mode resumes its previous state after powering on. Manual switching is required for mode changes.</p></td></tr></tbody></table>

### LED LIGHT ON/OFF

<div class="container" data-source-layout="source-figure-scroll"><div class="container" data-source-layout="source-paint source-led-light"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="led-light" data-source-fragment-sha256="8c956d25693ad22c3b0f4a0cd18c59ca76555d31451bb34c62ca9fc9163d2155" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="led-light.semantic"><img alt="LIGHT / SOS" class="hb-reference-art hb-composite-art" src="assets/led-light.png"/></div></figure><div class="container hb-text-panel" data-source-layout="source-overlay led-modes"><p><strong>The LED light has two modes:</strong> Light mode and SOS mode. In any mode, press and hold the LED LIGHT button to turn off the light.</p></div><div class="container" data-source-layout="source-overlay led-step-1"><p>Press the LED LIGHT button once to turn on the light.</p></div><div class="container" data-source-layout="source-overlay led-step-2"><p>Press it again to switch to SOS Mode.</p></div><div class="container" data-source-layout="source-overlay led-step-3"><p>Press it a third time to turn off the light.</p></div></div></div>

### AC AND DC OUTPUT RESUME FUNCTION

<p>The AC/DC Output Resume Function is disabled by default. Enable this function in the App to allow the device to memorize the AC/DC output status and automatically resume AC and DC outputs under defined conditions.</p>

<figure aria-label="Auto Resume Conditions / Not Auto Resume Conditions" class="hb-auto-resume-composition" data-component-id="HB-TABLE-AUTO-RESUME" tabindex="0"><table class="hb-auto-resume-table"><colgroup><col class="hb-auto-resume-col"/><col class="hb-auto-resume-col"/></colgroup><thead><tr><th class="hb-auto-resume-left" scope="col">Auto Resume Conditions</th><th class="hb-auto-resume-right" scope="col">Not Auto Resume Conditions</th></tr></thead><tbody><tr><td class="hb-auto-resume-left">Power-on/Restart after shutdown or restart</td><td class="hb-auto-resume-right">Manual output off (button/App)</td></tr><tr><td class="hb-auto-resume-left" rowspan="2">Battery SOC ≥ discharge limit +10% after reaching limit</td><td class="hb-auto-resume-right">Energy Saving mode output off</td></tr><tr><td class="hb-auto-resume-right">Protection-triggered output off</td></tr><tr><td class="hb-auto-resume-left">OTA upgrade completed</td><td class="hb-auto-resume-right">Discharge timer-triggered output off</td></tr></tbody></table></figure>

### LCD SCREEN

<figure aria-label="LCD SCREEN" class="hb-lcd-mode-composition" data-component-id="HB-TABLE-LCD-MODE"><div class="hb-lcd-mode-art-panel"><img alt="LCD SCREEN" class="hb-lcd-mode-art" src="assets/lcd-screen.png"/></div><div class="hb-lcd-mode-table-panel"><table class="hb-lcd-mode-table"><colgroup><col class="hb-lcd-mode-col-state"/><col class="hb-lcd-mode-col-action"/><col class="hb-lcd-mode-col-copy"/></colgroup><tbody><tr><td class="hb-lcd-mode-state" rowspan="3">Shortly On</td><td class="hb-lcd-mode-action">Turn on</td><td class="hb-lcd-mode-copy">Press the POWER button or when the product is charging.</td></tr><tr><td class="hb-lcd-mode-action">Turn off</td><td class="hb-lcd-mode-copy">PPress the POWER button.</td></tr><tr><td class="hb-lcd-mode-action">Auto-off</td><td class="hb-lcd-mode-copy">The LCD turns off automatically and enters sleep mode after 2 minutes of inactivity.</td></tr><tr><td class="hb-lcd-mode-state" rowspan="3">Steady On (in charging or discharging state)</td><td class="hb-lcd-mode-action">Turn on</td><td class="hb-lcd-mode-copy">Press the POWER button twice when the product is powered on.</td></tr><tr><td class="hb-lcd-mode-action">Turn off</td><td class="hb-lcd-mode-copy">Press the POWER button.</td></tr><tr><td class="hb-lcd-mode-action">Auto-off</td><td class="hb-lcd-mode-copy">The LCD turns off automatically after 2 hours of inactivity.</td></tr></tbody></table></div></figure>

<p>You can also set the screen display mode in the Jackery App.</p>

### KEY COMBINATIONS

<figure aria-label="Buttons / Operation / Function" class="hb-key-combination-composition" data-component-id="HB-TABLE-KEY-COMBINATIONS" tabindex="0"><table class="hb-key-combination-table"><colgroup><col class="hb-key-col-buttons"/><col class="hb-key-col-operation"/><col class="hb-key-col-function"/></colgroup><thead><tr><th class="hb-key-buttons" scope="col">Buttons</th><th class="hb-key-operation" scope="col">Operation</th><th class="hb-key-function" scope="col">Function</th></tr></thead><tbody><tr><td class="hb-key-buttons"><div class="hb-key-button-pair"><div class="hb-key-button"><img alt="" src="assets/button-power.svg"/><p>Power Button</p></div><span class="hb-key-button-plus">+</span><div class="hb-key-button"><img alt="" src="assets/button-ac.svg"/><p>AC Power Button</p></div></div></td><td class="hb-key-operation"><span class="hb-key-duration"><img alt="" src="assets/source-clock.png"/>3s</span><p>Press and hold both for 3s</p></td><td class="hb-key-function">Turn on/off the Energy Saving Mode</td></tr><tr><td class="hb-key-buttons"><div class="hb-key-button-pair"><div class="hb-key-button"><img alt="" src="assets/button-power.svg"/><p>Power Button</p></div><span class="hb-key-button-plus">+</span><div class="hb-key-button"><img alt="" src="assets/button-dc-usb.svg"/><p>DC/USB Power Button</p></div></div></td><td class="hb-key-operation"><span class="hb-key-duration"><img alt="" src="assets/source-clock.png"/>3s</span><p>Press and hold both for 3s</p></td><td class="hb-key-function">Reset Wi-Fi and Bluetooth</td></tr><tr><td class="hb-key-buttons"><div class="hb-key-button-pair"><div class="hb-key-button"><img alt="" src="assets/button-ac.svg"/><p>DC/USB Power Button</p></div><span class="hb-key-button-plus">+</span><div class="hb-key-button"><img alt="" src="assets/button-dc-usb.svg"/><p>AC Power Button</p></div></div></td><td class="hb-key-operation"><span class="hb-key-duration"><img alt="" src="assets/source-clock.png"/>1s</span><p>Press and hold both for 1s</p></td><td class="hb-key-function">Turn on/off Wi-Fi &amp; Bluetooth</td></tr><tr><td class="hb-key-buttons"><div class="hb-key-button-pair"><div class="hb-key-button"><img alt="" src="assets/button-power.svg"/><p>Main POWER button</p></div><span class="hb-key-button-plus">+</span><div class="hb-key-button"><img alt="" src="assets/button-light.svg"/><p>LED Lignt button</p></div></div></td><td class="hb-key-operation"><span class="hb-key-duration"><img alt="" src="assets/source-clock.png"/>1s</span><p>Press and hold both for 1s</p></td><td class="hb-key-function">Turn on/off Emergency Charging Mode</td></tr></tbody></table></figure>

<span id="native-ups"></span>

## UNINTERRUPTIBLE POWER SUPPLY (UPS)

<p>Connect the product to a wall outlet with the AC charging cable, then press the AC power button and power your appliances at the same time.</p>

<p>An uninterruptible power supply (UPS) is a type of continual power system that provides automated backup electric power to a load when the mains grid power fails.</p>

<p>In the event of a sudden loss of grid power, the Explorer 1000 will automatically switch to stored power within 10 ms to keep your appliances running.</p>

<p>In UPS mode, the unit's peak output reaches 12A before power outages. As simultaneous charging/discharging is enabled in Bypass Mode, the actual output power is lower than the rated output power in this mode but returns to rated output power during outages.</p>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="ups" data-source-fragment-sha256="e47e32026fda1386a4b65f29aa08d8939d8b16f19c7043d9647b028a6d135a4b" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="ups.semantic"><img alt="AC" class="hb-reference-art hb-composite-art" src="assets/ups.png"/></div></figure>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><ul><li><p>This product does not support 0 ms switching. Do not connect it to equipment that requires a 0 ms switching power supply, such as data servers or workstations.</p></li><li><p>Before use, please test compatibility with your device multiple times.</p></li><li><p>Do not connect loads exceeding the maximum output power of the product. Otherwise, overload protection will be triggered.</p></li><li><p>The UPS function works only when a single unit is connected directly to a wall outlet.Do not connect multiple portable power stations in series (cascade connection). In a cascaded setup, the UPS function will not operate: the unit may fail to switch over during a power outage, causing connected devices to shut down.</p></li></ul></td></tr></tbody></table>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">WARNING</td><td class="manual-callout-body"><p>Do not use this product for applications such as data servers or medical devices, where a malfunction could endanger life or cause significant property damage.</p><p>For the following equipment, a loss of power supply during use could cause serious harm to personal safety or property:</p><ul><li><p>Medical devices and other equipment closely related to life safety.</p></li><li><p>Critical equipment such as social infrastructure and public services.</p></li><li><p>Business-critical enterprise equipment, etc.</p></li></ul><p>Individuals who wear a cardiac pacemaker (pacemaker implant recipients) must not use this product.</p></td></tr></tbody></table>

<span id="native-charging"></span>

## CHARGING

<p><strong>Green energy first:</strong> We advocate using green energy first. This product supports two modes of charging at the same time: solar charging and AC wall charging. When AC wall charging and solar charging are turned on at the same time, the product will give priority to solar charging, and both methods will be used to charge the battery at the maximum permissible power.</p>

<p class="hb-prose-pill">Fully charge the product before its first use.</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">NOTE</td><td class="manual-callout-body"><ul><li><p>The recommended charging temperature for the product ranges from 32°F to 113°F (0°C to 45°C), and the discharging temperature ranges from 14°F to 113°F (-10°C to 45°C). Operating the product beyond this temperature range may restrict its charging and discharging capabilities, or even prevent it from charging or discharging.</p></li><li><p>The charging power and battery capacity of the product may vary due to temperature fluctuations.</p></li></ul></td></tr></tbody></table>

### CHARGING VIA AC WALL OUTLET

<div class="container" data-source-layout="source-figure-scroll"><div class="container" data-source-layout="source-paint source-charging-ac"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="charging-ac" data-source-fragment-sha256="392f9d9acb080ef53dbb1077c27fca7b8e4cdf717c7fbd267d3bd0325dd731a7" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="charging-ac.semantic"><img alt="charging ac" class="hb-reference-art hb-composite-art" src="assets/charging-ac.png"/></div></figure><div class="container" data-source-layout="source-overlay charging-caption"><p>Connect the AC charging cable to the AC input port of the product and a wall outlet.</p></div></div></div>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><p>Make sure the AC charging cable is fully and securely plugged into the AC input port. An incomplete connection may cause unstable current, overheating, poor contact, or device malfunction.</p></td></tr></tbody></table>

<p aria-level="2" class="container" data-source-plain-title="true" role="heading"><strong>Emergency Charging Mode</strong></p>

<p>Under this mode, you can rapidly power up the portable power station using the AC charging method. This emergency charge function can be activated or deactivated through the Jackery app. When in emergency charging mode, the circular light indicating the state of charge (SOC) will blink at an increased pace.</p>

<p>* To maximize battery lifespan, it is best to charge at normal speed. Use emergency charging mode only when necessary. It's not recommended for regular, long-term use.</p>

### CHARGING VIA SOLAR PANELS (SOLD SEPARATELY)

<p>Jackery Explorer 1000 has two DC8020 input ports and is compatible with the Jackery solar panels.</p>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="charging-solar-2" data-source-fragment-sha256="9670455c9ce34cab5d34c71c913b09a5a65c52b7ccea22ac17ca9c83b297580e" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="charging-solar-2.semantic"><img alt="SolarSaga 200 × 2" class="hb-reference-art hb-composite-art" src="assets/charging-solar-2.png"/></div></figure>

<p>If one DC8020 input port needs to connect two solar panels simultaneously, please refer to the figure below for charging through the solar panel connector (sold separately, not included as standard).</p>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="charging-solar" data-source-fragment-sha256="1b63c1c49dd29ce7dc8b0a09ecde0b3d6cc56e64a3d0a52ad9443a60620a7fe2" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="charging-solar.semantic"><img alt="SolarSaga 100 Air × 4" class="hb-reference-art hb-composite-art" src="assets/charging-solar.png"/></div></figure>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><p>One DC8020 input port can be connected to at most two solar panels.</p></td></tr></tbody></table>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><p>Ensure that the input voltage for both DC input ports is the same. Failure to do so may damage the product. For example:</p><ul><li><p>Use the same model of Jackery solar panels and the same number of panels when connecting solar panels to both DC8020 Input ports.</p></li><li><p>Do not charge the product using both a car charger and a solar panel simultaneously. Doing so may blow the car fuse or result in charging failure.</p></li></ul></td></tr></tbody></table>

<p>It is recommended to use the Jackery solar panel to charge the product. Ensure that the open-circuit voltage (V<sub>oc</sub>) of the solar panel is within the DC input range (16V-60V) of the Jackery Explorer 1000. Jackery is not responsible for any damage or loss resulting from the use of third-party solar panels.</p>

### CHARGING VIA A CAR CHARGER (SOLD SEPARATELY)

<p>This product can be charged using a 12V car charger. Ensure that the car charger and the 12V car power outlet (car cigarette lighter) provide a good connection.</p>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="charging-car" data-source-fragment-sha256="543c629381d6988faa0aa1eb913d1ee20d3e097fb26a560890c1d927a99d62db" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="charging-car.semantic"><img alt="*The car charging cable is sold separately. / Vehicle" class="hb-reference-art hb-composite-art" src="assets/charging-car.png"/></div></figure>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><ul><li><p>Please start the vehicle before charging your power station.</p></li><li><p>If the vehicle is running on bumpy roads, it is forbidden to use the car charger in case it causes non-standard operation. The Company will not be responsible for any loss caused by non-standard operation.</p></li><li><p>Vehicle charging is only applicable to vehicles with 12V DC, not 24V DC. Please do not charge this product in a 24V vehicle to avoid personal injury and property loss.</p></li></ul></td></tr></tbody></table>

<span id="native-storage"></span>

## STORAGE

<p>Store the product in a dry, clean place with proper ventilation. Storage temperature and humidity:</p>

<ul><li><p>1 month: -4°F to 113°F / -20°C to 45°C (0-60%RH)</p></li><li><p>3 months: 32°F to 113°F / 0°C to 45°C (0-60%RH)</p></li><li><p>12 months: 32°F to 77°F / 0°C to 25°C (0-60%RH)</p></li></ul>

<p>If this product is stored for a long period of time (3 months - 6 months) with the power depleted, it may become unchargeable. To prevent this and maintain battery health, it is recommended to check and recharge the product every three months and perform a full charge and discharge cycle at least once every 6 to 12 months.</p>

<span id="native-troubleshooting"></span>

## TROUBLESHOOTING

<p>If any of the following fault codes appear, follow the listed corrective actions to resolve the issue. If the fault persists, please contact Jackery Customer Support.</p>

<figure aria-label="Error Code / Corrective Measures" class="hb-troubleshooting-composition" data-component-id="HB-TABLE-TROUBLESHOOTING" tabindex="0"><table class="hb-troubleshooting-table"><colgroup><col class="hb-troubleshooting-col-code"/><col class="hb-troubleshooting-col-measures"/></colgroup><thead><tr><th class="hb-troubleshooting-code" scope="col">Error Code</th><th class="hb-troubleshooting-measures" scope="col">Corrective Measures</th></tr></thead><tbody><tr><td class="hb-troubleshooting-code">F0</td><td class="hb-troubleshooting-measures">Restart the product.</td></tr><tr><td class="hb-troubleshooting-code">F1</td><td class="hb-troubleshooting-measures">Restart the product.</td></tr><tr><td class="hb-troubleshooting-code">F2</td><td class="hb-troubleshooting-measures">Restart the product.</td></tr><tr><td class="hb-troubleshooting-code">F3</td><td class="hb-troubleshooting-measures">Restart the product.</td></tr><tr><td class="hb-troubleshooting-code">F4</td><td class="hb-troubleshooting-measures">Connect the product to loads to discharge its battery until the fault disappears.</td></tr><tr><td class="hb-troubleshooting-code">F5</td><td class="hb-troubleshooting-measures">Charge the product via solar panels or an AC wall outlet until the fault disappears.</td></tr><tr><td class="hb-troubleshooting-code">F6</td><td class="hb-troubleshooting-measures">1. Wait for the grid to normalize before charging the product via an AC wall outlet.<br/>2. Check whether the air intake and exhaust vents are blocked; ensure 0.66 ft (20 cm) clearance on both sides of the product.<br/>3. Place the product in a location that is not exposed to direct sunlight or high environmental temperatures.<br/>4. Disconnect all loads from the product. Keep the product idle and wait until the fault disappears.<br/>5. 5. Restart the product.</td></tr><tr><td class="hb-troubleshooting-code">F7</td><td class="hb-troubleshooting-measures">1. Remove all DC inputs from the product.<br/>2. If you charge the product via a solar panel, check the open-circuit voltage (V<sub>oc</sub>) of the connected solar panel. The product allows a maximum DC input voltage of 60V.<br/>3. Restart the product and keep it idle. Wait until the fault disappears.</td></tr><tr><td class="hb-troubleshooting-code">F8</td><td class="hb-troubleshooting-measures">Contact Jackery Customer Support.</td></tr><tr><td class="hb-troubleshooting-code">F9</td><td class="hb-troubleshooting-measures">Remove the load connected to the USB ports of the product. Wait until the fault disappears.</td></tr><tr><td class="hb-troubleshooting-code">FE</td><td class="hb-troubleshooting-measures">Contact Jackery Customer Support.</td></tr></tbody></table></figure>

<span id="native-specifications"></span>

## SPECIFICATIONS

<h2 class="hb-subbar" id="source-spec-g">GENERAL INFO</h2>

<figure aria-label="GENERAL INFO" class="hb-spec-table-composition"><table class="manual-table manual-spec-table hb-spec-table"><colgroup><col class="hb-spec-col-label"/><col class="hb-spec-col-value"/></colgroup><tbody><tr><th class="manual-spec-label hb-spec-label" scope="row">Product Name</th><td class="manual-spec-value hb-spec-value">Jackery Explorer 1000</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Model No.</th><td class="manual-spec-value hb-spec-value">JE-1000F /JE-1000F-SG</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Capacity</th><td class="manual-spec-value hb-spec-value">1024 Wh (20Ah/51.2V⎓)</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Cell Chemistry</th><td class="manual-spec-value hb-spec-value">LiFePO₄</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Weight</th><td class="manual-spec-value hb-spec-value">About 23.4 lbs/10.6 kg</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Dimensions</th><td class="manual-spec-value hb-spec-value">12.4 × 7.9 × 9.2 in / 31.4 x 20.1 x 23.4 cm</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Cycle Life</th><td class="manual-spec-value hb-spec-value">4000 cycles to 70%+ capacity</td></tr></tbody></table></figure>

<h2 class="hb-subbar" id="source-spec-i">INPUT PORTS</h2>

<figure aria-label="INPUT PORTS" class="hb-spec-table-composition"><table class="manual-table manual-spec-table hb-spec-table"><colgroup><col class="hb-spec-col-label"/><col class="hb-spec-col-value"/></colgroup><tbody><tr><th class="manual-spec-label hb-spec-label" scope="row">1 × AC Input</th><td class="manual-spec-value hb-spec-value">Charge Mode: 100V-120V~60Hz, 15A max<br/>Bypass Mode<sup class="hb-spec-reference">①</sup>: 100V-120V~60Hz, 12A max.</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">2 × DC8020 Ports</th><td class="manual-spec-value hb-spec-value">11V-16V⎓8A Max, Double to 8A Max<br/>16V-60V⎓12A Max, Double to 21A/ 400W Max</td></tr></tbody></table></figure>

<h2 class="hb-subbar" id="source-spec-o">OUTPUT PORTS</h2>

<figure aria-label="OUTPUT PORTS" class="hb-spec-table-composition"><table class="manual-table manual-spec-table hb-spec-table"><colgroup><col class="hb-spec-col-label"/><col class="hb-spec-col-value"/></colgroup><tbody><tr><th class="manual-spec-label hb-spec-label" scope="row">3 × AC</th><td class="manual-spec-value hb-spec-value">120V~ 60Hz, 12.5A Max, 1500W Rated per port, 1500W in Total, 3000W Surge Peak</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">AC Output in Bypass Mode<sup class="hb-spec-reference">①</sup></th><td class="manual-spec-value hb-spec-value">100V-120V~60Hz, 12A max.</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">USB-C 30W</th><td class="manual-spec-value hb-spec-value">30W max, 5V⎓3A, 9V⎓3A, 12V⎓2.5A, 15V⎓2A, 20V⎓1.5A</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">USB-C 100W</th><td class="manual-spec-value hb-spec-value">100W max, 5V⎓3A, 9V⎓3A, 12V⎓3A, 15V⎓3A, 20V⎓5A</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">1 × USB-A</th><td class="manual-spec-value hb-spec-value">18W max, 5-6V⎓3A, 6-9V⎓2A, 9-12V⎓1.5A</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">1 × DC 12V Port</th><td class="manual-spec-value hb-spec-value">12V⎓10A max</td></tr></tbody></table></figure>

<h2 class="hb-subbar" id="source-spec-t">ENVIRONMENTAL OPERATING TEMPERATURE</h2>

<figure aria-label="ENVIRONMENTAL OPERATING TEMPERATURE" class="hb-spec-table-composition"><table class="manual-table manual-spec-table hb-spec-table"><colgroup><col class="hb-spec-col-label"/><col class="hb-spec-col-value"/></colgroup><tbody><tr><th class="manual-spec-label hb-spec-label" scope="row">Charging Temperature</th><td class="manual-spec-value hb-spec-value">32°F to 113°F / 0°C to 45°C</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Discharging Temperature</th><td class="manual-spec-value hb-spec-value">14°F to 113°F / -10°C to 45°C</td></tr></tbody></table></figure>

<p>※ USB Type-C® and USB-C® are registered trademarks of USB Implementers Forum.</p>

<p>①. The product can charge the battery from the AC wall outlet while delivering power through the AC output ports.</p>

<span id="native-warranty"></span>

## WARRANTY

<figure aria-label="WARRANTY" class="hb-warranty-intro-composition" data-component-id="HB-WARRANTY-LEAD"><div class="hb-warranty-intro-panel"><p><strong>This warranty applies only to customers who purchase from the official Jackery website, Jackery-branded third-party platforms, or local authorized dealers.</strong></p></div><div class="hb-warranty-local-note"><p>*Warranty period and details may vary according to local laws, regulations, and authorized dealers.</p></div></figure>

### Limited Warranty

<figure aria-label="Limited Warranty" class="hb-warranty-card" data-component-id="HB-WARRANTY-SECTION" data-warranty-card-index="1"><p>Jackery Inc. warrants to the original consumer purchaser that the Jackery product will be free from defects in workmanship and material under normal consumer use during the applicable warranty period identified in the 'Warranty Period' section below, subject to the exclusions set forth below.</p><p>This warranty statement sets forth Jackery's total and exclusive warranty obligation. We will not assume, nor authorize any person to assume for us, any other liability in connection with the sale of our products.</p></figure>

### Warranty Period

<figure aria-label="Warranty Period" class="hb-warranty-period-card" data-component-id="HB-WARRANTY-YEARS"><div class="hb-warranty-period-grid"><div aria-label="3 YEARS Standard Warranty" class="hb-warranty-period-item"><div class="hb-warranty-period-heading"><span class="hb-warranty-year-badge">3</span><div class="hb-warranty-period-title"><strong class="hb-warranty-years-unit">YEARS</strong><strong class="hb-warranty-period-label">Standard Warranty</strong></div></div><div class="hb-warranty-period-copy"><p>The standard warranty period for Jackery Explorer 1000 is 36 months. In each case, the warranty period is measured starting on the date of purchase by the original consumer purchaser. The sales receipt from the first consumer purchaser, or other reasonable documentary proof, is required in order to establish the start date of the warranty period.</p></div></div><div aria-label="2 YEARS Extended Warranty" class="hb-warranty-period-item"><div class="hb-warranty-period-heading"><span class="hb-warranty-year-badge">2</span><div class="hb-warranty-period-title"><strong class="hb-warranty-years-unit">YEARS</strong><strong class="hb-warranty-period-label">Extended Warranty</strong></div></div><div class="hb-warranty-period-copy"><p>To activate the Warranty Extension, you must register your product online or contact our customer service team at hello@jackery.com to extend the standard warranty period.</p></div></div></div></figure>

### Repair or replacement

<figure aria-label="Repair or replacement" class="hb-warranty-card" data-component-id="HB-WARRANTY-SECTION" data-warranty-card-index="2"><p>Jackery will repair or replace (at Jackery's expense) any Jackery product that fails to operate during the applicable warranty period due to a defect in workmanship or materials. The repaired/replaced product assumes the remaining warranty of the original date of purchase.</p></figure>

### Limited to Original Consumer Buyer

<figure aria-label="Limited to Original Consumer Buyer" class="hb-warranty-card" data-component-id="HB-WARRANTY-SECTION" data-warranty-card-index="3"><p>The warranty on Jackery's product is limited to the original consumer purchaser and is not transferable to any subsequent owner.</p></figure>

### Exclusions

<figure aria-label="Exclusions" class="hb-warranty-card" data-component-id="HB-WARRANTY-SECTION" data-warranty-card-index="4"><p>Jackery's warranty does not apply to:</p><ul><li>Any product that has been misused, abused, modified, damaged by accident, or used for anything other than normal consumer use as authorized in Jackery's current product literature.</li><li>Attempted repair by anyone other than an authorized facility.</li><li>Any product purchased through an online auction house.</li><li>ackery's warranty does not apply to the battery cell unless the battery cell is fully charged by you within seven days after you purchase the product and at least once every 6 months thereafter.</li></ul></figure>

### Interpretation Rights

<figure aria-label="Interpretation Rights" class="hb-warranty-card" data-component-id="HB-WARRANTY-SECTION" data-warranty-card-index="5"><p>Jackery reserves the right to final interpretation of the above after-sales policy.</p></figure>

<span id="native-app-setup"></span>

## APP SETUP

<h2 class="hb-subbar" data-source-heading-key="app.s1.h">1. Download the App and log in</h2>

<figure aria-label="Jackery App" class="hb-app-download-composition" data-component-id="HB-SPECIAL-APP"><div class="hb-app-download-grid"><div class="hb-app-download-column hb-app-download-column-store"><div class="hb-app-download-art-frame"><img alt="" aria-hidden="true" class="hb-app-download-art hb-app-download-art-store" loading="lazy" src="assets/app-store.png"/></div><div class="hb-app-download-copy hb-app-download-copy-store"><p>Search for "Jackery" in Google Play or App Store to install the App. After that, you can register and log in.</p></div></div><div class="hb-app-download-column hb-app-download-column-qr"><div class="hb-app-download-art-frame"><img alt="" aria-hidden="true" class="hb-app-download-art hb-app-download-art-qr" loading="lazy" src="assets/app-qr.png"/></div><div class="hb-app-download-copy hb-app-download-copy-qr"><p>Alternatively, scan the QR code below to download and install the App.</p></div></div></div><div class="hb-app-download-semantic"><img alt="Jackery App" class="hb-app-download-semantic-art" src="assets/app-qr.png"/></div></figure>

<h2 class="hb-subbar" data-source-heading-key="app.s2.h">2. Add device</h2>

<p>2.1 Click the button <span aria-label="+" class="hb-inline-add-device-icon" data-component-id="HB-SPECIAL-APP" role="img">+</span> to add your device;</p>

<p>2.2 Press the <strong>POWER</strong> button on the device to turn on, the Wi-Fi and Bluetooth icons on the device flash to indicate that the device has entered the network configuring mode, tap the <strong>"Icon Flashed"</strong> button and allow the App to connect to nearby devices and open Bluetooth permissions.</p>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="app-add" data-source-fragment-sha256="fc9a8ec1c41a893e5ea613e9ee6f459ca7796785ed4cbdb2064c8846b6d2578e" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="app-add.semantic"><img alt="2.1 / 2.2" class="hb-reference-art hb-composite-art" src="assets/app-add.png"/></div></figure>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="app-panel" data-source-fragment-sha256="92c940b7835a32d86dd800db4ce0bf404bdaa67b8495fef32b1223bdaae3dec5" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="app-panel.semantic"><img alt="Main Power Button / DC/USB Power Button / AC Power Button" class="hb-reference-art hb-composite-art" src="assets/app-panel.png"/></div></figure>

<p>2.3 After tapping the searched device icon, the App automatically connects the device via Bluetooth.</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">NOTE</td><td class="manual-callout-body"><p>If <strong>"the device has been bound"</strong> is prompted during the binding process, the following two ways can be used for connection:</p><ul><li><p>The device owner will share this device with other users through the App.</p></li><li><p>Press and hold the POWER button and DC/USB power button for 3 seconds to reset the device's Wi-Fi and Bluetooth, and then re-bind the device.</p></li></ul></td></tr></tbody></table>

<p>2.4 After the device is successfully connected, enter your Wi-Fi password and tap the <strong>OK</strong> button.</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">NOTE</td><td class="manual-callout-body"><p>Please select a Wi-Fi network in 2.4 GHz band. The device does not support a Wi-Fi network in the 5 GHz band.</p></td></tr></tbody></table>

<p>2.5 After the device is successfully added to the App, the Wi-Fi icon on the device will always be on.</p>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="app-results" data-source-fragment-sha256="4f2bb27855c86e943cf90e140f630ebe15469a57d97108e29ac9c6ddf4e2c3fd" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="app-results.semantic"><img alt="2.3 / 2.4 / 2.5" class="hb-reference-art hb-composite-art" src="assets/app-results.png"/></div></figure>

<p>The above screenshots are for reference only.</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><p>The Jackery app can connect to only one power station via Bluetooth at a time. Returning to the device list automatically disconnects Bluetooth. Tap the power station in the list again to reconnect automatically.</p></td></tr></tbody></table>

<h2 class="hb-subbar" data-source-heading-key="app.s3.h">3. Unbind the device</h2>

<p>Click the Settings icon in the upper right corner of the main interface of the device to enter the settings page, and click the Unbind button at the bottom of the page to unbind the device.</p>

<h2 class="hb-subbar" data-source-heading-key="app.s4.h">4. Notes</h2>

<p aria-level="2" class="container" data-source-plain-title="true" role="heading"><strong>4.1 To turn on Wi-Fi &amp; Bluetooth:</strong></p>

<ul><li><p>Wi-Fi and Bluetooth are automatically turned on after the device is on, and the Wi-Fi and Bluetooth icons on the screen light up.</p></li><li><p>Hold the DC/USB power button and the AC power button at the same time until the Wi-Fi and Bluetooth icons on the screen light up.</p></li></ul>

<p aria-level="2" class="container" data-source-plain-title="true" role="heading"><strong>4.2 To turn off Wi-Fi and Bluetooth</strong></p>

<ul><li><p>Hold the DC/USB power button and the AC power button at the same time until the Wi-Fi and Bluetooth icons on the screen are off.</p></li></ul>

<p aria-level="2" class="container" data-source-plain-title="true" role="heading"><strong>4.3 To reset Wi-Fi and Bluetooth</strong></p>

<ul><li><p>Hold the POWER button and DC/USB power button at the same time for 3 seconds to reset Wi-Fi and Bluetooth to factory settings. The connected App account will be unbound.</p></li></ul>

<p aria-level="2" class="container" data-source-plain-title="true" id="native-contact" role="heading"><strong>JACKERY INC.</strong></p>

<p>5310 Bunche Dr., Fremont, CA 94538-8301</p>

<div class="container" data-source-layout="source-figure-scroll"><div class="container" data-source-layout="source-contact-frame"><img alt="Jackery contact QR code" src="assets/source-contact-frame.png"/><div class="container" data-source-layout="source-contact-phone"><p>1-888-502-2236 <span class="container" data-contact-country="true">(US)</span></p></div><div class="container" data-source-layout="source-contact-mail"><p>hello@jackery.com</p></div><div class="container" data-source-layout="source-contact-site"><p>www.jackery.com</p></div></div></div>
