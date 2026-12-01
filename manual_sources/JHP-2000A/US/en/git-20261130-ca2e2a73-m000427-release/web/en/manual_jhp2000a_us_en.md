<style>
/* JHP-2000A US: page-local geometry and type size only.
   Colours, borders and panels come from the shared Web theme (prepared-document shared-style gate). */

/* Complete source panels keep a readable print width; dense ones pan on phones. */
#furo-main-content .hb-reference-figure { max-width: 48rem; margin-inline: auto; }
#furo-main-content .hb-reference-figure[data-reference-id="app-add"] { max-width: 24rem; }
#furo-main-content .hb-reference-figure[data-reference-id="led-light"],
#furo-main-content .hb-reference-figure[data-reference-id="battery-accessories"] { max-width: 40rem; }
@media (max-width: 760px) {
  #furo-main-content .hb-reference-figure[data-reference-id="overview-front"],
  #furo-main-content .hb-reference-figure[data-reference-id="overview-left"],
  #furo-main-content .hb-reference-figure[data-reference-id="overview-right"],
  #furo-main-content .hb-reference-figure[data-reference-id="lcd-map"],
  #furo-main-content .hb-reference-figure[data-reference-id="app-panel"] { overflow-x: auto; }
  #furo-main-content .hb-reference-figure[data-reference-id="overview-front"] > *,
  #furo-main-content .hb-reference-figure[data-reference-id="overview-left"] > *,
  #furo-main-content .hb-reference-figure[data-reference-id="overview-right"] > *,
  #furo-main-content .hb-reference-figure[data-reference-id="lcd-map"] > *,
  #furo-main-content .hb-reference-figure[data-reference-id="app-panel"] > * { min-width: 34rem; }
}

/* Source alignment: desktop table fits the content rail; phone scroll remains. */
@media (min-width: 761px) {
  #furo-main-content .hb-key-combination-table:has(.hb-key-button-pair) {
    min-width: 0;
    width: 100%;
  }
}

/* Geometry measured only from JHP-2000A own source. Original artwork owns its frame/fill. */
#furo-main-content [data-original-columns] {display:grid;grid-template-columns:1fr 1fr;gap:1.2rem;}
#furo-main-content [data-original-columns]>div {min-width:0;}
#furo-main-content [data-original-columns] p,#furo-main-content [data-original-columns] li {font-size:.86rem;line-height:1.42;}
#furo-main-content [data-original-scroll] {overflow-x:auto;}
#furo-main-content [data-own-frame],#furo-main-content [data-original-frame],#furo-main-content [data-contact-frame] {position:relative;container-type:inline-size;}
#furo-main-content [data-own-frame]>.hb-reference-figure {margin:0;max-width:none;}
#furo-main-content [data-original-frame]>img,#furo-main-content [data-contact-frame]>img {width:100%;display:block;margin:0;}
#furo-main-content [data-original-copy] {position:absolute;font-size:1.85cqw;line-height:1.22;}
#furo-main-content [data-original-copy] p,#furo-main-content [data-original-copy] li {font-size:inherit;line-height:inherit;margin:0 0 .25em;}
#furo-main-content [data-original-copy] ol {list-style:none;padding:0;margin:0;}
#furo-main-content [data-original-copy] ol li {margin:0 0 1.6em;}
#furo-main-content [data-original-label],#furo-main-content [data-original-frame-copy] {position:absolute;}
#furo-main-content [data-original-label] p,#furo-main-content [data-original-frame-copy] p {font-size:inherit;line-height:inherit;margin:0;}
#furo-main-content [data-original-label] {left:9%;top:29%;width:19%;font-size:3.5cqw;line-height:1.1;}
#furo-main-content [data-original-frame-copy] {left:28%;top:12%;width:70%;font-size:1.9cqw;line-height:1.15;}
#furo-main-content [data-original-frame-copy="risk"] {left:33.2%;top:20%;width:65%;font-size:2.3cqw;}
#furo-main-content [data-original-label="risk"] {left:10.8%;top:35%;}
#furo-main-content [data-contact-frame] {min-width:36rem;}
#furo-main-content [data-contact-field] {position:absolute;line-height:1.2;white-space:nowrap;}
#furo-main-content [data-contact-field] p {margin:0;font-size:inherit;line-height:inherit;}
#furo-main-content [data-contact-field="phone"] {left:9.5%;top:27.89744%;width:44%;font-size:4.2cqw;}
#furo-main-content [data-contact-field="mail"] {left:62%;top:25.94872%;width:24%;font-size:2.6cqw;}
#furo-main-content [data-contact-field="web"] {left:62%;top:54.20513%;width:24%;font-size:2.6cqw;}
#furo-main-content .hb-key-duration img {height:1.1em;width:1.1em;vertical-align:middle;margin:0 .3em 0 0;}
#furo-main-content .hb-signal-badge img {height:1em;width:auto;margin:0 .15em 0 0;}
#furo-main-content [data-original-app-heading]::before {display:none;}
#furo-main-content .hb-fcc-column {display:block;font-size:.82rem;line-height:1.3;}
#furo-main-content .hb-fcc-opening,#furo-main-content .hb-fcc-opening-copy {display:contents;}
#furo-main-content .hb-fcc-mark {float:left;width:23%!important;margin:0 .5rem .1rem 0!important;}
#furo-main-content .hb-fcc-column p {white-space:pre-line;margin:0 0 .5rem!important;}
#furo-main-content .hb-fcc-column ul {display:block;margin:.3rem 0 .65rem!important;}
#furo-main-content .hb-fcc-grid {gap:1rem;}
@media(min-width:761px){#furo-main-content .hb-lcd-mode-composition {grid-template-columns:minmax(0,.43fr) minmax(0,.57fr);gap:.25rem;}#furo-main-content .hb-lcd-mode-composition table {min-width:0;font-size:.75rem;}}
@media(max-width:760px){#furo-main-content [data-original-columns]{display:block;}#furo-main-content [data-own-frame],#furo-main-content [data-original-frame]{min-width:44rem;}}

[data-original-copy="operations-2-0"]{left:47.28435%;top:53.75723%;width:48.88179%;height:17.91908%;}
[data-original-copy="operations-2-1"]{left:6.38978%;top:82.65896%;width:90.09585%;height:9.82659%;}
[data-original-copy="operations-8-0"]{left:5.43131%;top:4.95495%;width:39.93610%;height:4.50450%;}
[data-original-copy="operations-8-1"]{left:5.75080%;top:16.21622%;width:89.13738%;height:7.65766%;}
[data-original-copy="operations-11-0"]{left:5.43131%;top:6.60793%;width:39.93610%;height:3.96476%;}
[data-original-copy="operations-17-0"]{left:5.75080%;top:6.55738%;width:89.45687%;height:19.67213%;}
[data-original-copy="operations-17-1"]{left:5.75080%;top:78.27869%;width:89.45687%;height:15.98361%;}
[data-original-copy="operations-23-0"]{left:5.75080%;top:10.81081%;width:87.85942%;height:10.81081%;}
[data-original-copy="operations-23-1"]{left:72.52396%;top:39.18919%;width:24.92013%;height:51.35135%;}
[data-original-copy="ups-2-0"]{left:32.48408%;top:72.58883%;width:64.96815%;height:20.30457%;}
[data-original-copy="charging-5-0"]{left:51.27389%;top:75.75758%;width:38.85350%;height:17.17172%;}

#furo-main-content [data-original-preface] {display:flex;align-items:center;gap:.35rem;}
#furo-main-content [data-original-preface] .hb-signal-badge {display:inline-flex;width:auto;min-width:0;flex:none;padding:.1em .3em;}
#furo-main-content [data-original-section-title] {width:100%;box-sizing:border-box;}
#furo-main-content [data-original-frame-copy="grounding"] {top:8%;font-size:1.75cqw;}
#furo-main-content [data-original-frame-copy="danger"] {top:9%;font-size:1.8cqw;}

#furo-main-content [data-original-preface] {justify-content:flex-start;}
#furo-main-content [data-original-preface] .hb-signal-badge {margin:0;font-size:.75em;}
#furo-main-content [data-original-preface]>strong {margin:0;}

#furo-main-content [data-contact-country] {font-size:2.4cqw;}

#furo-main-content .hb-spec-label {font-weight:400;}

/* Independently center native LED steps on the printed numbered circles.
   Source p13 y centers: 418.44202, 442.18858, 467.22688 pt; overlay y=406..482. */
#furo-main-content [data-original-copy="operations-23-1"] > ol {position:relative;height:100%;}
#furo-main-content [data-original-copy="operations-23-1"] > ol > li {position:absolute;left:0;width:100%;margin:0;transform:translateY(-50%);}
#furo-main-content [data-original-copy="operations-23-1"] > ol > li > p {margin:0;}
#furo-main-content [data-original-copy="operations-23-1"] > ol > li:nth-child(1) {top:16.37107%;}
#furo-main-content [data-original-copy="operations-23-1"] > ol > li:nth-child(2) {top:47.61656%;}
#furo-main-content [data-original-copy="operations-23-1"] > ol > li:nth-child(3) {top:80.56168%;}

</style>

<p class="container" data-original-preface="true"><span class="hb-signal-badge">US</span> <strong>IMPORTANT</strong></p>

<p>Congratulations on your new Jackery HomePower 2000 Plus. Please read this manual carefully before using the product, particularly the relevant precautions to ensure proper use. Keep this manual in an accessible place for future reference.</p>

<p>In compliance with laws and regulations, the right of final interpretation of this document and all related documents of this product resides with the Company. Although every effort has been made to ensure the accuracy of this manual, Jackery Inc. assumes no responsibility for any errors that may appear.</p>

<p>Please note that no further notifications will be given in case of any update, revision, or termination. <strong>For the latest version of the product manuals, visit support.jackery.com.</strong></p>

<p>* The images are for reference purposes only. Please refer to the actual product.</p>

<span id="native-safety"></span>

## IMPORTANT SAFETY INFORMATION

<div class="container" data-original-scroll="risk"><div class="container" data-original-frame="risk"><img alt="" src="assets/source-risk-frame.png"/><div class="container" data-original-label="risk"><p><strong>WARNING</strong></p></div><div class="container" data-original-frame-copy="risk"><p><strong>INSTRUCTIONS PERTAINING TO RISK OF FIRE, ELECTRIC SHOCK, OR INJURY TO PERSONS</strong></p></div></div></div>

<div class="container" data-original-columns="safety"><div class="container"><p><strong>Always follow these basic precautions when using this product.</strong></p><ul><li><p>Read all the instructions before using the product.</p></li><li><p>Do not allow children to play on the product. Close supervision of children is necessary when the product is used near children.</p></li><li><p>Avoid placing hands or fingers inside the product.</p></li><li><p>Stop using the product immediately if it has been physically damaged or modified. Improper use of the product may cause unpredictable behavior, leading to fire, explosion, or injury.</p></li><li><p>If any of the following are observed, including but not limited to overheating, emits unusual odors or smoking, leaks, or burns, stop using the product immediately and contact the dealer or our Customer Support.</p></li><li><p>Never attempt to open, repair, or modify the product. Any tampering, reassembly, or modification of the product can result in electric shock, fire, or battery damage.</p></li></ul></div><div class="container"><ul><li><p>Be aware that liquid ejected from the product may cause irritation or burns. Inappropriate or abusive use may lead to battery leakage. Avoid direct contact with leaking liquid. If the liquid contacts your eyes, seek medical help immediately. If it contacts other body parts, flush with running water and consult a medical professional without delay.</p></li><li><p>Do not expose the product to fire or excessive temperatures. Doing so may result in an explosion if the temperature exceeds 130°C (265°F).</p></li><li><p>Any use of unrecommended or non-supplied materials or parts with the product may result in a risk of fire, electric shock, or personal injury.</p></li><li><p>Do not leave the battery charging unattended for long periods. Always monitor the charging process to ensure safe operation.</p></li><li><p>To reduce the risk of electric shock, unplug the product from any power source before attempting any technical service or troubleshooting.</p></li></ul></div></div>

<p class="hb-prose-pill" data-original-section-title="true"><strong>OPERATING INSTRUCTIONS</strong></p>

<p aria-level="4" class="container" role="heading"><strong>SAVE THESE INSTRUCTIONS</strong></p>

<div class="container" data-original-columns="operating"><div class="container"><ul><li><p>Stop using the product immediately if it shows signs of damage. Discontinue use and contact customer support for assistance.</p></li><li><p>Do not charge the battery in extremely hot or cold environments and strictly adhere to the product's specified operating temperature ranges:</p><p>-Charging temperature: 14°F to 113°F (-10°C to 45°C )</p><p>-Discharging temperature: 14°F to 113°F (-10°C to 45°C )</p></li><li><p>To ensure proper air circulation, keep the product vents uncovered. The area where the product is used must have adequate airflow in a cool, dry environment to prevent overheating.</p><p>-Charging in damp or poorly ventilated spaces may cause safety hazards.</p><p>-Water can cause short circuits or damage to the charger, leading to safety risks.</p></li><li><p>Unplug the power cord from a power outlet during a storm.</p></li><li><p>Immediately turn off the product by pressing the power button if it has fallen, been dropped, or exposed to vibrations.</p></li><li><p>Ensure the device(s) are powered off before connecting them to the product.</p></li><li><p>Do not charge the product using a damaged or broken charging cord or plug.</p></li></ul></div><div class="container"><ul><li><p>Do not use the product to charge any device with a damaged or broken cable or plug.</p></li><li><p>Always unplug the charging cord by pulling the plug, not the cord, to reduce the risk of damage.</p></li><li><p>Ensure the product is properly secured when transporting it in a moving vehicle.</p></li><li><p>DO NOT place the unit upside down or on its side during use or storage.</p></li><li><p>DO NOT place the product on the floor or at a height less than 18 inches (457 mm) above the floor during operation in a workshop or repair facility.</p></li><li><p>DO NOT use the product's accessories with other devices or equipment.</p></li><li><p>Solar charge time depends on weather conditions. Place your solar panel where it will get as much direct sunlight as possible.</p></li><li><p>GROUNDING INSTRUCTION-This product must be grounded. If it should malfunction or breakdown, grounding provides a path of least resistance for electric current to reduce the risk of electric shock. This product is equipped with a cord having an equipment grounding conductor and a grounding plug. The plug must be plugged into an outlet that is properly installed and grounded in accordance with all local codes and ordinances.</p></li></ul></div></div>

<div class="container" data-original-scroll="grounding"><div class="container" data-original-frame="grounding"><img alt="" src="assets/source-grounding-frame.png"/><div class="container" data-original-label="grounding"><p><strong>WARNING</strong></p></div><div class="container" data-original-frame-copy="grounding"><p><strong>Improper connection of the equipment grounding conductor is able to result in a risk of electric shock. Check with a qualified electrician if you are in doubt as to whether the product is properly grounded. Do not modify the plug provided with the product – if it will not fit the outlet, have a proper outlet installed by a qualified electrician.</strong></p></div></div></div>

<div class="container" data-original-scroll="danger"><div class="container" data-original-frame="danger"><img alt="" src="assets/source-danger-frame.png"/><div class="container" data-original-label="danger"><p><strong>DANGER</strong></p></div><div class="container" data-original-frame-copy="danger"><p><strong>This device is intended for indoor use only (Please place this device in a similar indoor environment when using it outdoors, e.g., Home, RVs, tents, cabins, etc.).</strong></p><p><strong>※ This device is not waterproof or dustproof. Keep away from rain and humid environments during use.</strong></p></div></div></div>

<p class="hb-prose-pill" data-original-section-title="true"><strong>USER MAINTENANCE INSTRUCTIONS</strong></p>

<p>During the lifecycle of energy storage products, a certain degree of capacity and energy degradation is expected. As the number of charge and discharge cycles increases and storage time extends, this degradation will gradually intensify, which is a normal phenomenon consistent with the natural aging of battery cells.</p>

<span id="native-meaning-of-symbols"></span>

## MEANING OF SYMBOLS

<div class="hb-symbol-signal-composition"><table class="hb-symbol-signal-table"><thead><tr><th>Symbol</th><th>Meaning</th></tr></thead><tbody><tr><td class="hb-symbol-signal-label-cell"><span class="hb-signal-badge"><img alt="" src="assets/source-signal-glyph.png"/><span class="hb-signal-label">WARNING</span></span></td><td class="hb-symbol-signal-meaning-cell"><p>Hazardous practices that may result in severe injury, death, and/or property damage.</p></td></tr><tr><td class="hb-symbol-signal-label-cell"><span class="hb-signal-badge"><img alt="" src="assets/source-signal-glyph.png"/><span class="hb-signal-label">CAUTION</span></span></td><td class="hb-symbol-signal-meaning-cell"><p>Hazardous practices that may result in personal injury and/or property damage.</p></td></tr><tr><td class="hb-symbol-signal-label-cell"><span class="hb-signal-badge"><span class="hb-signal-label">NOTE</span></span></td><td class="hb-symbol-signal-meaning-cell"><p>Hazardous practices that may result in equipment damage, data loss, performance deterioration, or unanticipated results.</p></td></tr><tr><td class="hb-symbol-signal-label-cell"><span class="hb-signal-badge"><span class="hb-signal-label">TIP</span></span></td><td class="hb-symbol-signal-meaning-cell"><p>Supplements the important information or operation tips in the text.</p></td></tr></tbody></table></div>

<figure aria-label="MEANING OF SYMBOLS" class="hb-symbol-pair-composition" data-component-id="HB-TABLE-SYMBOL-ICON"><div class="hb-symbol-pair-grid"><div class="hb-symbol-panel hb-symbol-panel-1"><table class="hb-symbol-panel-table"><colgroup><col class="hb-symbol-col-icon"/><col class="hb-symbol-col-meaning"/></colgroup><thead><tr><th class="hb-symbol-icon-heading" scope="col">Symbol</th><th class="hb-symbol-meaning-heading" scope="col">Meaning</th></tr></thead><tbody><tr><td class="hb-symbol-icon"><img alt="Alerts individuals to information that must be read to avoid potential hazards or risks." class="hb-symbol-art" src="assets/symbol-01.svg"/></td><td class="hb-symbol-meaning">Alerts individuals to information that must be read to avoid potential hazards or risks.</td></tr><tr><td class="hb-symbol-icon"><img alt="Read the user manual before operation." class="hb-symbol-art" src="assets/symbol-02.svg"/></td><td class="hb-symbol-meaning">Read the user manual before operation.</td></tr><tr><td class="hb-symbol-icon"><img alt="Risk of electric shock" class="hb-symbol-art" src="assets/symbol-03.svg"/></td><td class="hb-symbol-meaning">Risk of electric shock</td></tr><tr><td class="hb-symbol-icon"><img alt="Battery charging" class="hb-symbol-art" src="assets/symbol-04.svg"/></td><td class="hb-symbol-meaning">Battery charging</td></tr><tr><td class="hb-symbol-icon"><img alt="Explosive material" class="hb-symbol-art" src="assets/symbol-05.svg"/></td><td class="hb-symbol-meaning">Explosive material</td></tr><tr><td class="hb-symbol-icon"><img alt="Heavy object" class="hb-symbol-art" src="assets/symbol-06.svg"/></td><td class="hb-symbol-meaning">Heavy object</td></tr></tbody></table></div><div class="hb-symbol-panel hb-symbol-panel-2"><table class="hb-symbol-panel-table"><colgroup><col class="hb-symbol-col-icon"/><col class="hb-symbol-col-meaning"/></colgroup><thead><tr><th class="hb-symbol-icon-heading" scope="col">Symbol</th><th class="hb-symbol-meaning-heading" scope="col">Meaning</th></tr></thead><tbody><tr><td class="hb-symbol-icon"><img alt="Do not dismantle the product." class="hb-symbol-art" src="assets/symbol-07.svg"/></td><td class="hb-symbol-meaning">Do not dismantle the product.</td></tr><tr><td class="hb-symbol-icon"><img alt="Keep the product away from fire." class="hb-symbol-art" src="assets/symbol-08.svg"/></td><td class="hb-symbol-meaning">Keep the product away from fire.</td></tr><tr><td class="hb-symbol-icon"><img alt="Keep away from children." class="hb-symbol-art" src="assets/symbol-09.svg"/></td><td class="hb-symbol-meaning">Keep away from children.</td></tr><tr><td class="hb-symbol-icon"><img alt="This symbol indicates that a lithium-ion (Li-ion) battery is inside the product and should be disposed of or recycled properly." class="hb-symbol-art" src="assets/symbol-10.svg"/></td><td class="hb-symbol-meaning">This symbol indicates that a lithium-ion (Li-ion) battery is inside the product and should be disposed of or recycled properly.</td></tr><tr><td class="hb-symbol-icon"><img alt="This symbol indicates that the product shall not be disposed of as household waste, and should be delivered to a designated collection facility for recycling. Proper disposal and recycling can help protect the environment. For more information about the disposal and recycling of this product, contact your local community, disposal service, or dealer." class="hb-symbol-art" src="assets/symbol-11.png"/></td><td class="hb-symbol-meaning">This symbol indicates that the product shall not be disposed of as household waste, and should be delivered to a designated collection facility for recycling. Proper disposal and recycling can help protect the environment. For more information about the disposal and recycling of this product, contact your local community, disposal service, or dealer.</td></tr></tbody></table></div></div></figure>

<span id="native-fcc"></span>

## FCC

<figure aria-label="FCC" class="hb-fcc-composition" data-component-id="HB-SPECIAL-FCC"><div class="hb-fcc-grid"><div class="hb-fcc-column hb-fcc-column-left"><div class="hb-fcc-opening"><img alt="FCC" class="hb-fcc-mark" loading="lazy" src="assets/fcc-mark.svg"/><div class="hb-fcc-opening-copy"><div class="line-block"><div class="line">This device complies with part 15 of the FCC Rules. Operation is subject to the following two conditions:</div><div class="line">(1) This device may not cause harmful interference, and</div><div class="line">(2) This device must accept any interference received, including interference that may cause undesired operation.</div></div></div></div><p><strong>NOTE:</strong> This equipment has been tested and found to comply with the limits for a Class B digital device, pursuant to part 15 of the FCC Rules.
These limits are designed to provide reasonable protection against harmful interference in a residential installation. This equipment generates, uses, and can radiate radio frequency energy and, if not installed and used in accordance with the instructions, may cause harmful interference to communications. However, there is no guarantee that radio interference will not occur in a</p></div><div class="hb-fcc-column hb-fcc-column-right"><p>particular installation.
If this equipment does cause harmful interference to radio or television reception, which can be determined by turning the equipment off and on, the user is encouraged to try to correct the interference by one or more of the following measures:</p><ul class="simple"><li><p>Reorient or relocate the receiving antenna.</p></li><li><p>Increase the separation between the equipment and receiver.</p></li><li><p>Connect the equipment into an outlet on a circuit different from that to which the receiver is connected.</p></li><li><p>Consult the dealer or an experienced radio/TV technician for help.</p></li></ul><p><strong>MODIFICATION:</strong> Any changes or modifications not expressly approved by the grantee of this device could void the user’s authority to operate the device.</p></div></div></figure>

<span id="native-whats-in-the-box"></span>

## WHAT'S IN THE BOX

<figure aria-label="WHAT'S IN THE BOX" class="hb-inbox-composition" data-card-count="4" data-component-id="HB-SPECIAL-INBOX" data-inbox-variant="responsive-card-grid"><ol class="hb-inbox-grid"><li class="hb-inbox-card" data-item-number="1"><img alt="Jackery HomePower 2000 Plus" class="hb-inbox-art" src="assets/inbox-unit.png"/><div class="hb-inbox-label"><p>Jackery HomePower 2000 Plus</p></div></li><li class="hb-inbox-card" data-item-number="2"><img alt="AC Charging Cable" class="hb-inbox-art" src="assets/inbox-cable.png"/><div class="hb-inbox-label"><p>AC Charging Cable</p></div></li><li class="hb-inbox-card" data-item-number="3"><img alt="USB-C Cable" class="hb-inbox-art" src="assets/inbox-usb-c-cable.png"/><div class="hb-inbox-label"><p>USB-C Cable</p></div></li><li class="hb-inbox-card" data-item-number="4"><img alt="Documents" class="hb-inbox-art" src="assets/inbox-documents.png"/><div class="hb-inbox-label"><p>Documents</p></div></li></ol><div class="hb-inbox-tip" role="note"><div class="hb-inbox-tip-label">TIPS</div><div class="hb-inbox-tip-body">The car charging cable is not included but is available for purchase separately on our website. For assistance, please contact Jackery customer service.</div></div></figure>

<span id="native-product-overview"></span>

## PRODUCT OVERVIEW

### FRONT VIEW

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="overview-front" data-source-fragment-sha256="98d9226cebb09cc6e4d9c5327af9264573addf323e161665fb37ac8b9bdf2258" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="overview-front.semantic"><img alt="Main Power Button / DC 12V Port / 12V⎓10A Max / DC/USB Power Button / USB-C 30W Output / 30W Max, 5V⎓3A, 9V⎓3A, 12V⎓2.5A, 15V⎓2A, 20V⎓1.5A / USB-A 18W Output / 18W Max, 5-6V⎓3A, 6-9V⎓2A, 9-12V⎓1.5A / USB-C 140W Output / 140W Max, 5V⎓3A, 9V⎓3A, 12V⎓3A, 15V⎓3A, 20V⎓5A, 28V⎓5A / LCD / LED Light Button / LED Light / AC1 Power Button / AC2 Power Button / AC Output / 120V~ 60Hz, 20A Max, 2400W Rated, 4800W Surge Peak" class="hb-reference-art hb-composite-art" src="assets/overview-front.png"/></div></figure>

### LEFT SIDE VIEW

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="overview-left" data-source-fragment-sha256="b68e119ea7f39e0069b56a24c7a0b9c1df921bfd6c63c226b1a5959b7e162eb1" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="overview-left.semantic"><img alt="Handle / DC Expansion Port / Connect to Battery Pack" class="hb-reference-art hb-composite-art" src="assets/overview-left.png"/></div></figure>

### RIGHT SIDE VIEW

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="overview-right" data-source-fragment-sha256="8c3d80c882b190f1157e445547ba8e65fbfab109cbf0de165c85df30e952a75d" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="overview-right.semantic"><img alt="DC Input (2×DC8020 Ports) / PV: 16-60V⎓12A Max, Double to 21A / 800W Max / Car: 11-16V⎓8A Max, Double to 8A Max / AC Input / 100V-120V~ 60 Hz, 15A Max" class="hb-reference-art hb-composite-art" src="assets/overview-right.png"/></div></figure>

<span id="native-lcd-display"></span>

## LCD DISPLAY

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="lcd-map" data-source-fragment-sha256="a25f42291a3413b4760c64566a59c112b3d0229d4763b1cb81a59c86b6d5830e" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="lcd-map.semantic"><img alt="LCD DISPLAY" class="hb-reference-art hb-composite-art" src="assets/lcd-map.png"/></div></figure>

<figure aria-label="LCD DISPLAY" class="hb-lcd-table-composition" data-component-id="HB-TABLE-LCD-ICON" tabindex="0"><table class="hb-lcd-icon-table"><colgroup><col class="hb-lcd-col-number"/><col class="hb-lcd-col-icon"/><col class="hb-lcd-col-name"/><col class="hb-lcd-col-description"/></colgroup><tbody><tr><td class="hb-lcd-number">①</td><td class="hb-lcd-icon"><img alt="Wi-Fi" class="hb-lcd-icon-art" src="assets/lcd-wifi.svg"/></td><td class="hb-lcd-name">Wi-Fi</td><td class="hb-lcd-description"><strong>On:</strong> Wi-Fi connected.<br/><strong>Blink:</strong> Ready to connect to Wi-Fi.<br/><strong>Off:</strong> Wi-Fi disconnected.</td></tr><tr><td class="hb-lcd-number">②</td><td class="hb-lcd-icon"><img alt="Bluetooth" class="hb-lcd-icon-art" src="assets/lcd-bluetooth.svg"/></td><td class="hb-lcd-name">Bluetooth</td><td class="hb-lcd-description"><strong>On:</strong> Bluetooth Connected.<br/><strong>Blink:</strong> Ready to connect to Bluetooth.<br/><strong>Off:</strong> Bluetooth disconnected.</td></tr><tr><td class="hb-lcd-number">③</td><td class="hb-lcd-icon"><img alt="Quiet Charging Mode" class="hb-lcd-icon-art" src="assets/lcd-quiet-charging.svg"/></td><td class="hb-lcd-name">Quiet Charging Mode</td><td class="hb-lcd-description"><strong>On:</strong> The noise during charging is significantly minimized, while the charging power is reduced, and the charging speed slows down.<br/><strong>Off:</strong> Quiet Charging Mode is disabled.<br/>Enable/disable this feature in the Jackery App. The setting is retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">④</td><td class="hb-lcd-icon"><img alt="Charging Plan" class="hb-lcd-icon-art" src="assets/lcd-charging-plan.svg"/></td><td class="hb-lcd-name">Charging Plan</td><td class="hb-lcd-description">Customizes the charging time of the Jackery HomePower 2000 Plus. Suitable for situations with fluctuating electricity prices, it allows for charging plans based on peak and off-peak electricity times, reducing electricity costs.<br/>Enable/disable this feature in the Jackery App. The setting is retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">⑤</td><td class="hb-lcd-icon"><img alt="Self-powered Mode" class="hb-lcd-icon-art" src="assets/lcd-self-powered.svg"/></td><td class="hb-lcd-name">Self-powered Mode</td><td class="hb-lcd-description">Maximizes the use of solar energy and reduces reliance on grid electricity by prioritizing stored solar energy, reducing electricity costs. The power station must be connected to both solar panels and the grid simultaneously, with the load power limited by bypass power.<br/>Enable/disable this feature in the Jackery App. The setting is retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">⑥</td><td class="hb-lcd-icon"><img alt="TOU Mode" class="hb-lcd-icon-art" src="assets/lcd-tou.svg"/></td><td class="hb-lcd-name">TOU Mode</td><td class="hb-lcd-description"><strong>On:</strong> TOU mode is enabled (default backup SOC: 60%). During peak periods, the product prioritizes discharging the battery to reduce peak electricity costs when the stored energy exceeds the backup SOC. During off-peak periods, the product charges the battery from the grid to achieve peak-shaving and valley-filling.<br/><strong>Off:</strong> TOU mode is disabled. The product does not follow the TOU (time-of-use) strategy and operates according to the default power supply and charging logic.<br/>Enable/disable this feature in the Jackery App. The setting is retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">⑦</td><td class="hb-lcd-icon"><img alt="UPS" class="hb-lcd-icon-art" src="assets/lcd-ups.svg"/></td><td class="hb-lcd-name">UPS</td><td class="hb-lcd-description"><strong>On:</strong> The product is in bypass mode, and the switchover time from grid power to the internal battery is 10 ms.<br/><strong>Off:</strong> The product is not in bypass mode.</td></tr><tr><td class="hb-lcd-number">⑧</td><td class="hb-lcd-icon"><img alt="AC Power Indicator" class="hb-lcd-icon-art" src="assets/lcd-ac-power.svg"/></td><td class="hb-lcd-name">AC Power Indicator</td><td class="hb-lcd-description">The AC output (pure sine wave) is on.</td></tr><tr><td class="hb-lcd-number">⑨</td><td class="hb-lcd-icon"><img alt="Output Voltage and Frequency" class="hb-lcd-icon-art" src="assets/lcd-output-voltage-frequency.svg"/></td><td class="hb-lcd-name">Output Voltage and Frequency</td><td class="hb-lcd-description">Displays the output voltage and frequency when the AC output is turned on.</td></tr><tr><td class="hb-lcd-number">⑩</td><td class="hb-lcd-icon"><img alt="Input Power" class="hb-lcd-icon-art" src="assets/lcd-input-power.svg"/></td><td class="hb-lcd-name">Input Power</td><td class="hb-lcd-description">Displays the input power in watts.</td></tr><tr><td class="hb-lcd-number">⑪</td><td class="hb-lcd-icon"><img alt="Remaining Charge Time" class="hb-lcd-icon-art" src="assets/lcd-remaining-charge-time.svg"/></td><td class="hb-lcd-name">Remaining Charge Time</td><td class="hb-lcd-description">Displays the remaining charging time.</td></tr><tr><td class="hb-lcd-number">⑫</td><td class="hb-lcd-icon"><img alt="AC Wall Charging Indicator" class="hb-lcd-icon-art" src="assets/lcd-ac-wall-charging.svg"/></td><td class="hb-lcd-name">AC Wall Charging Indicator</td><td class="hb-lcd-description">The product is charged via the AC Input using grid power.</td></tr><tr><td class="hb-lcd-number">⑬</td><td class="hb-lcd-icon"><img alt="Car Charging Indicator" class="hb-lcd-icon-art" src="assets/lcd-car-charging.svg"/></td><td class="hb-lcd-name">Car Charging Indicator</td><td class="hb-lcd-description">The product is charged via the DC Input (DC8020) using DC 12V (car charging).</td></tr><tr><td class="hb-lcd-number">⑭</td><td class="hb-lcd-icon"><img alt="Solar Charging Indicator" class="hb-lcd-icon-art" src="assets/lcd-solar-charging.svg"/></td><td class="hb-lcd-name">Solar Charging Indicator</td><td class="hb-lcd-description">The product is charged via the DC Input (DC8020) using solar panel(s).</td></tr><tr><td class="hb-lcd-number">⑮</td><td class="hb-lcd-icon"><img alt="Battery Saving Mode" class="hb-lcd-icon-art" src="assets/lcd-battery-saving.svg"/></td><td class="hb-lcd-name">Battery Saving Mode</td><td class="hb-lcd-description"><strong>On:</strong> Limits the maximum usable battery capacity to extend battery life.<br/><strong>Off:</strong> Battery Saving Mode is disabled.<br/>Enable/disable this feature in the Jackery App. The setting is retained when the device is powered off.<br/><strong>Note 1:</strong> This feature is not available when the product is connected to battery pack(s).<br/><strong>Note 2:</strong> When this feature is enabled, the product occasionally performs a full charge and discharge cycle to calibrate the SOC.</td></tr><tr><td class="hb-lcd-number">⑯</td><td class="hb-lcd-icon"><img alt="Charging Power Limit" class="hb-lcd-icon-art" src="assets/lcd-charging-power-limit.svg"/></td><td class="hb-lcd-name">Charging Power Limit</td><td class="hb-lcd-description"><strong>On:</strong> Charging Power limit is enabled in the Jackery App.<br/><strong>Off:</strong> Charging Power limit is disabled in the Jackery App.<br/>The setting is retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">⑰</td><td class="hb-lcd-icon"><img alt="Battery Power Indicator" class="hb-lcd-icon-art" src="assets/lcd-battery-power.svg"/></td><td class="hb-lcd-name">Battery Power Indicator</td><td class="hb-lcd-description">When the product is being charged, the orange circle around the battery percentage will light up in sequence. When charging other devices, the orange circle will stay on.</td></tr><tr><td class="hb-lcd-number">⑱</td><td class="hb-lcd-icon"><img alt="Low Battery Indicator" class="hb-lcd-icon-art" src="assets/lcd-low-battery.svg"/></td><td class="hb-lcd-name">Low Battery Indicator</td><td class="hb-lcd-description"><strong>On:</strong> The battery level is below 20%.<br/>Blink: The battery level is below 5%.<br/><strong>Off:</strong> The battery level is not below 20% or the product is charging.</td></tr><tr><td class="hb-lcd-number">⑲</td><td class="hb-lcd-icon"><img alt="Remaining Battery Percentage" class="hb-lcd-icon-art" src="assets/lcd-remaining-battery-percentage.svg"/></td><td class="hb-lcd-name">Remaining Battery Percentage</td><td class="hb-lcd-description">Displays the remaining battery percentage.</td></tr><tr><td class="hb-lcd-number">⑳</td><td class="hb-lcd-icon"><img alt="Discharge Timer" class="hb-lcd-icon-art" src="assets/lcd-discharge-timer.svg"/></td><td class="hb-lcd-name">Discharge Timer</td><td class="hb-lcd-description"><strong>On:</strong> A discharge timer is set.<br/><strong>Off:</strong> No discharge timer is set.<br/>Enable/disable this feature in the Jackery App. The setting is not retained when the device is powered off.</td></tr><tr><td class="hb-lcd-number">㉑</td><td class="hb-lcd-icon"><img alt="Connected Batteries" class="hb-lcd-icon-art" src="assets/lcd-connected-batteries.svg"/></td><td class="hb-lcd-name">Connected Batteries</td><td class="hb-lcd-description">Displays the quantity of battery packs if any are connected.</td></tr><tr><td class="hb-lcd-number">㉒</td><td class="hb-lcd-icon"><img alt="Energy Saving Mode" class="hb-lcd-icon-art" src="assets/lcd-energy-saving.svg"/></td><td class="hb-lcd-name">Energy Saving Mode</td><td class="hb-lcd-description">When the AC or DC output is turned on by pressing the AC1/2 or DC/USB power button:<br/><strong>On:</strong> Energy Saving Mode is enabled.<br/><strong>Off:</strong> Energy Saving Mode is disabled.</td></tr><tr><td class="hb-lcd-number" rowspan="2">㉓</td><td class="hb-lcd-icon"><img alt="High Temperature Indicator" class="hb-lcd-icon-art" src="assets/lcd-high-temperature.svg"/></td><td class="hb-lcd-name">High Temperature Indicator</td><td class="hb-lcd-description">High temperature protection is triggered. The product may stop functioning until its temperature returns to the normal operating range.</td></tr><tr><td class="hb-lcd-icon"><img alt="Low Temperature Indicator" class="hb-lcd-icon-art" src="assets/lcd-low-temperature.svg"/></td><td class="hb-lcd-name">Low Temperature Indicator</td><td class="hb-lcd-description">Low temperature protection is triggered. The product may stop functioning until its temperature returns to the normal operating range.</td></tr><tr><td class="hb-lcd-number">㉔</td><td class="hb-lcd-icon"><img alt="Fault code" class="hb-lcd-icon-art" src="assets/lcd-fault-code.svg"/></td><td class="hb-lcd-name">Fault code</td><td class="hb-lcd-description">A product error has occurred. Please refer to the Troubleshooting section for details.</td></tr><tr><td class="hb-lcd-number">㉕</td><td class="hb-lcd-icon"><img alt="Output Power" class="hb-lcd-icon-art" src="assets/lcd-output-power.svg"/></td><td class="hb-lcd-name">Output Power</td><td class="hb-lcd-description">Displays the output power in watts.</td></tr><tr><td class="hb-lcd-number">㉖</td><td class="hb-lcd-icon"><img alt="Remaining Discharge Time" class="hb-lcd-icon-art" src="assets/lcd-remaining-discharge-time.svg"/></td><td class="hb-lcd-name">Remaining Discharge Time</td><td class="hb-lcd-description">Displays the remaining discharging time.</td></tr></tbody></table></figure>

<span id="native-operations"></span>

## OPERATIONS

### POWER ON/OFF

<div class="container" data-original-scroll="assets/power-on-off.png"><div class="container" data-own-frame="assets/power-on-off.png"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="power-on-off" data-source-fragment-sha256="a5f47b11c4ec606004ebfb2ab5a40089f0c67941ce942de3ac78175244540117" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="power-on-off.semantic"><img alt="On / Press once / Off / Press and hold for 3s / 3s" class="hb-reference-art hb-composite-art" src="assets/power-on-off.png"/></div></figure><div class="container" data-original-copy="operations-2-0"><div class="container"><p><strong>Default standby time:</strong> 2 hours</p><p>The product will automatically shut down after 2 hours of inactivity, with no charging or discharging.</p><p>*The standby time can be set in the Jackery App.</p></div></div><div class="container" data-original-copy="operations-2-1"><div class="container"><p>When Energy Saving Mode is enabled, the product will automatically shut down after 12 hours if the AC or USB power button is ON but the product is neither charging nor discharging.</p></div></div></div></div>

### AC OUTPUT ON/OFF

<div class="container" data-original-scroll="assets/ac-output.png"><div class="container" data-own-frame="assets/ac-output.png"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="ac-output" data-source-fragment-sha256="e58843e6a08d04089e6bfcfd94f1ac79f8da415a2eac4a0d4961a342a703b513" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="ac-output.semantic"><img alt="On / Press once / Off / Press once" class="hb-reference-art hb-composite-art" src="assets/ac-output.png"/></div></figure><div class="container" data-original-copy="operations-8-0"><div class="container"><p><strong>Prerequisite:</strong> The product is powered on.</p></div></div><div class="container" data-original-copy="operations-8-1"><div class="container"><p>AC1 and AC2 power buttons control two separate pairs of AC outlets. Pressing each button turns its corresponding AC outlet pair on or off.</p></div></div></div></div>

### DC 12V/USB OUTPUT ON/OFF

<div class="container" data-original-scroll="assets/dc-usb-output.png"><div class="container" data-own-frame="assets/dc-usb-output.png"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="dc-usb-output" data-source-fragment-sha256="41cba5dd81a83eb2fae4129b69bbe8504d8c16b4f536a8b25316516e73fa9f9e" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="dc-usb-output.semantic"><img alt="On / Press once / Off / Press once" class="hb-reference-art hb-composite-art" src="assets/dc-usb-output.png"/></div></figure><div class="container" data-original-copy="operations-11-0"><div class="container"><p><strong>Prerequisite:</strong> The product is powered on.</p></div></div></div></div>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><ul><li><p><strong>USB-C 140W is a USB-PD Power Source 3 (PS3) high-power output port.</strong> If the connected user device or accessory does not meet safety requirements, there may be a fire risk. Before using these ports, ensure that the connected device or accessory has fire safety protection.</p></li><li><p>Only connect the Jackery HomePower 2000 Plus to devices or accessories that comply with clauses 6.3, 6.4, and 6.5 of IEC/EN/UL 62368-1 (or other equivalent standards).</p></li><li><p>To obtain maximum output power, use the USB-C to USB-C 5A cable (20V DC/5A, 100W; 28V DC/5A, 140W).</p></li></ul></td></tr></tbody></table>

<div class="hb-text-panel"><p>The product can charge your car battery using the Jackery 12V automobile battery charging cable, which is sold separately and available on our website.</p></div>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><ul><li><p>The DC 12V port is only compatible with 12V car batteries and not suitable for 24V systems.</p></li><li><p>Do not start the car while the product is charging the car battery through the 12V DC output port, as this may damage the product.</p></li><li><p>This feature is intended for emergency use only and cannot charge a dead or damaged car battery.</p></li></ul></td></tr></tbody></table>

### ENERGY SAVING MODE

<div class="container" data-original-scroll="assets/energy-saving.png"><div class="container" data-own-frame="assets/energy-saving.png"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="energy-saving" data-source-fragment-sha256="378a4c29e31fff7fa63720f06b55fbdbcb4da26e408291b4e72c4c056eee9188" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="energy-saving.semantic"><img alt="Main power button / AC1 power button / 3s / On/Off / Press and hold for 3s" class="hb-reference-art hb-composite-art" src="assets/energy-saving.png"/></div></figure><div class="container" data-original-copy="operations-17-0"><div class="container"><p>To prevent unnecessary battery consumption from forgetting to turn off the output, the product enables Energy Saving Mode by default. When the AC or DC/USB output is turned on, the Energy Saving Mode icon will be displayed on the LCD screen. If no device is connected or the connected device's power consumption is below a certain threshold (25W AC output or 2W DC/USB output) for 12 hours, the product automatically turns off the outputs. Please set the Energy Saving Mode duration in the Jackery App.</p></div></div><div class="container" data-original-copy="operations-17-1"><div class="container"><p>To disable the energy saving mode, press and hold both the AC1 power button and the main power button for more than 3 seconds. Once Energy Saving Mode is disabled, the icon will no longer appear on the LCD screen, and the product will not automatically turn off the AC or USB output.</p><p>When powering low-power devices (AC ≤ 25 W or DC/USB ≤ 2 W), disable Energy Saving Mode to prevent the output from shutting down automatically during operation.</p></div></div></div></div>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">NOTE</td><td class="manual-callout-body"><p>Energy Saving Mode resumes its previous state after powering on. Manual switching is required for mode changes.</p></td></tr></tbody></table>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">WARNING</td><td class="manual-callout-body"><p>When Energy Saving Mode is enabled, the product automatically turns off the AC output if the connected device’s power consumption remains low for the configured period. When powering devices that require continuous power, such as refrigerators, routers, security cameras, or aquarium air pumps, we recommend turning off Energy Saving Mode to prevent unexpected power loss from interrupting their operation.</p></td></tr></tbody></table>

### LED LIGHT ON/OFF

<div class="container" data-original-scroll="assets/led-light.png"><div class="container" data-own-frame="assets/led-light.png"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="led-light" data-source-fragment-sha256="987010f38416ef0404b7226e2df0a4f59728372d4f3c47caf3db6a4b648125ce" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="led-light.semantic"><img alt="LED LIGHT ON/OFF" class="hb-reference-art hb-composite-art" src="assets/led-light.png"/></div></figure><div class="container" data-original-copy="operations-23-0"><div class="container"><p><strong>The LED light has two modes:</strong> Light mode and SOS mode. In any mode, press and hold the LED light button to turn off the light.</p></div></div><div class="container" data-original-copy="operations-23-1"><ol><li><p>Press the LED Light button once to turn on the light.</p></li><li><p>Press it again to switch to SOS Mode.</p></li><li><p>Press it a third time to turn off the light.</p></li></ol></div></div></div>

### LCD SCREEN

<figure aria-label="LCD SCREEN" class="hb-lcd-mode-composition" data-component-id="HB-TABLE-LCD-MODE"><div class="hb-lcd-mode-art-panel"><img alt="LCD SCREEN" class="hb-lcd-mode-art" src="assets/lcd-screen.png"/></div><div class="hb-lcd-mode-table-panel"><table class="hb-lcd-mode-table"><colgroup><col class="hb-lcd-mode-col-state"/><col class="hb-lcd-mode-col-action"/><col class="hb-lcd-mode-col-copy"/></colgroup><tbody><tr><td class="hb-lcd-mode-state" rowspan="3">Shortly On</td><td class="hb-lcd-mode-action">Turn on</td><td class="hb-lcd-mode-copy">Press the Main Power Button or when the product is charging.</td></tr><tr><td class="hb-lcd-mode-action">Turn off</td><td class="hb-lcd-mode-copy">Press the Main Power Button.</td></tr><tr><td class="hb-lcd-mode-action">Auto-off</td><td class="hb-lcd-mode-copy">The LCD turns off automatically and enters sleep mode after 2 minutes of inactivity.</td></tr><tr><td class="hb-lcd-mode-state" rowspan="3">Steady On (in charging or discharging state)</td><td class="hb-lcd-mode-action">Turn on</td><td class="hb-lcd-mode-copy">Press the Main Power Button twice when the product is powered on.</td></tr><tr><td class="hb-lcd-mode-action">Turn off</td><td class="hb-lcd-mode-copy">Press the Main Power Button.</td></tr><tr><td class="hb-lcd-mode-action">Auto-off</td><td class="hb-lcd-mode-copy">The LCD turns off automatically after 2 hours of inactivity.</td></tr></tbody></table></div></figure>

<p>You can also set the screen display mode in the Jackery App.</p>

### KEY COMBINATION

<figure aria-label="Buttons / Operation / Function" class="hb-key-combination-composition" data-component-id="HB-TABLE-KEY-COMBINATIONS" tabindex="0"><table class="hb-key-combination-table"><colgroup><col class="hb-key-col-buttons"/><col class="hb-key-col-operation"/><col class="hb-key-col-function"/></colgroup><thead><tr><th class="hb-key-buttons" scope="col">Buttons</th><th class="hb-key-operation" scope="col">Operation</th><th class="hb-key-function" scope="col">Function</th></tr></thead><tbody><tr><td class="hb-key-buttons"><div class="hb-key-button-pair"><div class="hb-key-button"><img alt="" src="assets/button-power.svg"/><p>Main <strong>POWER</strong> button</p></div><span class="hb-key-button-plus">+</span><div class="hb-key-button"><img alt="" src="assets/button-dc-usb.svg"/><p><strong>DC/USB</strong> power button</p></div></div></td><td class="hb-key-operation"><span class="hb-key-duration"><img alt="" src="assets/source-clock.png"/>3s</span><p>Press and hold both for 3s</p></td><td class="hb-key-function">Reset Wi-Fi and Bluetooth</td></tr><tr><td class="hb-key-buttons"><div class="hb-key-button-pair"><div class="hb-key-button"><img alt="" src="assets/button-power.svg"/><p>Main <strong>POWER</strong> button</p></div><span class="hb-key-button-plus">+</span><div class="hb-key-button"><img alt="" src="assets/button-ac1.svg"/><p><strong>AC1</strong> power button</p></div></div></td><td class="hb-key-operation"><span class="hb-key-duration"><img alt="" src="assets/source-clock.png"/>3s</span><p>Press and hold both for 3s</p></td><td class="hb-key-function">Turn on/off the Energy Saving Mode</td></tr><tr><td class="hb-key-buttons"><div class="hb-key-button-pair"><div class="hb-key-button"><img alt="" src="assets/button-ac1.svg"/><p><strong>AC1</strong> power button</p></div><span class="hb-key-button-plus">+</span><div class="hb-key-button"><img alt="" src="assets/button-dc-usb.svg"/><p><strong>DC/USB</strong> power button</p></div></div></td><td class="hb-key-operation"><span class="hb-key-duration"><img alt="" src="assets/source-clock.png"/>1s</span><p>Press and hold both for 1s</p></td><td class="hb-key-function">Turn on/off Wi-Fi and Bluetooth</td></tr><tr><td class="hb-key-buttons"><div class="hb-key-button-pair"><div class="hb-key-button"><img alt="" src="assets/button-power.svg"/><p>Main <strong>POWER</strong> button</p></div><span class="hb-key-button-plus">+</span><div class="hb-key-button"><img alt="" src="assets/button-light.svg"/><p><strong>LED Light</strong> button</p></div></div></td><td class="hb-key-operation"><span class="hb-key-duration"><img alt="" src="assets/source-clock.png"/>1s</span><p>Press and hold both for 1s</p></td><td class="hb-key-function">Turn on/off Emergency Charging Mode</td></tr></tbody></table></figure>

### AC AND DC OUTPUT RESUME FUNCTION

<p>This function memorizes the output status and automatically resumes AC and DC outputs under defined conditions.</p>

<figure aria-label="Auto Resume Conditions / Not Auto Resume Conditions" class="hb-auto-resume-composition" data-component-id="HB-TABLE-AUTO-RESUME" tabindex="0"><table class="hb-auto-resume-table"><colgroup><col class="hb-auto-resume-col"/><col class="hb-auto-resume-col"/></colgroup><thead><tr><th class="hb-auto-resume-left" scope="col">Auto Resume Conditions</th><th class="hb-auto-resume-right" scope="col">Not Auto Resume Conditions</th></tr></thead><tbody><tr><td class="hb-auto-resume-left">Power-on/Restart after shutdown or restart</td><td class="hb-auto-resume-right">Manual output off (button/App)</td></tr><tr><td class="hb-auto-resume-left" rowspan="2">Battery SOC ≥ discharge limit +10% after reaching limit</td><td class="hb-auto-resume-right">Energy Saving mode output off</td></tr><tr><td class="hb-auto-resume-right">Protection-triggered output off</td></tr><tr><td class="hb-auto-resume-left">OTA upgrade completed</td><td class="hb-auto-resume-right">Discharge timer-triggered output off</td></tr></tbody></table></figure>

<span id="native-ups"></span>

## UNINTERRUPTIBLE POWER SUPPLY (UPS)

<p>Connect the product to a wall outlet with the AC charging cable, then press the AC1/2 power button and power your appliances at the same time.</p>

<div class="container" data-original-scroll="assets/ups.png"><div class="container" data-own-frame="assets/ups.png"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="ups" data-source-fragment-sha256="d4825ccd42dd3e4ab520423ba098fed8364ade945d838aadc4899443da57a325" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="ups.semantic"><img alt="UNINTERRUPTIBLE POWER SUPPLY (UPS)" class="hb-reference-art hb-composite-art" src="assets/ups.png"/></div></figure><div class="container" data-original-copy="ups-2-0"><div class="container"><p>An uninterruptible power supply (UPS) is a continuous power system that automatically supplies backup power to connected loads when grid power fails.</p><p>If grid power is suddenly lost, the HomePower 2000 Plus switches to stored power within 10 ms to keep your appliances running.</p></div></div></div></div>

<p>When operating in UPS mode, the unit works in Bypass Mode under normal grid conditions and provides up to 15 A (1800 W) of output. If the output current remains above 12 A for more than 3 hours, the output is reduced to 12 A (1440 W). Because charging and discharging may occur simultaneously in Bypass Mode, the available output power in this mode may be lower than the rated output power. During a power outage, the unit switches to battery output and returns to its rated output power.</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">WARNING</td><td class="manual-callout-body"><p>Do not use this product for applications such as data servers or medical devices, where a malfunction could endanger life or cause significant property damage.</p><p>For the following equipment, a loss of power supply during use could cause serious harm to personal safety or property:</p><ul><li><p>Medical devices and other equipment closely related to life safety.</p></li><li><p>Critical equipment such as social infrastructure and public services.</p></li><li><p>Business-critical enterprise equipment, etc.</p></li></ul><p>Individuals who wear a cardiac pacemaker (pacemaker implant recipients) must not use this product.</p></td></tr></tbody></table>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><ul><li><p>This product does not support 0 ms switching. Do not connect it to equipment that requires a 0 ms switching power supply, such as data servers or workstations.</p></li><li><p>Before use, please test compatibility with your device multiple times.</p></li><li><p>Do not connect loads exceeding the maximum output power of the product. Otherwise, overload protection will be triggered.</p></li><li><p>The UPS function works only when a single unit is connected directly to a wall outlet.Do not connect multiple portable power stations in series (cascade connection). In a cascaded setup, the UPS function will not operate: the unit may fail to switch over during a power outage, causing connected devices to shut down.</p></li></ul></td></tr></tbody></table>

<span id="native-battery-packs"></span>

## CONNECT TO BATTERY PACK(S)

<p><span class="hb-sold-separately">SOLD SEPARATELY</span></p>

<p>This product can support up to 5 battery packs to meet the need for large power capacity. For details on how to use it, please refer to the Jackery Battery Pack 2000 User Manual.</p>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="battery-stack" data-source-fragment-sha256="258cc371768c038ea67167ffdf9b17658fbd5e63b0968bf6ceed579824c65ed2" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="battery-stack.semantic"><img alt="≥ 20cm" class="hb-reference-art hb-composite-art" src="assets/battery-stack.png"/></div></figure>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><ul><li><p>Ensure all products are powered off before connecting the HomePower 2000 Plus to the Jackery Battery Pack 2000.</p></li><li><p>To ensure proper operation of the product, make sure the air intake and exhaust vents on both sides are unobstructed. Leave at least 0.66 ft (≈200 mm) of space between the vents and any objects to allow for proper heat dissipation.</p></li><li><p>When the product is used with connected battery packs, the default maximum number of stacked battery packs is 3, and the product must be placed on a flat, stable surface with sufficient load-bearing capacity.</p></li><li><p>If 4 or more battery packs need to be stacked, the product must be placed in a stable area against a wall and protected from external impact, and the necessary anti-tip securing measures must be taken.</p></li></ul></td></tr></tbody></table>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="battery-accessories" data-source-fragment-sha256="87a6e81a686261ba2a5a7c447aaf0b81d173417b6a520ea3334aa3711e5c5ac7" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="battery-accessories.semantic"><img alt="Jackery Battery Pack 2000 / Expansion Cable / Documents / Sold separately" class="hb-reference-art hb-composite-art" src="assets/battery-accessories.png"/></div></figure>

<span id="native-charging"></span>

## CHARGING

<p><strong>Green energy first:</strong> We advocate using green energy first. This product supports two modes of charging at the same time: solar charging and AC wall charging. When AC wall charging and solar charging are turned on at the same time, the product will give priority to solar charging, and both methods will be used to charge the battery at the maximum permissible power.</p>

<p class="hb-prose-pill"><strong>Fully charge the product before its first use.</strong></p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">NOTE</td><td class="manual-callout-body"><ul><li><p>The recommended charging temperature for the product ranges from 14°F to 113°F (-10°C to 45°C), and the discharging temperature ranges from 14°F to 113°F (-10°C to 45°C). Operating the product beyond this temperature range may restrict its charging and discharging capabilities, or even prevent it from charging or discharging.</p></li><li><p>The charging power and battery capacity of the product may vary due to temperature fluctuations.</p></li></ul></td></tr></tbody></table>

### CHARGING VIA AC WALL OUTLET

<div class="container" data-original-scroll="assets/charging-ac.png"><div class="container" data-own-frame="assets/charging-ac.png"><figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="charging-ac" data-source-fragment-sha256="64f38dba65889d4c98ee69b98d5b3c38ea5ffebf470a927b771598b6a66a83eb" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="charging-ac.semantic"><img alt="CHARGING VIA AC WALL OUTLET" class="hb-reference-art hb-composite-art" src="assets/charging-ac.png"/></div></figure><div class="container" data-original-copy="charging-5-0"><div class="container"><p>Connect the AC charging cable to the AC input port of the product and a wall outlet.</p></div></div></div></div>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><p>Make sure the AC charging cable is fully and securely plugged into the AC input port. An incomplete connection may cause unstable current, overheating, poor contact, or device malfunction.</p></td></tr></tbody></table>

<p class="hb-prose-pill"><strong>Emergency Charging Mode</strong></p>

<p>Under this mode, you can rapidly power up the portable power station using the AC charging method. This emergency charge function can be activated or deactivated through the Jackery App. When in emergency charging mode, the circular light indicating the state of charge (SOC) will blink at an increased pace.</p>

<p>* To maximize battery life, it is best to charge at normal speed. Use emergency charging mode only when necessary. It's not recommended for regular, long-term use.</p>

### CHARGING VIA SOLAR PANELS <span class="hb-sold-separately">SOLD SEPARATELY</span>

<p>Jackery HomePower 2000 Plus has two DC8020 input ports and is compatible with the Jackery solar panels. If one DC8020 input port needs to connect two solar panels simultaneously, please refer to the figure below for charging through the solar panel connector (sold separately, not included as standard).</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><p>One DC8020 input port can be connected to at most two solar panels.</p></td></tr></tbody></table>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="charging-solar" data-source-fragment-sha256="b247f5ec6b344a2dc807f4e9ec3aa5e5380a2eedbc668ecad20e7a1b2f9accb1" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="charging-solar.semantic"><img alt="SolarSaga 200 × 4" class="hb-reference-art hb-composite-art" src="assets/charging-solar.png"/></div></figure>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><p>Ensure that the input voltage for both DC input ports is the same. Failure to do so may damage the product. For example:</p><ul><li><p>Use the same model of Jackery solar panels and the same number of panels when connecting solar panels to both DC8020 Input ports.</p></li><li><p>Do not charge the product using both a car charger and a solar panel simultaneously. Doing so may blow the car fuse or result in charging failure.</p></li></ul></td></tr></tbody></table>

<p>It is recommended to use the Jackery solar panel to charge the product. Ensure that the open-circuit voltage (V<sub>OC</sub>) of the solar panel is within the DC input range (16V-60V) of the HomePower 2000 Plus. Jackery is not responsible for any damage or loss resulting from the use of third-party solar panels.</p>

### CHARGING VIA A CAR CHARGER <span class="hb-sold-separately">SOLD SEPARATELY</span>

<p>This product can be charged using a 12V car charger. Ensure that the car charger and the 12V car power outlet (car cigarette lighter) provide a good connection.</p>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="charging-car" data-source-fragment-sha256="c0f8aa54becff22c709d75cc322079cf2dd4ad3ef28659874f77ed51c9b4176f" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="charging-car.semantic"><img alt="Vehicle / *The car charging cable is sold separately." class="hb-reference-art hb-composite-art" src="assets/charging-car.png"/></div></figure>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><ul><li><p>Please start the vehicle before charging your power station.</p></li><li><p>If the vehicle is running on bumpy roads, it is forbidden to use the car charger in case it causes non-standard operation. The Company will not be responsible for any loss caused by non-standard operation.</p></li><li><p>Vehicle charging is only applicable to vehicles with 12V DC, not 24V DC. Please do not charge this product in a 24V vehicle to avoid personal injury and property loss.</p></li></ul></td></tr></tbody></table>

<span id="native-storage"></span>

## STORAGE

<div class="hb-text-panel"><p>Store the product in a dry, clean place with proper ventilation. Storage temperature and humidity:</p><ul><li><p>1 month: -4°F to 113°F / -20°C to 45°C (0-60%RH)</p></li><li><p>3 months: 32°F to 113°F / 0°C to 45°C (0-60%RH)</p></li><li><p>12 months: 32°F to 77°F / 0°C to 25°C (0-60%RH)</p></li></ul><p>If this product is stored for a long period of time (3 months - 6 months) with the power depleted, it may become unchargeable. To prevent this and maintain battery health, it is recommended to check and recharge the product every three months and perform a full charge and discharge cycle at least once every 6 to 12 months.</p></div>

<span id="native-troubleshooting"></span>

## TROUBLESHOOTING

<p>If any of the following fault codes appear, follow the listed corrective actions to resolve the issue. If the fault persists, please contact Jackery Customer Support.</p>

<figure aria-label="Error Code / Corrective Measures" class="hb-troubleshooting-composition" data-component-id="HB-TABLE-TROUBLESHOOTING" tabindex="0"><table class="hb-troubleshooting-table"><colgroup><col class="hb-troubleshooting-col-code"/><col class="hb-troubleshooting-col-measures"/></colgroup><thead><tr><th class="hb-troubleshooting-code" scope="col">Error Code</th><th class="hb-troubleshooting-measures" scope="col">Corrective Measures</th></tr></thead><tbody><tr><td class="hb-troubleshooting-code">F0</td><td class="hb-troubleshooting-measures">Restart the product.</td></tr><tr><td class="hb-troubleshooting-code">F1</td><td class="hb-troubleshooting-measures">Restart the product.</td></tr><tr><td class="hb-troubleshooting-code">F2</td><td class="hb-troubleshooting-measures">Restart the product.</td></tr><tr><td class="hb-troubleshooting-code">F3</td><td class="hb-troubleshooting-measures">Restart the product.</td></tr><tr><td class="hb-troubleshooting-code">F4</td><td class="hb-troubleshooting-measures">Connect the product to loads to discharge its battery until the fault disappears.</td></tr><tr><td class="hb-troubleshooting-code">F5</td><td class="hb-troubleshooting-measures">Charge the product via solar panels or an AC wall outlet until the fault disappears.</td></tr><tr><td class="hb-troubleshooting-code">F6</td><td class="hb-troubleshooting-measures">1. Wait for the grid to normalize before charging the product via an AC wall outlet.<br/>2. Check whether the air intake and exhaust vents are blocked; ensure 0.66 ft (20 cm) clearance on both sides of the product.<br/>3. Place the product in a location that is not exposed to direct sunlight or high environmental temperatures.<br/>4. Disconnect all loads from the product. Keep the product idle and wait until the fault disappears.<br/>5. Restart the product.</td></tr><tr><td class="hb-troubleshooting-code">F7</td><td class="hb-troubleshooting-measures">1. Remove all DC inputs from the product.<br/>2. Check the open-circuit voltage (V<sub>OC</sub>) of the connected solar panels. The product allows a maximum DC input voltage of 60V.<br/>3. Restart the product and keep it idle. Wait until the fault disappears.</td></tr><tr><td class="hb-troubleshooting-code">F8</td><td class="hb-troubleshooting-measures">Contact Jackery Customer Support</td></tr><tr><td class="hb-troubleshooting-code">F9</td><td class="hb-troubleshooting-measures">Remove the load connected to the USB ports of the product. Wait until the fault disappears.</td></tr><tr><td class="hb-troubleshooting-code">FC</td><td class="hb-troubleshooting-measures">1. Restart the battery packs and the HP2000 Plus, respectively.<br/>2. If the fault persists, disconnect the battery pack from the HP2000 Plus and connect them again.</td></tr><tr><td class="hb-troubleshooting-code">FE</td><td class="hb-troubleshooting-measures">Contact Jackery Customer Support.</td></tr></tbody></table></figure>

<span id="native-specifications"></span>

## SPECIFICATIONS

<h2 class="hb-subbar">GENERAL INFO</h2>

<figure aria-label="GENERAL INFO" class="hb-spec-table-composition"><table class="manual-table manual-spec-table hb-spec-table"><colgroup><col class="hb-spec-col-label"/><col class="hb-spec-col-value"/></colgroup><tbody><tr><th class="manual-spec-label hb-spec-label" scope="row">Product Name</th><td class="manual-spec-value hb-spec-value">Jackery HomePower 2000 Plus</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Model No.</th><td class="manual-spec-value hb-spec-value">JHP-2000A</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Capacity</th><td class="manual-spec-value hb-spec-value">2048 Wh (40Ah/51.2V DC)</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Cell Chemistry</th><td class="manual-spec-value hb-spec-value">LiFePO₄</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Weight</th><td class="manual-spec-value hb-spec-value">About 41.45 lbs/18.8 kg</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Dimensions</th><td class="manual-spec-value hb-spec-value">14.4 × 10.0 × 10.7 in / 36.6 × 25.5 × 27.2 cm</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Cycle Life</th><td class="manual-spec-value hb-spec-value">6000 cycles to 70%+ capacity</td></tr></tbody></table></figure>

<h2 class="hb-subbar">INPUT PORTS</h2>

<figure aria-label="INPUT PORTS" class="hb-spec-table-composition"><table class="manual-table manual-spec-table hb-spec-table"><colgroup><col class="hb-spec-col-label"/><col class="hb-spec-col-value"/></colgroup><tbody><tr><th class="manual-spec-label hb-spec-label" rowspan="2" scope="row">1 × AC Input</th><td class="manual-spec-value hb-spec-value">Charge Mode: 100V-120V~ 60Hz, 15A Max</td></tr><tr><td class="manual-spec-value hb-spec-value">Bypass Mode<sup class="hb-spec-reference">①</sup>: 100V-120V~ 60Hz, 15A Max</td></tr><tr><th class="manual-spec-label hb-spec-label" rowspan="2" scope="row">2 × DC8020 Ports</th><td class="manual-spec-value hb-spec-value">16V-60V⎓12A Max, Double to 21A / 800W Max</td></tr><tr><td class="manual-spec-value hb-spec-value">11V-16V⎓8A Max, Double to 8A Max</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">1 × DC Expansion Port</th><td class="manual-spec-value hb-spec-value">36.8V-57.6V⎓75A Max</td></tr></tbody></table></figure>

<h2 class="hb-subbar">OUTPUT PORTS</h2>

<figure aria-label="OUTPUT PORTS" class="hb-spec-table-composition"><table class="manual-table manual-spec-table hb-spec-table"><colgroup><col class="hb-spec-col-label"/><col class="hb-spec-col-value"/></colgroup><tbody><tr><th class="manual-spec-label hb-spec-label" scope="row">4 × AC Output</th><td class="manual-spec-value hb-spec-value">120V~ 60Hz, 20A Max, 2400W Rated per port, 2400W in Total, 4800W Surge Peak</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">AC Output in Bypass Mode<sup class="hb-spec-reference">①</sup></th><td class="manual-spec-value hb-spec-value">100V-120V~ 60Hz, 15A Max. (&lt;3 hours when current exceeds 12A)</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">1 × USB-A Output</th><td class="manual-spec-value hb-spec-value">18W Max, 5-6V⎓3A, 6-9V⎓2A, 9-12V⎓1.5A</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">1 × USB-C 30W Output</th><td class="manual-spec-value hb-spec-value">30W Max, 5V⎓3A, 9V⎓3A, 12V⎓2.5A, 15V⎓2A, 20V⎓1.5A</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">1 × USB-C 140W Output</th><td class="manual-spec-value hb-spec-value">140W Max, 5V⎓3A, 9V⎓3A, 12V⎓3A, 15V⎓3A, 20V⎓5A, 28V⎓5A</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">1 × DC 12V Port</th><td class="manual-spec-value hb-spec-value">12V⎓10A Max</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">1 × DC Expansion Port</th><td class="manual-spec-value hb-spec-value">36.8V-57.6V⎓55A Max</td></tr></tbody></table></figure>

<h2 class="hb-subbar">ENVIRONMENTAL OPERATING TEMPERATURE</h2>

<figure aria-label="ENVIRONMENTAL OPERATING TEMPERATURE" class="hb-spec-table-composition"><table class="manual-table manual-spec-table hb-spec-table"><colgroup><col class="hb-spec-col-label"/><col class="hb-spec-col-value"/></colgroup><tbody><tr><th class="manual-spec-label hb-spec-label" scope="row">Charge Temperature</th><td class="manual-spec-value hb-spec-value">14°F to 113°F / -10°C to 45°C</td></tr><tr><th class="manual-spec-label hb-spec-label" scope="row">Discharge Temperature</th><td class="manual-spec-value hb-spec-value">14°F to 113°F / -10°C to 45°C</td></tr></tbody></table></figure>

<p>※ USB Type-C® and USB-C® are registered trademarks of USB Implementers Forum.</p>

<p>① The product can charge the battery from the AC wall outlet while delivering power through the AC output ports.</p>

<span id="native-warranty"></span>

## WARRANTY

<figure aria-label="WARRANTY" class="hb-warranty-intro-composition" data-component-id="HB-WARRANTY-LEAD"><div class="hb-warranty-intro-panel"><p><strong>This warranty applies only to customers who purchase from the official Jackery website, Jackery-branded third-party platforms, or local authorized dealers.</strong></p></div><div class="hb-warranty-local-note"><p>*Warranty period and details may vary according to local laws, regulations, and authorized dealers.</p></div></figure>

### Limited Warranty

<figure aria-label="Limited Warranty" class="hb-warranty-card" data-component-id="HB-WARRANTY-SECTION" data-warranty-card-index="1"><p>Jackery Inc. warrants to the original consumer purchaser that the Jackery product will be free from defects in workmanship and material under normal consumer use during the applicable warranty period identified in the 'Warranty Period' section below, subject to the exclusions set forth below.</p><p>This warranty statement sets forth Jackery's total and exclusive warranty obligation. We will not assume, nor authorize any person to assume for us, any other liability in connection with the sale of our products.</p></figure>

### Warranty Period

<figure aria-label="Warranty Period" class="hb-warranty-period-card" data-component-id="HB-WARRANTY-YEARS"><div class="hb-warranty-period-grid"><div aria-label="3 YEARS Standard Warranty" class="hb-warranty-period-item"><div class="hb-warranty-period-heading"><span class="hb-warranty-year-badge">3</span><div class="hb-warranty-period-title"><strong class="hb-warranty-years-unit">YEARS</strong><strong class="hb-warranty-period-label">Standard Warranty</strong></div></div><div class="hb-warranty-period-copy"><p>The standard warranty period for Jackery HomePower 2000 Plus is 36 months. In each case, the warranty period is measured starting on the date of purchase by the original consumer purchaser. The sales receipt from the first consumer purchaser, or other reasonable documentary proof, is required in order to establish the start date of the warranty period.</p></div></div><div aria-label="2 YEARS Extended Warranty" class="hb-warranty-period-item"><div class="hb-warranty-period-heading"><span class="hb-warranty-year-badge">2</span><div class="hb-warranty-period-title"><strong class="hb-warranty-years-unit">YEARS</strong><strong class="hb-warranty-period-label">Extended Warranty</strong></div></div><div class="hb-warranty-period-copy"><p>To activate the Warranty Extension, you must register your product online or contact our customer service team at hello@jackery.com to extend the standard warranty runtime.</p></div></div></div></figure>

### Repair or replacement

<figure aria-label="Repair or replacement" class="hb-warranty-card" data-component-id="HB-WARRANTY-SECTION" data-warranty-card-index="2"><p>Jackery will repair or replace (at Jackery's expense) any Jackery product that fails to operate during the applicable warranty period due to a defect in workmanship or material. The repaired/replaced product assumes the remaining warranty of the original date of purchase.</p></figure>

### Limited to Original Consumer Buyer

<figure aria-label="Limited to Original Consumer Buyer" class="hb-warranty-card" data-component-id="HB-WARRANTY-SECTION" data-warranty-card-index="3"><p>The warranty on Jackery's product is limited to the original consumer purchaser and is not transferable to any subsequent owner.</p></figure>

### Exclusions

<figure aria-label="Exclusions" class="hb-warranty-card" data-component-id="HB-WARRANTY-SECTION" data-warranty-card-index="4"><p>Jackery's warranty does not apply to:</p><ul><li>Any product that has been misused, abused, modified, damaged by accident, or used for anything other than normal consumer use as authorized in Jackery's current product literature.</li><li>Attempted repair by anyone other than an authorized facility.</li><li>Any product purchased through an online auction house.</li><li>Jackery's warranty does not apply to the battery cell unless the battery cell is fully charged by you within seven days after you purchase the product and at least once every 6 months thereafter.</li></ul></figure>

### Interpretation Rights

<figure aria-label="Interpretation Rights" class="hb-warranty-card" data-component-id="HB-WARRANTY-SECTION" data-warranty-card-index="5"><p>Jackery reserves the right to the final interpretation of the above after-sales policy.</p></figure>

<span id="native-app-setup"></span>

## APP SETUP

<h2 class="hb-subbar" data-original-app-heading="true">1. Download the App and log in</h2>

<figure aria-label="Jackery App" class="hb-app-download-composition" data-component-id="HB-SPECIAL-APP"><div class="hb-app-download-grid"><div class="hb-app-download-column hb-app-download-column-store"><div class="hb-app-download-art-frame"><img alt="" aria-hidden="true" class="hb-app-download-art hb-app-download-art-store" loading="lazy" src="assets/app-store.png"/></div><div class="hb-app-download-copy hb-app-download-copy-store"><p>Search for "Jackery" in Google Play or App Store to install the App. After that, you can register and log in.</p></div></div><div class="hb-app-download-column hb-app-download-column-qr"><div class="hb-app-download-art-frame"><img alt="" aria-hidden="true" class="hb-app-download-art hb-app-download-art-qr" loading="lazy" src="assets/app-qr.png"/></div><div class="hb-app-download-copy hb-app-download-copy-qr"><p>Alternatively, scan the QR code below to download and install the App.</p></div></div></div><div class="hb-app-download-semantic"><img alt="Jackery App" class="hb-app-download-semantic-art" src="assets/app-qr.png"/></div></figure>

<h2 class="hb-subbar" data-original-app-heading="true">2. Add device</h2>

<p>2.1 Click the <span aria-label="+" class="hb-inline-add-device-icon" data-component-id="HB-SPECIAL-APP" role="img">+</span> button to add your device;</p>

<p>2.2 Press the <strong>POWER</strong> button on the device to turn on, the Wi-Fi and Bluetooth icons on the device flash to indicate that the device has entered the network configuration mode, tap the <strong>"Icon Flashed"</strong> button, and allow the App to connect to nearby devices and open Bluetooth permissions.</p>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="app-add" data-source-fragment-sha256="fc9a8ec1c41a893e5ea613e9ee6f459ca7796785ed4cbdb2064c8846b6d2578e" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="app-add.semantic"><img alt="2.1 / 2.2" class="hb-reference-art hb-composite-art" src="assets/app-add.png"/></div></figure>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="app-panel" data-source-fragment-sha256="bf30b65e7bcc215e869d981012f0dd1b66b6fb4b92a11f51e80a043d4284cc52" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="app-panel.semantic"><img alt="Main Power Button / DC/USB Power Button / AC1 Power Button / AC2 Power Button" class="hb-reference-art hb-composite-art" src="assets/app-panel.png"/></div></figure>

<p>2.3 After tapping the searched device icon, the App automatically connects the device via Bluetooth.</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">NOTE</td><td class="manual-callout-body"><p>If "<strong>the device has been bound</strong>" is prompted during the binding process, the following two ways can be used for connection:</p><ul><li><p>The device owner will share this device with other users through the App.</p></li><li><p>Press and hold the POWER button and DC/USB power button for 3 seconds to reset the device's Wi-Fi and Bluetooth, and then re-bind the device.</p></li></ul></td></tr></tbody></table>

<p>2.4 After the device is successfully connected, enter your Wi-Fi password and tap the <strong>OK</strong> button.</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">NOTE</td><td class="manual-callout-body"><p>Please select a Wi-Fi network in 2.4 GHz band. The device does not support a Wi-Fi network in the 5 GHz band.</p></td></tr></tbody></table>

<p>2.5 After the device is successfully added to the App, the Wi-Fi icon on the device will always be on.</p>

<figure class="hb-reference-figure" data-component-id="HB-SPECIAL-REFERENCE-FIGURE" data-reference-id="app-results" data-source-fragment-sha256="4f2bb27855c86e943cf90e140f630ebe15469a57d97108e29ac9c6ddf4e2c3fd" data-step-captions="embedded"><div class="hb-reference-semantic" data-reference-id="app-results.semantic"><img alt="2.3 / 2.4 / 2.5" class="hb-reference-art hb-composite-art" src="assets/app-results.png"/></div></figure>

<p>The above screenshots are for reference only.</p>

<table class="manual-callout-table manual-callout-table"><tbody><tr><td class="manual-callout-label">CAUTION</td><td class="manual-callout-body"><p>The Jackery App can connect to only one power station via Bluetooth at a time. Returning to the device list automatically disconnects Bluetooth. Tap the power station in the list again to reconnect automatically.</p></td></tr></tbody></table>

<h2 class="hb-subbar" data-original-app-heading="true">3. Unbind the device</h2>

<p>Click the <strong>Settings</strong> icon in the upper right corner of the main interface of the device to enter the settings page, and click the <strong>Unbind</strong> button at the bottom of the page to unbind the device.</p>

<h2 class="hb-subbar" data-original-app-heading="true">4. Notes</h2>

<p aria-level="4" class="container" role="heading"><strong>4.1 To turn on Wi-Fi &amp; Bluetooth:</strong></p>

<ul><li><p>Wi-Fi and Bluetooth are automatically turned on after the device is on, and the Wi-Fi and Bluetooth icons on the screen light up.</p></li><li><p>Hold the DC/USB power button and the AC1 power button at the same time until the Wi-Fi and Bluetooth icons on the screen light up.</p></li></ul>

<p aria-level="4" class="container" role="heading"><strong>4.2 To turn off Wi-Fi &amp; Bluetooth:</strong></p>

<p>Hold the DC/USB power button and the AC1 power button at the same time until the Wi-Fi and Bluetooth icons on the screen are off.</p>

<p aria-level="4" class="container" role="heading"><strong>4.3 To reset Wi-Fi &amp; Bluetooth：</strong></p>

<p>Hold the POWER button and DC/USB power button at the same time for 3 seconds to reset Wi-Fi and Bluetooth to factory settings. The connected App account will be unbound.</p>

<p><strong>JACKERY INC.</strong></p>

<p>5310 Bunche Dr., Fremont, CA 94538-8301</p>

<div class="container" data-original-scroll="contact"><div class="container" data-contact-frame="true"><img alt="Jackery contact QR" src="assets/source-contact-frame.png"/><div class="container" data-contact-field="phone"><p><strong>1-888-502-2236</strong> <span class="container" data-contact-country="true">(US)</span></p></div><div class="container" data-contact-field="mail"><p>hello@jackery.com</p></div><div class="container" data-contact-field="web"><p>www.jackery.com</p></div></div></div>
