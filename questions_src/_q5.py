L = "loading"
q(L, "Weight", "Adding weight to a small unmanned aircraft generally:",
  ["Reduces performance, such as climb rate and flight time", "Improves performance", "Has no effect", "Increases battery life"],
  "Excess weight reduces performance: the aircraft climbs more slowly, uses more power, and has shorter endurance. The remote PIC must ensure the aircraft stays within the manufacturer's weight limits.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 4", True)
q(L, "Center of gravity", "The center of gravity (CG) is:",
  ["The point at which the aircraft would balance if suspended", "The center of the battery", "The point where lift is zero", "The middle of the control station"],
  "The center of gravity is the point at which an aircraft would balance if it were suspended. Its location affects stability and controllability.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 4", True)
q(L, "Center of gravity", "If the CG of a small unmanned aircraft is outside the manufacturer's limits, the aircraft may:",
  ["Become difficult or impossible to control", "Fly more efficiently", "Use less battery power", "Become more stable in all cases"],
  "Operating outside the CG limits can make the aircraft unstable or uncontrollable. Payloads and batteries should be placed so the CG stays within limits.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 4")
q(L, "Load factor", "Load factor is:",
  ["The ratio of the load supported by the aircraft to its actual weight, often expressed in Gs", "The weight of the payload divided by battery weight", "The maximum payload allowed", "The ratio of thrust to drag"],
  "Load factor is the ratio of the total load supported by the aircraft's wings or rotors to the actual weight of the aircraft, expressed in Gs.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 4")
q(L, "Load factor", "In a level, coordinated turn, load factor:",
  ["Increases as the bank angle increases", "Decreases as the bank angle increases", "Stays the same at any bank angle", "Becomes zero"],
  "In a level turn, load factor increases with bank angle. At 60 degrees of bank, the load factor is 2 Gs, so the structure supports twice the aircraft's weight.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 4; FAA-CT-8080-2H, Figure 2")
q(L, "Load factor", "An increased load factor on a small unmanned aircraft:",
  ["Increases stall speed and structural stress", "Decreases stall speed", "Has no effect on stall speed", "Reduces structural stress"],
  "As load factor increases, stall speed increases and the structure carries more load. Steep turns and abrupt maneuvers raise load factor.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 4")
q(L, "Performance", "Which factor reduces the performance of a small unmanned aircraft?",
  ["High density altitude", "Low temperature", "Low humidity", "Low elevation"],
  "High density altitude, caused by high elevation, high temperature, low pressure, or high humidity, reduces performance. Heavy loads and high load factors also reduce performance.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 8")
q(L, "Performance", "Before a flight with an added payload, the remote PIC should:",
  ["Check the manufacturer's performance data and weight limits for the aircraft", "Assume performance will not change", "Fly higher to test it", "Remove the battery label"],
  "The remote PIC should consult the manufacturer's data for weight, CG, and performance limits, and ensure any attached object is secure and does not adversely affect flight characteristics or controllability.",
  "14 CFR 107.49(e); Remote Pilot Study Guide FAA-G-8082-22, ch. 8")
q(L, "Payload", "A payload attached to a small unmanned aircraft must be:",
  ["Secure and not adversely affect the flight characteristics or controllability of the aircraft", "Lighter than the battery", "Mounted on top of the aircraft", "Approved by ATC"],
  "Prior to flight, the remote PIC must ensure that any object attached or carried by the small unmanned aircraft is secure and does not adversely affect the flight characteristics or controllability of the aircraft.",
  "14 CFR 107.49(e)")
q(L, "Battery", "Cold temperatures can affect lithium polymer batteries by:",
  ["Reducing their available capacity and performance", "Increasing their capacity", "Having no effect", "Making them lighter"],
  "Cold temperatures reduce battery performance and available capacity, which can shorten flight time. Remote pilots should follow manufacturer guidance for battery temperature.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 8")
q(L, "Stalls", "A stall occurs when:",
  ["The wing or rotor exceeds its critical angle of attack", "The aircraft runs out of battery", "The aircraft exceeds its maximum speed", "The engine stops"],
  "A stall occurs when the critical angle of attack is exceeded, regardless of airspeed, attitude, or weight.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 4")

E = "operations"
q(E, "Emergency procedures", "If a small unmanned aircraft loses its control link (lost link), the remote pilot should:",
  ["Follow the manufacturer's lost-link procedures, such as a preprogrammed return-to-home", "Immediately turn off the controller", "Wait for the battery to run out", "Call ATC for vectors"],
  "Remote pilots should know and follow the manufacturer's procedures for lost link, which often include a return-to-home or landing function. Planning for lost link before flight is part of emergency preparedness.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 5", True)
q(E, "Emergency procedures", "A flyaway is:",
  ["An uncommanded flight in which the aircraft does not respond to control inputs", "A planned flight beyond visual line of sight", "A normal return-to-home", "A landing at an alternate site"],
  "A flyaway is an uncommanded or uncontrolled flight. Remote pilots should plan contingency procedures, such as switching flight modes or activating return-to-home, and consider notifying ATC if the aircraft may enter controlled airspace or pose a hazard.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 5")
q(E, "Emergency procedures", "If a small UAS emergency could affect manned aircraft, the remote pilot should:",
  ["Notify ATC if the situation could endanger other aircraft", "Never contact ATC", "Only notify the client", "Wait until the next day"],
  "If an emergency could affect other aircraft, such as a flyaway toward an airport or into controlled airspace, the remote pilot should notify ATC.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 5")
q(E, "Crew resource management", "Crew resource management (CRM) is:",
  ["The effective use of all available resources, including people, equipment, and information, to achieve safe flight", "Managing the cost of the crew", "Scheduling crew shifts", "Programming the flight controller"],
  "CRM is the effective use of all available resources: human resources, hardware, and information. Good CRM improves situational awareness and decision-making.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 6", True)
q(E, "Crew resource management", "Before flight, the remote PIC should brief the crew on:",
  ["Roles, responsibilities, communication methods, and emergency procedures", "Only the flight time", "Only the camera settings", "The client's budget"],
  "Briefing the crew on roles, responsibilities, communication, and emergency and contingency procedures helps the team work together and respond correctly if something goes wrong.",
  "14 CFR 107.49(b); Remote Pilot Study Guide FAA-G-8082-22, ch. 6")
q(E, "Crew resource management", "Effective communication between the remote pilot and visual observer should be:",
  ["Clear, concise, and confirmed by the receiver", "Limited to hand signals at long distances", "Done only after the flight", "Avoided to reduce distractions"],
  "Effective communication is clear and concise, and the receiver should acknowledge and confirm the message. Standard terms reduce confusion.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 6")
q(E, "Radio communications", "The Common Traffic Advisory Frequency (CTAF) is used:",
  ["By pilots at airports without an operating control tower to announce their positions and intentions", "Only by ATC to issue clearances", "Only for emergency calls", "Only by military aircraft"],
  "CTAF is used by pilots at non-towered airports to announce their positions and intentions and coordinate with other traffic.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 7")
q(E, "Radio communications", "Airport advisory frequencies are listed in:",
  ["The Chart Supplement and on sectional charts", "METARs only", "The remote pilot certificate", "The Remote ID broadcast"],
  "Frequencies such as CTAF, UNICOM, and tower frequencies are published in the Chart Supplement and shown on sectional charts near the airport data.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 7")
q(E, "Radio communications", "When transmitting on an aviation radio, the pilot should:",
  ["Listen before transmitting, then speak clearly and concisely", "Transmit continuously to hold the frequency", "Speak as quickly as possible", "Use slang to save time"],
  "Pilots should listen before transmitting to avoid blocking others, and speak clearly and concisely using standard phraseology.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 7")
q(E, "Radio communications", "The emergency frequency monitored by most aviation facilities is:",
  ["121.5 MHz", "122.8 MHz", "123.0 MHz", "118.0 MHz"],
  "121.5 MHz is the international emergency frequency, monitored by most towers and Flight Service.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 7")
q(E, "Radio communications", "In the aviation phonetic alphabet, the letters 'U', 'A', and 'G' are spoken as:",
  ["Uniform, Alfa, Golf", "Uncle, Adam, George", "Union, Able, Gold", "Ultra, Alpha, Green"],
  "The ICAO phonetic alphabet uses Uniform for U, Alfa for A, and Golf for G.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 7")
q(E, "ADM", "Aeronautical decision-making (ADM) is:",
  ["A systematic approach to the mental process used by pilots to determine the best course of action", "A method of programming autopilots", "A type of weather forecast", "A maintenance checklist"],
  "ADM is a systematic approach to the mental process used by pilots to consistently determine the best course of action in response to a given set of circumstances.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 10", True)
q(E, "ADM", "The hazardous attitude of 'anti-authority' is best countered by thinking:",
  ["Follow the rules. They are usually right.", "Not so fast. Think first.", "It could happen to me.", "I'm not helpless. I can make a difference."],
  "The antidote for anti-authority is 'Follow the rules. They are usually right.' The other antidotes match impulsivity, invulnerability, macho, and resignation.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 10", True)
q(E, "ADM", "A pilot who thinks 'What's the use?' is showing which hazardous attitude?",
  ["Resignation", "Macho", "Impulsivity", "Invulnerability"],
  "Resignation is the attitude of someone who feels they cannot make a difference. The antidote is 'I'm not helpless. I can make a difference.'",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 10")
q(E, "ADM", "The antidote for the 'impulsivity' hazardous attitude is:",
  ["Not so fast. Think first.", "Follow the rules. They are usually right.", "Taking chances is foolish.", "It could happen to me."],
  "Impulsivity is the attitude of doing something quickly without thinking. The antidote is 'Not so fast. Think first.'",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 10")
q(E, "ADM", "The IMSAFE checklist helps a pilot assess:",
  ["Illness, Medication, Stress, Alcohol, Fatigue, and Eating/Emotion", "The aircraft's maintenance status", "Weather conditions", "Airspace restrictions"],
  "IMSAFE is a personal checklist: Illness, Medication, Stress, Alcohol, Fatigue, and Eating/Emotion. It helps pilots judge their fitness for flight.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 10")
q(E, "ADM", "The PAVE checklist identifies risk in which areas?",
  ["Pilot, Aircraft, enVironment, and External pressures", "Power, Altitude, Velocity, and Endurance", "Planning, Approach, Visibility, and Emergencies", "Payload, Airspace, Voltage, and Equipment"],
  "PAVE divides the risks of flight into Pilot, Aircraft, enVironment, and External pressures.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 10")
q(E, "ADM", "External pressures in ADM are:",
  ["Influences outside the flight, such as a client's desire to finish a job, that can lead to poor decisions", "Wind and turbulence", "Battery voltage limits", "ATC instructions"],
  "External pressures are influences from outside the flight, such as pressure from clients, employers, or schedules, that can push pilots to continue when it is not safe.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 10")
q(E, "Physiology", "Hyperventilation is:",
  ["Breathing too rapidly, which lowers carbon dioxide in the blood", "A lack of oxygen at altitude", "A type of fatigue", "An inner ear problem"],
  "Hyperventilation is breathing too rapidly, often caused by stress or anxiety, which lowers carbon dioxide in the blood. Slowing the breathing rate or breathing into a bag helps.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 9")
q(E, "Physiology", "Dehydration can affect a remote pilot by:",
  ["Causing fatigue, headaches, and reduced alertness", "Improving concentration", "Having no effect", "Improving night vision"],
  "Dehydration can cause fatigue, headaches, dizziness, and reduced alertness. Remote pilots often work outdoors and should drink plenty of water.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 9")
q(E, "Physiology", "Over-the-counter medications can be a concern for remote pilots because:",
  ["Some cause drowsiness or other side effects that impair performance", "They are always safe", "They improve reaction time", "They are prohibited by the FAA in all cases"],
  "Many over-the-counter medications, such as cold and allergy remedies, can cause drowsiness or other side effects. Pilots should read labels and consult a physician or aviation medical examiner if unsure.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 9")
q(E, "Physiology", "Stress and fatigue can:",
  ["Reduce attention, slow reactions, and lead to poor decisions", "Improve focus", "Have no effect on performance", "Increase night vision"],
  "Stress and fatigue degrade attention, reaction time, and judgment. Remote pilots should recognize these effects and avoid flying when impaired.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 9")
q(E, "Night vision", "At night, the eyes adapt to darkness best after about:",
  ["30 minutes in the dark", "5 minutes", "2 hours", "1 minute"],
  "The eyes take about 30 minutes to fully adapt to darkness. Bright lights can destroy night adaptation quickly.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 9")
q(E, "Night vision", "To scan for traffic at night, pilots should:",
  ["Look slightly off-center from the object, using peripheral vision", "Stare directly at the object", "Use only the display screen", "Close one eye"],
  "At night, the center of the eye is less sensitive, so off-center viewing uses the more sensitive rods in peripheral vision. Scanning in short movements also helps.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 9")
q(E, "Night illusions", "Autokinesis is an illusion in which:",
  ["A stationary light appears to move when stared at in the dark", "The horizon appears tilted", "A runway appears longer than it is", "The aircraft appears closer than it is"],
  "Autokinesis occurs when a static light appears to move when stared at for several seconds in the dark. Shifting the gaze can reduce it.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 9")
q(E, "Airport operations", "At an airport, the traffic pattern direction is usually:",
  ["Left turns, unless right turns are indicated", "Right turns, unless left turns are indicated", "Straight in only", "Determined by the remote pilot"],
  "Standard traffic patterns use left turns. Right-hand patterns are indicated in the Chart Supplement or by visual indicators.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 11")
q(E, "Airport operations", "Runway numbers correspond to the runway's magnetic direction:",
  ["Rounded to the nearest 10 degrees", "In true degrees", "Rounded to the nearest degree", "In kilometers"],
  "Runway numbers are the magnetic direction of the runway rounded to the nearest 10 degrees, with the last digit dropped. Runway 27 points roughly 270 degrees magnetic.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 11")
q(E, "Airport operations", "A windsock indicates:",
  ["Wind direction, with the sock pointing downwind, and an estimate of wind speed", "The runway heading", "The traffic pattern direction", "The ceiling height"],
  "The windsock points away from the wind, so the wind blows into its large end. The more the sock extends, the stronger the wind.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 11; FAA-CT-8080-2H, Figure 50")
q(E, "Airport operations", "Pilots operating near an airport should be especially alert for:",
  ["Manned aircraft taking off, landing, and flying in the traffic pattern", "Only ground vehicles", "Only birds", "Only other drones"],
  "Aircraft near airports fly at low altitudes in traffic patterns, on approach, and on departure. Remote pilots must not interfere with operations and traffic patterns at any airport, heliport, or seaplane base.",
  "14 CFR 107.43; Remote Pilot Study Guide FAA-G-8082-22, ch. 11")
q(E, "Airport operations", "Aircraft in a traffic pattern typically fly the downwind leg:",
  ["Parallel to the runway, in the opposite direction of landing", "Perpendicular to the runway", "Directly over the runway in the landing direction", "Away from the airport"],
  "The downwind leg is flown parallel to the runway in the direction opposite to landing. The base leg is perpendicular, and the final approach is aligned with the runway.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 11")
q(E, "Maintenance", "Who may perform maintenance on a small UAS operated under part 107 (other than Category 4)?",
  ["The owner, operator, or anyone the owner chooses, following the manufacturer's recommendations", "Only an FAA-certificated mechanic", "Only the manufacturer", "Only a repair station"],
  "Part 107 does not require certificated mechanics for small UAS maintenance, except for Category 4 aircraft with airworthiness certificates. Owners should follow the manufacturer's instructions.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 12")
q(E, "Maintenance", "Keeping maintenance records for a small UAS is:",
  ["Recommended, to document inspections, repairs, and battery cycles", "Required by part 107 for all small UAS", "Prohibited", "Required only for flights over people in Category 1"],
  "Part 107 does not require maintenance records for most small UAS, but keeping them is a recommended practice that helps track the condition of the aircraft. Category 4 aircraft have specific record requirements.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 12; 14 CFR 107.140(c)")
q(E, "Preflight inspection", "A preflight inspection of a small UAS should include:",
  ["Checking propellers, batteries, control links, firmware, and the airframe for damage", "Only checking the camera", "Only checking the weather", "Only checking the registration"],
  "A preflight inspection checks the condition of the aircraft and its components, including propellers, motors, batteries, control links, software, and any payload, to confirm it is in a condition for safe operation.",
  "14 CFR 107.15; Remote Pilot Study Guide FAA-G-8082-22, ch. 12")
q(E, "Maintenance", "A lithium polymer battery that is swollen or damaged should be:",
  ["Removed from service and handled according to the manufacturer's instructions", "Used until it fails", "Charged at a higher rate", "Punctured to release pressure"],
  "Swollen or damaged lithium batteries can catch fire. They should be removed from service and disposed of or handled as the manufacturer directs.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 12")
q(E, "Night preflight", "Before a night flight, the remote PIC should also check:",
  ["That the anti-collision lighting works and is visible for at least 3 statute miles", "That the landing gear is retracted", "That the transponder is on", "That ADS-B Out is transmitting"],
  "Night and civil twilight operations require lighted anti-collision lighting visible for at least 3 statute miles. Checking the lights is part of the preflight inspection for night operations.",
  "14 CFR 107.29; Remote Pilot ACS UA.V.F.K6")
