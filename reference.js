(function (root) {
  "use strict";
  const data = [
    { title: "Key Part 107 operating limits", head: ["Item", "Rule"], rows: [
      ["Small unmanned aircraft", "Less than 55 lb on takeoff, including everything on board or attached (107.3)"],
      ["Maximum altitude", "400 ft AGL, or within 400 ft of a structure and no more than 400 ft above its top (107.51(b))"],
      ["Maximum groundspeed", "87 knots (100 mph) (107.51(a))"],
      ["Minimum flight visibility", "3 statute miles from the control station (107.51(c))"],
      ["Cloud clearance", "500 ft below and 2,000 ft horizontally (107.51(d))"],
      ["Visual line of sight", "Unaided vision, except corrective lenses (107.31)"],
      ["Right of way", "Small UA yields to all aircraft, airborne vehicles, and launch and reentry vehicles (107.37)"],
      ["Alcohol", "No flying within 8 hours after drinking, while under the influence, or with 0.04 BAC or more (107.27, 91.17)"],
      ["Accident report", "Within 10 calendar days: serious injury, loss of consciousness, or property damage over $500 (107.9)"],
      ["Controlled airspace", "Prior ATC authorization for Class B, C, D, and surface Class E designated for an airport (107.41)"]
    ]},
    { title: "Night, civil twilight, and Remote ID", head: ["Item", "Rule"], rows: [
      ["Night", "Remote PIC completed initial test or training under 107.65 after April 6, 2021 (107.29(a))"],
      ["Anti-collision lighting", "Visible for at least 3 statute miles; may be dimmed but not extinguished (107.29)"],
      ["Civil twilight", "30 minutes before sunrise and 30 minutes after sunset, except Alaska (107.29(c))"],
      ["Remote ID", "Required since September 16, 2023: standard Remote ID, broadcast module, or FRIA (89.105)"],
      ["Broadcast module / FRIA", "Person manipulating the controls must see the aircraft at all times (89.115)"],
      ["ADS-B Out", "Cannot be used to meet Remote ID (89.125); may not transmit under part 107 unless authorized (107.53)"]
    ]},
    { title: "Operations over people", head: ["Category", "Main requirements"], rows: [
      ["Category 1", "0.55 lb or less throughout the operation; no exposed rotating parts that would lacerate skin (107.110)"],
      ["Category 2", "Injury no worse than 11 ft-lb of kinetic energy; declaration of compliance and label (107.115, 107.120)"],
      ["Category 3", "Injury no worse than 25 ft-lb; no open-air assemblies; closed site with notice or no sustained flight over people (107.125, 107.130)"],
      ["Category 4", "Airworthiness certificate under part 21; operate within Flight Manual limits (107.140)"],
      ["Open-air assemblies", "Categories 1, 2, and 4 need standard Remote ID or a broadcast module (107.110, 107.115, 107.140)"]
    ]},
    { title: "Certification and recurrent training", head: ["Item", "Rule"], rows: [
      ["Minimum age", "16 years for the certificate (107.61)"],
      ["UAG knowledge test", "60 questions, 2.0 hours, passing score 70 (FAA Airman Knowledge Testing Matrix)"],
      ["Retest after failure", "Wait 14 calendar days (107.71)"],
      ["Recency", "Recurrent training within the previous 24 calendar months (107.65)"],
      ["Temporary certificate", "Valid up to 120 calendar days (107.64)"],
      ["Address change", "Notify the FAA within 30 days to keep exercising privileges (107.77)"]
    ]},
    { title: "Airspace on sectional charts", head: ["Airspace", "Chart depiction"], rows: [
      ["Class B", "Solid blue lines"],
      ["Class C", "Solid magenta lines"],
      ["Class D", "Dashed blue lines"],
      ["Class E surface area for an airport", "Dashed magenta lines"],
      ["Class E from 700 ft AGL", "Magenta vignette"],
      ["Class E from 1,200 ft AGL", "Blue vignette"],
      ["Restricted / prohibited areas", "Blue hatched border with R- or P- and a number"],
      ["MOA", "Magenta hatched border"]
    ]},
    { title: "METAR and TAF codes", head: ["Code", "Meaning"], rows: [
      ["121755Z", "12th day of the month, 17:55 UTC"],
      ["27010G18KT", "Wind from 270° true at 10 knots, gusting 18"],
      ["VRB03KT", "Variable wind direction at 3 knots"],
      ["10SM", "Visibility 10 statute miles"],
      ["-RA / RA / +RA", "Light / moderate / heavy rain"],
      ["BR / FG", "Mist / fog (fog: visibility below 5/8 SM)"],
      ["FEW / SCT / BKN / OVC", "Few / scattered / broken / overcast; BKN and OVC are ceilings"],
      ["BKN025", "Broken clouds at 2,500 ft AGL"],
      ["18/12", "Temperature 18°C, dew point 12°C"],
      ["A2992", "Altimeter 29.92 inHg"],
      ["FM1500 (TAF)", "Rapid change beginning at 15:00 UTC"],
      ["TEMPO (TAF)", "Temporary fluctuations"],
      ["PROB30 (TAF)", "30% probability"]
    ]},
    { title: "Hazardous attitudes and antidotes", head: ["Attitude", "Antidote"], rows: [
      ["Anti-authority", "Follow the rules. They are usually right."],
      ["Impulsivity", "Not so fast. Think first."],
      ["Invulnerability", "It could happen to me."],
      ["Macho", "Taking chances is foolish."],
      ["Resignation", "I'm not helpless. I can make a difference."]
    ]}
  ];
  if (typeof module !== "undefined" && module.exports) module.exports = data;
  else root.P107_REFERENCE = data;
})(typeof window !== "undefined" ? window : globalThis);
