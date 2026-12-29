// Original FAA Part 107 (UAG) practice questions written by Part 107 Field Prep.
// Not copied from the FAA knowledge test. Sources are listed on sources.html.
(function (root) {
  "use strict";
  const questions = [
  {
    "id": "REG-001",
    "section": "regulations",
    "topic": "Small unmanned aircraft definition",
    "question": "Under 14 CFR part 107, a small unmanned aircraft is an unmanned aircraft weighing:",
    "choices": [
      "55 pounds or less on takeoff, not counting payload",
      "Less than 55 pounds on takeoff, including everything on board or attached",
      "Less than 55 pounds empty, not counting batteries",
      "Less than 25 kilograms including the control station"
    ],
    "answerIndex": 1,
    "explanation": "Part 107 defines a small unmanned aircraft as one weighing less than 55 pounds on takeoff, including everything that is on board or otherwise attached to the aircraft. An aircraft that weighs 55 pounds or more is not a small unmanned aircraft.",
    "citation": "14 CFR 107.3",
    "free": true
  },
  {
    "id": "REG-002",
    "section": "regulations",
    "topic": "Applicability",
    "question": "Which operation is NOT subject to 14 CFR part 107?",
    "choices": [
      "A recreational flight that meets all of the conditions of 49 U.S.C. 44809",
      "A real estate photographer flying for pay",
      "A roof inspection flown by a contractor",
      "A flight by a business to survey its own property"
    ],
    "answerIndex": 0,
    "explanation": "Part 107 does not apply to aircraft subject to 49 U.S.C. 44809, the exception for limited recreational operations. Flights for business or compensation fall under part 107.",
    "citation": "14 CFR 107.1(b)(2)",
    "free": false
  },
  {
    "id": "REG-003",
    "section": "regulations",
    "topic": "Remote PIC authority",
    "question": "Who is directly responsible for, and the final authority as to, the operation of a small UAS?",
    "choices": [
      "The visual observer",
      "The owner of the aircraft",
      "The person who hired the operator",
      "The remote pilot in command"
    ],
    "answerIndex": 3,
    "explanation": "The remote pilot in command is directly responsible for and is the final authority as to the operation of the small unmanned aircraft system. A remote PIC must be designated before or during the flight.",
    "citation": "14 CFR 107.19(a)-(b)",
    "free": true
  },
  {
    "id": "REG-004",
    "section": "regulations",
    "topic": "Manipulating the controls",
    "question": "A person who does not hold a remote pilot certificate may manipulate the flight controls of a small UAS under part 107 only if:",
    "choices": [
      "The person has passed the TRUST test",
      "The flight is below 100 feet AGL",
      "The person is under the direct supervision of a remote PIC who can immediately take direct control of the flight",
      "A visual observer is present"
    ],
    "answerIndex": 2,
    "explanation": "A person without a remote pilot certificate may manipulate the controls only when under the direct supervision of a remote PIC who has the ability to immediately take direct control of the flight of the small unmanned aircraft.",
    "citation": "14 CFR 107.12(a)(2)",
    "free": false
  },
  {
    "id": "REG-005",
    "section": "regulations",
    "topic": "Accident reporting",
    "question": "A small unmanned aircraft strikes a parked car, and the repair will cost $900. When must the remote PIC report the event to the FAA?",
    "choices": [
      "Within 24 hours",
      "No later than 10 calendar days after the operation",
      "Within 30 days",
      "Only if the FAA asks for a report"
    ],
    "answerIndex": 1,
    "explanation": "A remote PIC must report to the FAA no later than 10 calendar days after an operation involving serious injury, loss of consciousness, or damage to property other than the small unmanned aircraft, unless the repair cost is $500 or less (or the fair market value is $500 or less in a total loss). A $900 repair exceeds $500, so it must be reported.",
    "citation": "14 CFR 107.9",
    "free": true
  },
  {
    "id": "REG-006",
    "section": "regulations",
    "topic": "Accident reporting",
    "question": "A small UAS damages a fence. The repair cost is $400. Is a report to the FAA required under 107.9?",
    "choices": [
      "No, because the cost of repair does not exceed $500",
      "Yes, because any property damage must be reported",
      "Yes, within 10 days",
      "No, because fences are not property"
    ],
    "answerIndex": 0,
    "explanation": "Property damage does not have to be reported when the cost of repair, including materials and labor, does not exceed $500. A $400 repair falls under that threshold, so no report is required under 107.9.",
    "citation": "14 CFR 107.9(b)(1)",
    "free": false
  },
  {
    "id": "REG-007",
    "section": "regulations",
    "topic": "Accident reporting",
    "question": "Which event must a remote PIC report to the FAA under 107.9?",
    "choices": [
      "Damage limited to the small unmanned aircraft itself",
      "A minor cut that needs no treatment and causes no loss of consciousness",
      "A battery that swells after landing",
      "An operation in which a person loses consciousness"
    ],
    "answerIndex": 3,
    "explanation": "Reporting is required for serious injury to any person or any loss of consciousness, and for qualifying damage to property other than the small unmanned aircraft. Damage only to the small unmanned aircraft itself is not a reporting trigger.",
    "citation": "14 CFR 107.9",
    "free": false
  },
  {
    "id": "REG-008",
    "section": "regulations",
    "topic": "Certificate possession",
    "question": "Where must the remote pilot certificate be while the holder exercises its privileges?",
    "choices": [
      "At the remote pilot's home office",
      "On file with the aircraft owner",
      "In the person's physical possession and readily accessible",
      "Uploaded to the FAA DroneZone"
    ],
    "answerIndex": 2,
    "explanation": "A remote PIC, owner, or person manipulating the flight controls must have the remote pilot certificate with a small UAS rating and identification in that person's physical possession and readily accessible when exercising the privileges of the certificate.",
    "citation": "14 CFR 107.7(a)(1)",
    "free": true
  },
  {
    "id": "REG-009",
    "section": "regulations",
    "topic": "Certificate inspection",
    "question": "Which of the following may request to inspect a remote pilot certificate?",
    "choices": [
      "Any member of the public",
      "Any Federal, State, or local law enforcement officer",
      "The property owner where the flight takes place",
      "An airport tenant"
    ],
    "answerIndex": 1,
    "explanation": "The certificate and identification must be presented on request from the Administrator, an authorized NTSB representative, any Federal, State, or local law enforcement officer, or an authorized TSA representative.",
    "citation": "14 CFR 107.7(a)(2)",
    "free": false
  },
  {
    "id": "REG-010",
    "section": "regulations",
    "topic": "Registration",
    "question": "Which statement about registration is correct for operations under part 107?",
    "choices": [
      "All small unmanned aircraft flown under part 107 must be registered, including those weighing 0.55 lb or less",
      "Only aircraft weighing more than 55 lb must be registered",
      "Registration is optional for commercial flights",
      "Only aircraft flown at night must be registered"
    ],
    "answerIndex": 0,
    "explanation": "Part 107 requires compliance with the registration provisions of 91.203(a)(2). The registration exemption for aircraft weighing 0.55 pounds or less applies only to aircraft operated exclusively under 49 U.S.C. 44809, so aircraft flown under part 107 must be registered regardless of weight.",
    "citation": "14 CFR 107.13; 14 CFR 48.15",
    "free": false
  },
  {
    "id": "REG-011",
    "section": "regulations",
    "topic": "Safe operation",
    "question": "When must the remote PIC check that the small UAS is in a condition for safe operation?",
    "choices": [
      "Once per month",
      "Only after maintenance",
      "Only before the first flight of the day",
      "Prior to each flight"
    ],
    "answerIndex": 3,
    "explanation": "No person may operate a small UAS unless it is in a condition for safe operation, and prior to each flight the remote PIC must check the system to determine whether it is in a condition for safe operation.",
    "citation": "14 CFR 107.15(a)",
    "free": false
  },
  {
    "id": "REG-012",
    "section": "regulations",
    "topic": "Safe operation",
    "question": "During a flight, the remote pilot notices that a propeller is cracked. What does 107.15 require?",
    "choices": [
      "The flight may continue if it stays below 100 feet",
      "The flight may continue until the battery runs low",
      "The flight may not continue if the pilot knows or has reason to know the aircraft is no longer in a condition for safe operation",
      "Nothing, because the preflight check was already done"
    ],
    "answerIndex": 2,
    "explanation": "No person may continue flight of the small unmanned aircraft when he or she knows or has reason to know that the small unmanned aircraft system is no longer in a condition for safe operation.",
    "citation": "14 CFR 107.15(b)",
    "free": false
  },
  {
    "id": "REG-013",
    "section": "regulations",
    "topic": "Medical condition",
    "question": "A visual observer has taken medication that makes them drowsy. Under 107.17, the observer:",
    "choices": [
      "May act as an observer because observers do not fly the aircraft",
      "May not act as a visual observer if they know or have reason to know the condition would interfere with safe operation",
      "May act as an observer if the remote PIC agrees",
      "May act as an observer below 200 feet"
    ],
    "answerIndex": 1,
    "explanation": "No person may manipulate the flight controls or act as remote PIC, visual observer, or direct participant if he or she knows or has reason to know of a physical or mental condition that would interfere with safe operation.",
    "citation": "14 CFR 107.17",
    "free": false
  },
  {
    "id": "REG-014",
    "section": "regulations",
    "topic": "In-flight emergency",
    "question": "During an in-flight emergency requiring immediate action, the remote PIC:",
    "choices": [
      "May deviate from any rule of part 107 to the extent necessary to meet the emergency",
      "May not deviate from any rule",
      "Must request a waiver before deviating",
      "Must land only at a designated site"
    ],
    "answerIndex": 0,
    "explanation": "In an in-flight emergency requiring immediate action, the remote PIC may deviate from any rule of part 107 to the extent necessary to meet that emergency. A written report of the deviation must be sent to the Administrator upon request.",
    "citation": "14 CFR 107.21",
    "free": false
  },
  {
    "id": "REG-015",
    "section": "regulations",
    "topic": "In-flight emergency",
    "question": "A remote PIC deviated from a part 107 rule during an emergency. A written report of the deviation must be sent:",
    "choices": [
      "Automatically within 10 days",
      "Only if someone was injured",
      "Within 24 hours to the local FSDO",
      "Upon request of the Administrator"
    ],
    "answerIndex": 3,
    "explanation": "Each remote PIC who deviates from a rule under the in-flight emergency provision must, upon request of the Administrator, send a written report of that deviation to the Administrator.",
    "citation": "14 CFR 107.21(b)",
    "free": false
  },
  {
    "id": "REG-016",
    "section": "regulations",
    "topic": "Hazardous operation",
    "question": "Dropping an object from a small unmanned aircraft is prohibited when:",
    "choices": [
      "The object weighs more than 1 pound",
      "The flight is for compensation",
      "It creates an undue hazard to persons or property",
      "The aircraft is flying above 200 feet"
    ],
    "answerIndex": 2,
    "explanation": "No person may allow an object to be dropped from a small unmanned aircraft in a manner that creates an undue hazard to persons or property. Part 107 also prohibits operating in a careless or reckless manner so as to endanger the life or property of another.",
    "citation": "14 CFR 107.23",
    "free": false
  },
  {
    "id": "REG-017",
    "section": "regulations",
    "topic": "Moving vehicle",
    "question": "When may a small UAS be operated from a moving land vehicle under part 107?",
    "choices": [
      "Whenever the vehicle travels under 25 mph",
      "Only when the aircraft is flown over a sparsely populated area and is not transporting another person's property for compensation or hire",
      "Only in Class G airspace near an airport",
      "Never, under any circumstances"
    ],
    "answerIndex": 1,
    "explanation": "Operating from a moving land or water-borne vehicle is allowed only if the small unmanned aircraft is flown over a sparsely populated area and is not transporting another person's property for compensation or hire. Operating from a moving aircraft is not allowed.",
    "citation": "14 CFR 107.25",
    "free": false
  },
  {
    "id": "REG-018",
    "section": "regulations",
    "topic": "Moving vehicle",
    "question": "May a remote pilot operate a small UAS from a moving aircraft?",
    "choices": [
      "No, part 107 prohibits operating a small UAS from a moving aircraft",
      "Yes, if the aircraft is flying below 400 feet",
      "Yes, with a visual observer on board",
      "Yes, in uncontrolled airspace"
    ],
    "answerIndex": 0,
    "explanation": "No person may operate a small unmanned aircraft system from a moving aircraft. The limited allowance for moving platforms applies only to moving land or water-borne vehicles under specific conditions.",
    "citation": "14 CFR 107.25(a)",
    "free": false
  },
  {
    "id": "REG-019",
    "section": "regulations",
    "topic": "Alcohol or drugs",
    "question": "How long after consuming any alcoholic beverage must a remote pilot wait before acting as a crewmember?",
    "choices": [
      "4 hours",
      "12 hours",
      "24 hours",
      "8 hours"
    ],
    "answerIndex": 3,
    "explanation": "Part 107 applies the provisions of 91.17 to the remote PIC, the person manipulating the controls, and the visual observer. Under 91.17, no person may act as a crewmember within 8 hours after the consumption of any alcoholic beverage.",
    "citation": "14 CFR 107.27; 14 CFR 91.17(a)(1)",
    "free": true
  },
  {
    "id": "REG-020",
    "section": "regulations",
    "topic": "Alcohol or drugs",
    "question": "What blood alcohol concentration prohibits a person from acting as a remote PIC, even if 8 hours have passed since drinking?",
    "choices": [
      "0.08 percent or greater",
      "0.02 percent or greater",
      "0.04 percent or greater",
      "0.10 percent or greater"
    ],
    "answerIndex": 2,
    "explanation": "Under 91.17, which applies through 107.27, no person may act as a crewmember while having an alcohol concentration of 0.04 or greater in a blood or breath specimen, or while under the influence of alcohol.",
    "citation": "14 CFR 91.17(a)(4)",
    "free": false
  },
  {
    "id": "REG-021",
    "section": "regulations",
    "topic": "Alcohol or drugs",
    "question": "Refusing to submit to an alcohol test requested by a law enforcement officer is grounds for:",
    "choices": [
      "A fine only, with no effect on the certificate",
      "Denial of a remote pilot certificate application for up to 1 year, or suspension or revocation of the certificate",
      "A 14-day waiting period before the next flight",
      "Nothing, because remote pilots are not crewmembers"
    ],
    "answerIndex": 1,
    "explanation": "Refusing to submit to an alcohol test when requested by a law enforcement officer, or refusing to furnish test results requested by the Administrator, is grounds for denial of an application for up to 1 year after the refusal, or suspension or revocation of a remote pilot certificate.",
    "citation": "14 CFR 107.59",
    "free": false
  },
  {
    "id": "REG-022",
    "section": "regulations",
    "topic": "Night operations",
    "question": "To fly a small UAS at night, the remote PIC must have:",
    "choices": [
      "Completed an initial knowledge test or training, as applicable, under 107.65 after April 6, 2021",
      "A waiver issued before April 21, 2021",
      "A part 61 pilot certificate",
      "Completed a night flight course with a CFI"
    ],
    "answerIndex": 0,
    "explanation": "Night operations require that the remote PIC has completed an initial knowledge test or training, as applicable, under 107.65 after April 6, 2021, and that the aircraft has the required anti-collision lighting.",
    "citation": "14 CFR 107.29(a)(1)",
    "free": true
  },
  {
    "id": "REG-023",
    "section": "regulations",
    "topic": "Night operations",
    "question": "What anti-collision lighting is required for flight at night or during civil twilight?",
    "choices": [
      "Steady navigation lights visible for 1 statute mile",
      "Any light visible from the control station",
      "Strobe lights visible for 5 nautical miles",
      "Lighted anti-collision lighting visible for at least 3 statute miles with a flash rate sufficient to avoid a collision"
    ],
    "answerIndex": 3,
    "explanation": "The small unmanned aircraft must have lighted anti-collision lighting visible for at least 3 statute miles that has a flash rate sufficient to avoid a collision. The remote PIC may reduce the intensity of, but may not extinguish, the lighting if operating conditions make that safer.",
    "citation": "14 CFR 107.29(a)(2), (b)",
    "free": false
  },
  {
    "id": "REG-024",
    "section": "regulations",
    "topic": "Night operations",
    "question": "May the remote PIC turn off the anti-collision lights during a night flight if they are distracting?",
    "choices": [
      "Yes, if the aircraft stays below 100 feet",
      "Yes, at any time",
      "No, the intensity may be reduced but the lights may not be extinguished",
      "Yes, if a visual observer is used"
    ],
    "answerIndex": 2,
    "explanation": "The remote PIC may reduce the intensity of, but may not extinguish, the anti-collision lighting if he or she determines that, because of operating conditions, it would be in the interest of safety to do so.",
    "citation": "14 CFR 107.29(a)(2)",
    "free": false
  },
  {
    "id": "REG-025",
    "section": "regulations",
    "topic": "Civil twilight",
    "question": "Outside Alaska, civil twilight for part 107 purposes is:",
    "choices": [
      "The hour before sunrise and the hour after sunset",
      "The 30 minutes before official sunrise and the 30 minutes after official sunset",
      "The time between sunset and sunrise",
      "The 15 minutes after sunset only"
    ],
    "answerIndex": 1,
    "explanation": "Except for Alaska, civil twilight begins 30 minutes before official sunrise and ends at official sunrise, and begins at official sunset and ends 30 minutes after official sunset. In Alaska, civil twilight is as defined in the Air Almanac.",
    "citation": "14 CFR 107.29(c)",
    "free": false
  },
  {
    "id": "REG-026",
    "section": "regulations",
    "topic": "Civil twilight",
    "question": "A remote pilot wants to fly during evening civil twilight. What is required?",
    "choices": [
      "Lighted anti-collision lighting visible for at least 3 statute miles",
      "A night waiver from the FAA",
      "No special equipment, because civil twilight counts as daylight",
      "A visual observer with night vision goggles"
    ],
    "answerIndex": 0,
    "explanation": "No person may operate a small UAS during periods of civil twilight unless the aircraft has lighted anti-collision lighting visible for at least 3 statute miles with a flash rate sufficient to avoid a collision.",
    "citation": "14 CFR 107.29(b)",
    "free": false
  },
  {
    "id": "REG-027",
    "section": "regulations",
    "topic": "Visual line of sight",
    "question": "Visual line of sight must be maintained with vision that is:",
    "choices": [
      "Aided by binoculars if needed",
      "Aided by a first-person view camera",
      "Aided by a zoom lens",
      "Unaided by any device other than corrective lenses"
    ],
    "answerIndex": 3,
    "explanation": "The remote PIC, the visual observer (if used), and the person manipulating the controls must be able to see the unmanned aircraft throughout the entire flight with vision unaided by any device other than corrective lenses.",
    "citation": "14 CFR 107.31(a)",
    "free": false
  },
  {
    "id": "REG-028",
    "section": "regulations",
    "topic": "Visual line of sight",
    "question": "Which is NOT one of the purposes of maintaining visual line of sight listed in 107.31?",
    "choices": [
      "To know the unmanned aircraft's location",
      "To determine the aircraft's attitude, altitude, and direction of flight",
      "To record video of the flight path",
      "To observe the airspace for other air traffic or hazards"
    ],
    "answerIndex": 2,
    "explanation": "VLOS must allow the crew to know the aircraft's location; determine its attitude, altitude, and direction of flight; observe the airspace for other air traffic or hazards; and determine that the aircraft does not endanger the life or property of another.",
    "citation": "14 CFR 107.31(a)",
    "free": false
  },
  {
    "id": "REG-029",
    "section": "regulations",
    "topic": "Visual observer",
    "question": "If a visual observer is used, who must maintain effective communication with each other at all times?",
    "choices": [
      "Only the remote PIC and the visual observer",
      "The remote PIC, the person manipulating the flight controls, and the visual observer",
      "Only the visual observer and ATC",
      "Only the person manipulating the controls and ATC"
    ],
    "answerIndex": 1,
    "explanation": "When a visual observer is used, the remote PIC, the person manipulating the flight controls, and the visual observer must maintain effective communication with each other at all times.",
    "citation": "14 CFR 107.33(a)",
    "free": false
  },
  {
    "id": "REG-030",
    "section": "regulations",
    "topic": "Multiple aircraft",
    "question": "May one remote pilot act as remote PIC of two small unmanned aircraft at the same time?",
    "choices": [
      "No, unless operating under a waiver of 107.35",
      "Yes, if both stay below 400 feet",
      "Yes, if a visual observer watches one of them",
      "Yes, if both are under 0.55 lb"
    ],
    "answerIndex": 0,
    "explanation": "A person may not manipulate flight controls or act as remote PIC or visual observer in the operation of more than one unmanned aircraft at the same time. Section 107.35 is on the list of regulations subject to waiver.",
    "citation": "14 CFR 107.35; 14 CFR 107.205(e)",
    "free": false
  },
  {
    "id": "REG-031",
    "section": "regulations",
    "topic": "Hazardous material",
    "question": "May a small unmanned aircraft carry hazardous material under part 107?",
    "choices": [
      "Yes, if it weighs less than 5 pounds",
      "Yes, with a visual observer",
      "Yes, below 200 feet AGL",
      "No, a small unmanned aircraft may not carry hazardous material"
    ],
    "answerIndex": 3,
    "explanation": "A small unmanned aircraft may not carry hazardous material. For this section, hazardous material is defined in 49 CFR 171.8.",
    "citation": "14 CFR 107.36",
    "free": false
  },
  {
    "id": "REG-032",
    "section": "regulations",
    "topic": "Right of way",
    "question": "Which aircraft must yield the right of way?",
    "choices": [
      "Manned aircraft must yield to small unmanned aircraft below 400 feet",
      "The aircraft on the left yields",
      "The small unmanned aircraft must yield to all aircraft, airborne vehicles, and launch and reentry vehicles",
      "Whichever aircraft is lower yields"
    ],
    "answerIndex": 2,
    "explanation": "Each small unmanned aircraft must yield the right of way to all aircraft, airborne vehicles, and launch and reentry vehicles. Yielding means giving way and not passing over, under, or ahead of the other aircraft unless well clear.",
    "citation": "14 CFR 107.37(a)",
    "free": false
  },
  {
    "id": "REG-033",
    "section": "regulations",
    "topic": "Controlled airspace",
    "question": "Prior authorization from ATC is required to operate a small unmanned aircraft in:",
    "choices": [
      "Class G airspace only",
      "Class B, Class C, or Class D airspace, or within the lateral boundaries of the surface area of Class E airspace designated for an airport",
      "Any airspace above 200 feet AGL",
      "All airspace, including Class G"
    ],
    "answerIndex": 1,
    "explanation": "No person may operate a small unmanned aircraft in Class B, Class C, or Class D airspace or within the lateral boundaries of the surface area of Class E airspace designated for an airport unless that person has prior authorization from ATC.",
    "citation": "14 CFR 107.41",
    "free": true
  },
  {
    "id": "REG-034",
    "section": "regulations",
    "topic": "Airports",
    "question": "When operating near an airport without a control tower, the remote pilot must:",
    "choices": [
      "Not operate in a manner that interferes with operations and traffic patterns at the airport",
      "Get ATC authorization, because all airports have controlled airspace",
      "Stay at least 5 miles away",
      "Contact the airport manager by radio before every flight"
    ],
    "answerIndex": 0,
    "explanation": "No person may operate a small unmanned aircraft in a manner that interferes with operations and traffic patterns at any airport, heliport, or seaplane base. Many non-towered airports are in Class G airspace, where no ATC authorization is required, but the no-interference rule still applies.",
    "citation": "14 CFR 107.43",
    "free": false
  },
  {
    "id": "REG-035",
    "section": "regulations",
    "topic": "Prohibited or restricted areas",
    "question": "Operating a small unmanned aircraft in a restricted area requires:",
    "choices": [
      "No permission if below 400 feet",
      "Only a LAANC authorization",
      "Permission from the nearest airport manager",
      "Permission from the using or controlling agency, as appropriate"
    ],
    "answerIndex": 3,
    "explanation": "No person may operate a small unmanned aircraft in prohibited or restricted areas unless that person has permission from the using or controlling agency, as appropriate.",
    "citation": "14 CFR 107.45",
    "free": false
  },
  {
    "id": "REG-036",
    "section": "regulations",
    "topic": "Preflight",
    "question": "Which is NOT one of the items the remote PIC must assess about the operating environment before flight under 107.49?",
    "choices": [
      "Local weather conditions",
      "Local airspace and any flight restrictions",
      "The resale value of the aircraft",
      "The location of persons and property on the surface"
    ],
    "answerIndex": 2,
    "explanation": "The preflight assessment of the operating environment must include local weather conditions; local airspace and any flight restrictions; the location of persons and property on the surface; and other ground hazards.",
    "citation": "14 CFR 107.49(a)",
    "free": false
  },
  {
    "id": "REG-037",
    "section": "regulations",
    "topic": "Preflight",
    "question": "Before flight, the remote PIC must ensure that all persons directly participating in the operation are informed about:",
    "choices": [
      "Only the flight schedule",
      "Operating conditions, emergency procedures, contingency procedures, roles and responsibilities, and potential hazards",
      "Only the battery status",
      "The client's payment terms"
    ],
    "answerIndex": 1,
    "explanation": "Prior to flight, the remote PIC must ensure that all persons directly participating in the operation are informed about the operating conditions, emergency procedures, contingency procedures, roles and responsibilities, and potential hazards.",
    "citation": "14 CFR 107.49(b)",
    "free": false
  },
  {
    "id": "REG-038",
    "section": "regulations",
    "topic": "Operating limitations",
    "question": "What is the maximum groundspeed for a small unmanned aircraft under part 107?",
    "choices": [
      "87 knots (100 mph)",
      "100 knots (115 mph)",
      "60 knots (69 mph)",
      "45 knots (52 mph)"
    ],
    "answerIndex": 0,
    "explanation": "The groundspeed of the small unmanned aircraft may not exceed 87 knots (100 miles per hour).",
    "citation": "14 CFR 107.51(a)",
    "free": true
  },
  {
    "id": "REG-039",
    "section": "regulations",
    "topic": "Operating limitations",
    "question": "A small unmanned aircraft may fly higher than 400 feet AGL only if it:",
    "choices": [
      "Is flown in Class G airspace",
      "Has anti-collision lights",
      "Is flown by a part 61 pilot",
      "Is flown within a 400-foot radius of a structure and stays no higher than 400 feet above the structure's immediate uppermost limit"
    ],
    "answerIndex": 3,
    "explanation": "The aircraft cannot be higher than 400 feet AGL unless it is flown within a 400-foot radius of a structure and does not fly higher than 400 feet above the structure's immediate uppermost limit.",
    "citation": "14 CFR 107.51(b)",
    "free": false
  },
  {
    "id": "REG-040",
    "section": "regulations",
    "topic": "Operating limitations",
    "question": "A remote pilot inspects a tower whose top is 300 feet AGL. Staying within 400 feet of the tower, what is the highest altitude allowed?",
    "choices": [
      "400 feet AGL",
      "300 feet AGL",
      "700 feet AGL",
      "800 feet AGL"
    ],
    "answerIndex": 2,
    "explanation": "Within a 400-foot radius of a structure, the aircraft may fly up to 400 feet above the structure's immediate uppermost limit. The top is 300 feet AGL, so the maximum is 300 + 400 = 700 feet AGL.",
    "citation": "14 CFR 107.51(b)",
    "free": false
  },
  {
    "id": "REG-041",
    "section": "regulations",
    "topic": "Operating limitations",
    "question": "What is the minimum flight visibility, observed from the control station, for small UAS operations?",
    "choices": [
      "1 statute mile",
      "3 statute miles",
      "5 statute miles",
      "2 nautical miles"
    ],
    "answerIndex": 1,
    "explanation": "The minimum flight visibility, as observed from the location of the control station, must be no less than 3 statute miles.",
    "citation": "14 CFR 107.51(c)",
    "free": false
  },
  {
    "id": "REG-042",
    "section": "regulations",
    "topic": "Operating limitations",
    "question": "What is the minimum distance a small unmanned aircraft must remain from clouds?",
    "choices": [
      "500 feet below and 2,000 feet horizontally",
      "1,000 feet below and 1 statute mile horizontally",
      "500 feet above and 2,000 feet horizontally",
      "1,000 feet below and 2,000 feet horizontally"
    ],
    "answerIndex": 0,
    "explanation": "The minimum distance of the small unmanned aircraft from clouds must be no less than 500 feet below the cloud and 2,000 feet horizontally from the cloud.",
    "citation": "14 CFR 107.51(d)",
    "free": false
  },
  {
    "id": "REG-043",
    "section": "regulations",
    "topic": "Transponder and ADS-B",
    "question": "Unless otherwise authorized by the Administrator, a small UAS operated under part 107:",
    "choices": [
      "Must operate with a transponder on in Class B airspace",
      "Must transmit ADS-B Out at all times",
      "Must use ADS-B Out to meet Remote ID",
      "May not operate with a transponder on, or with ADS-B Out in transmit mode"
    ],
    "answerIndex": 3,
    "explanation": "Unless otherwise authorized, no person may operate a small UAS under part 107 with a transponder on or with ADS-B Out equipment in transmit mode. ADS-B Out also cannot be used to comply with Remote ID.",
    "citation": "14 CFR 107.52; 14 CFR 107.53; 14 CFR 89.125",
    "free": false
  },
  {
    "id": "REG-044",
    "section": "regulations",
    "topic": "Eligibility",
    "question": "What is the minimum age to be eligible for a remote pilot certificate with a small UAS rating?",
    "choices": [
      "14 years",
      "18 years",
      "16 years",
      "17 years"
    ],
    "answerIndex": 2,
    "explanation": "To be eligible for a remote pilot certificate, a person must be at least 16 years of age. The FAA testing matrix lists a minimum age of 14 to take the UAG knowledge test, but the certificate itself requires age 16.",
    "citation": "14 CFR 107.61(a); FAA Airman Knowledge Testing Matrix",
    "free": false
  },
  {
    "id": "REG-045",
    "section": "regulations",
    "topic": "Eligibility",
    "question": "Besides age, which requirement applies to remote pilot certificate applicants?",
    "choices": [
      "Holding a driver's license",
      "Being able to read, speak, write, and understand the English language",
      "Passing a flight skills test",
      "Holding a medical certificate"
    ],
    "answerIndex": 1,
    "explanation": "An applicant must be able to read, speak, write, and understand English. If unable to meet one of these requirements for medical reasons, the FAA may place operating limitations on the certificate. No medical certificate or flight test is required.",
    "citation": "14 CFR 107.61(b)",
    "free": false
  },
  {
    "id": "REG-046",
    "section": "regulations",
    "topic": "Temporary certificate",
    "question": "A temporary remote pilot certificate is issued for up to:",
    "choices": [
      "120 calendar days",
      "60 days",
      "30 days",
      "1 year"
    ],
    "answerIndex": 0,
    "explanation": "A temporary remote pilot certificate with a small UAS rating is issued for up to 120 calendar days, at which time a permanent certificate will be issued to a person the Administrator finds qualified.",
    "citation": "14 CFR 107.64(a)",
    "free": false
  },
  {
    "id": "REG-047",
    "section": "regulations",
    "topic": "Retesting",
    "question": "An applicant who fails the UAG knowledge test may reapply for the test:",
    "choices": [
      "After 30 days",
      "The next day",
      "After receiving an instructor endorsement",
      "After 14 calendar days"
    ],
    "answerIndex": 3,
    "explanation": "An applicant who fails a knowledge test may not reapply for the test for 14 calendar days after failing. No instructor endorsement is required to retest for the UAG test.",
    "citation": "14 CFR 107.71; FAA Airman Knowledge Testing Matrix",
    "free": false
  },
  {
    "id": "REG-048",
    "section": "regulations",
    "topic": "Change of address",
    "question": "After changing permanent mailing address, a remote pilot may not exercise certificate privileges after how many days unless the FAA has been notified?",
    "choices": [
      "10 days",
      "60 days",
      "30 days",
      "90 days"
    ],
    "answerIndex": 2,
    "explanation": "The holder of a remote pilot certificate who changes permanent mailing address may not, after 30 days from that date, exercise the privileges of the certificate unless the holder has notified the FAA of the change.",
    "citation": "14 CFR 107.77(c)",
    "free": false
  },
  {
    "id": "REG-049",
    "section": "regulations",
    "topic": "Waivers",
    "question": "Which regulation is NOT listed as subject to waiver under 107.205?",
    "choices": [
      "107.31, visual line of sight",
      "107.36, carriage of hazardous material",
      "107.51, operating limitations",
      "107.35, operation of multiple small unmanned aircraft"
    ],
    "answerIndex": 1,
    "explanation": "The waivable regulations are 107.25, 107.29(a)(2) and (b), 107.31, 107.33, 107.35, 107.37(a), 107.39, 107.41, 107.51, and 107.145. The hazardous material prohibition in 107.36 is not on the list.",
    "citation": "14 CFR 107.205",
    "free": false
  },
  {
    "id": "REG-050",
    "section": "regulations",
    "topic": "Waivers",
    "question": "A certificate of waiver may allow deviation from the visual line of sight rule, except that no such waiver will be issued to allow:",
    "choices": [
      "The carriage of property of another by aircraft for compensation or hire",
      "Flights in Class G airspace",
      "Flights below 100 feet",
      "Flights by part 61 pilots"
    ],
    "answerIndex": 0,
    "explanation": "Section 107.31 may be waived, but no waiver of that provision will be issued to allow the carriage of property of another by aircraft for compensation or hire. The same limit applies to waivers of 107.25.",
    "citation": "14 CFR 107.205(c)",
    "free": false
  },
  {
    "id": "REG-051",
    "section": "regulations",
    "topic": "Knowledge test",
    "question": "How many questions are on the Unmanned Aircraft General - Small (UAG) knowledge test, and what score is needed to pass?",
    "choices": [
      "60 questions, 80 percent",
      "50 questions, 70 percent",
      "100 questions, 75 percent",
      "60 questions, 70 percent"
    ],
    "answerIndex": 3,
    "explanation": "The FAA Airman Knowledge Testing Matrix lists the UAG test as 60 questions with 2.0 hours allotted and a passing score of 70.",
    "citation": "FAA Airman Knowledge Testing Matrix (revised 9/25/26)",
    "free": false
  },
  {
    "id": "REG-052",
    "section": "regulations",
    "topic": "Knowledge test",
    "question": "How much time is allotted for the UAG knowledge test?",
    "choices": [
      "1.5 hours",
      "2.5 hours",
      "2.0 hours",
      "3.0 hours"
    ],
    "answerIndex": 2,
    "explanation": "The FAA Airman Knowledge Testing Matrix allots 2.0 hours for the UAG test.",
    "citation": "FAA Airman Knowledge Testing Matrix (revised 9/25/26)",
    "free": false
  },
  {
    "id": "OOP-001",
    "section": "overpeople",
    "topic": "Operation over human beings",
    "question": "Under 107.39, a small unmanned aircraft may fly over a human being who is not directly participating in the operation if that person is:",
    "choices": [
      "Wearing a hard hat",
      "Located under a covered structure or inside a stationary vehicle that can provide reasonable protection from a falling small unmanned aircraft",
      "Standing still",
      "More than 50 feet from the pilot"
    ],
    "answerIndex": 1,
    "explanation": "Operation over a human being is allowed if the person is directly participating in the operation, is located under a covered structure or inside a stationary vehicle that can provide reasonable protection from a falling small unmanned aircraft, or the operation meets at least one of the subpart D categories.",
    "citation": "14 CFR 107.39",
    "free": true
  },
  {
    "id": "OOP-002",
    "section": "overpeople",
    "topic": "Category 1",
    "question": "What is the maximum weight of a small unmanned aircraft used in Category 1 operations over people?",
    "choices": [
      "0.55 pounds or less on takeoff and throughout the operation, including everything on board or attached",
      "0.55 pounds empty weight",
      "1 pound",
      "4.4 pounds"
    ],
    "answerIndex": 0,
    "explanation": "For Category 1, the aircraft must weigh 0.55 pounds or less on takeoff and throughout the duration of each operation, including everything on board or otherwise attached to the aircraft.",
    "citation": "14 CFR 107.110(a)(1)",
    "free": true
  },
  {
    "id": "OOP-003",
    "section": "overpeople",
    "topic": "Category 1",
    "question": "Besides the weight limit, a Category 1 aircraft must not contain:",
    "choices": [
      "A camera",
      "A GPS receiver",
      "Any plastic parts",
      "Any exposed rotating parts that would lacerate human skin upon impact with a human being"
    ],
    "answerIndex": 3,
    "explanation": "A Category 1 aircraft must not contain any exposed rotating parts that would lacerate human skin upon impact with a human being. The same exposed-rotating-parts limit applies to Categories 2 and 3.",
    "citation": "14 CFR 107.110(a)(2)",
    "free": false
  },
  {
    "id": "OOP-004",
    "section": "overpeople",
    "topic": "Category 2",
    "question": "To be eligible for Category 2, a small unmanned aircraft must not cause injury equivalent to or greater than that caused by a transfer of:",
    "choices": [
      "25 foot-pounds of kinetic energy upon impact from a rigid object",
      "5 foot-pounds of kinetic energy",
      "11 foot-pounds of kinetic energy upon impact from a rigid object",
      "50 foot-pounds of kinetic energy"
    ],
    "answerIndex": 2,
    "explanation": "A Category 2 aircraft must be designed, produced, or modified so that it will not cause injury equivalent to or greater than the severity of injury caused by a transfer of 11 foot-pounds of kinetic energy upon impact from a rigid object. Category 3 uses 25 foot-pounds.",
    "citation": "14 CFR 107.120(a)(1)",
    "free": false
  },
  {
    "id": "OOP-005",
    "section": "overpeople",
    "topic": "Category 3",
    "question": "The injury threshold for Category 3 eligibility is based on a transfer of:",
    "choices": [
      "11 foot-pounds of kinetic energy upon impact from a rigid object",
      "25 foot-pounds of kinetic energy upon impact from a rigid object",
      "75 foot-pounds of kinetic energy",
      "100 foot-pounds of kinetic energy"
    ],
    "answerIndex": 1,
    "explanation": "A Category 3 aircraft must not cause injury equivalent to or greater than the severity of injury caused by a transfer of 25 foot-pounds of kinetic energy upon impact from a rigid object.",
    "citation": "14 CFR 107.130(a)(1)",
    "free": false
  },
  {
    "id": "OOP-006",
    "section": "overpeople",
    "topic": "Category 2 and 3",
    "question": "Categories 2 and 3 aircraft must be listed on:",
    "choices": [
      "An FAA-accepted declaration of compliance",
      "A part 21 airworthiness certificate",
      "A manufacturer's warranty",
      "An FCC equipment authorization"
    ],
    "answerIndex": 0,
    "explanation": "To conduct Category 2 or Category 3 operations, the remote PIC must use an aircraft that is listed on an FAA-accepted declaration of compliance as eligible for that category and is labeled as eligible for that category.",
    "citation": "14 CFR 107.115(a); 14 CFR 107.125(a)",
    "free": false
  },
  {
    "id": "OOP-007",
    "section": "overpeople",
    "topic": "Category 3",
    "question": "Which category of operation over people may NOT be conducted over open-air assemblies of human beings?",
    "choices": [
      "Category 1",
      "Category 2",
      "Category 4",
      "Category 3"
    ],
    "answerIndex": 3,
    "explanation": "A remote PIC conducting Category 3 operations must not operate the small unmanned aircraft over open-air assemblies of human beings. Categories 1, 2, and 4 may operate in sustained flight over open-air assemblies only if the operation meets Remote ID requirements of 89.110 or 89.115(a).",
    "citation": "14 CFR 107.125(b)",
    "free": true
  },
  {
    "id": "OOP-008",
    "section": "overpeople",
    "topic": "Category 3",
    "question": "Category 3 operations above human beings are allowed if the operation is:",
    "choices": [
      "Over any public park",
      "Over an open-air concert",
      "Within or over a closed- or restricted-access site where all human beings are on notice that a small unmanned aircraft may fly over them",
      "Over a public road with moving traffic, with sustained flight"
    ],
    "answerIndex": 2,
    "explanation": "Category 3 may operate above human beings only within or over a closed- or restricted-access site where all human beings are on notice that a small unmanned aircraft may fly over them, or when the aircraft does not maintain sustained flight over any human being unless that person is directly participating or protected under a covered structure or inside a stationary vehicle.",
    "citation": "14 CFR 107.125(c)",
    "free": false
  },
  {
    "id": "OOP-009",
    "section": "overpeople",
    "topic": "Open-air assemblies",
    "question": "Sustained flight over open-air assemblies under Category 1, 2, or 4 requires the operation to meet the requirements of:",
    "choices": [
      "A flight over an FAA-recognized identification area only",
      "Standard Remote ID (89.110) or a Remote ID broadcast module (89.115(a))",
      "A part 61 pilot certificate",
      "An ADS-B Out transmitter"
    ],
    "answerIndex": 1,
    "explanation": "No remote PIC may operate in sustained flight over open-air assemblies of human beings under Category 1, 2, or 4 unless the operation meets the requirements of either 89.110 or 89.115(a). Flying without Remote ID equipment inside a FRIA does not meet this condition.",
    "citation": "14 CFR 107.110(b); 14 CFR 107.115(b); 14 CFR 107.140(a)(2)",
    "free": false
  },
  {
    "id": "OOP-010",
    "section": "overpeople",
    "topic": "Category 4",
    "question": "Category 4 operations over people require the small unmanned aircraft to have:",
    "choices": [
      "An airworthiness certificate issued under part 21",
      "A declaration of compliance only",
      "A weight of 0.55 lb or less",
      "A Remote ID broadcast module only"
    ],
    "answerIndex": 0,
    "explanation": "To be eligible for Category 4, the aircraft must have an airworthiness certificate issued under part 21 and be operated in accordance with the operating limitations in the approved Flight Manual or as otherwise specified by the Administrator, which must not prohibit operations over human beings.",
    "citation": "14 CFR 107.140(b)",
    "free": false
  },
  {
    "id": "OOP-011",
    "section": "overpeople",
    "topic": "Category 4 records",
    "question": "For Category 4, records documenting maintenance, preventive maintenance, or alterations must be retained for:",
    "choices": [
      "30 days",
      "5 years",
      "The life of the aircraft",
      "1 year from when the work is completed, or until the maintenance is repeated or superseded"
    ],
    "answerIndex": 3,
    "explanation": "Records documenting maintenance, preventive maintenance, or alterations must be retained for 1 year from when the work is completed or until the maintenance is repeated or superseded by other work. Records of life-limited parts, airworthiness directive compliance, and inspection status must be retained and transferred with the aircraft upon change in ownership.",
    "citation": "14 CFR 107.140(c)(4)",
    "free": false
  },
  {
    "id": "OOP-012",
    "section": "overpeople",
    "topic": "Labels",
    "question": "If a Category 2 or 3 label on the aircraft is missing, the remote PIC must:",
    "choices": [
      "Fly only below 50 feet",
      "Apply for a new declaration of compliance before any flight",
      "Label the aircraft in English so the label is legible, prominent, and remains on the aircraft for the duration of the operation, before flying over people",
      "Do nothing if the aircraft is registered"
    ],
    "answerIndex": 2,
    "explanation": "If a Category 2 or 3 label is damaged, destroyed, or missing, the remote PIC must label the aircraft in English so that the label is legible, prominent, and will remain on the aircraft for the duration of the operation before conducting operations over human beings. The label must correctly identify the category or categories.",
    "citation": "14 CFR 107.135",
    "free": false
  },
  {
    "id": "OOP-013",
    "section": "overpeople",
    "topic": "Moving vehicles",
    "question": "For Category 1, 2, or 3 operations over people inside a moving vehicle, the aircraft must, throughout the operation:",
    "choices": [
      "Fly only at night",
      "Remain within or over a closed- or restricted-access site where people in moving vehicles are on notice, or not maintain sustained flight over moving vehicles",
      "Stay above 400 feet",
      "Broadcast ADS-B Out"
    ],
    "answerIndex": 1,
    "explanation": "For Category 1, 2, or 3 operations over a human being inside a moving vehicle, the aircraft must remain within or over a closed- or restricted-access site where all human beings inside moving vehicles are on notice, or must not maintain sustained flight over moving vehicles.",
    "citation": "14 CFR 107.145(b)",
    "free": false
  },
  {
    "id": "OOP-014",
    "section": "overpeople",
    "topic": "Variable modes",
    "question": "An aircraft eligible for more than one category of operation over people must be designed so that:",
    "choices": [
      "A remote PIC cannot inadvertently switch between modes or configurations",
      "The modes switch automatically with altitude",
      "Only the manufacturer can change modes",
      "The category is chosen by ATC"
    ],
    "answerIndex": 0,
    "explanation": "A small UAS may be eligible for one or more categories of operation over human beings, as long as a remote PIC cannot inadvertently switch between modes or configurations.",
    "citation": "14 CFR 107.150",
    "free": false
  },
  {
    "id": "REC-001",
    "section": "recurrent",
    "topic": "Recency",
    "question": "To exercise the privileges of a remote PIC, a person must have met the aeronautical knowledge recency requirement within the previous:",
    "choices": [
      "12 calendar months",
      "36 calendar months",
      "6 calendar months",
      "24 calendar months"
    ],
    "answerIndex": 3,
    "explanation": "A person may not exercise the privileges of a remote PIC unless, within the previous 24 calendar months, that person has passed an initial knowledge test, completed recurrent training, or, if a current part 61 pilot, completed the applicable training.",
    "citation": "14 CFR 107.65",
    "free": true
  },
  {
    "id": "REC-002",
    "section": "recurrent",
    "topic": "Recurrent training",
    "question": "How do remote pilots currently maintain aeronautical knowledge recency?",
    "choices": [
      "By taking the UAG knowledge test again at a testing center every 24 months",
      "By logging 10 flight hours",
      "By completing free online recurrent training from the FAA",
      "By renewing the certificate with a fee"
    ],
    "answerIndex": 2,
    "explanation": "Since April 6, 2021, recency is maintained by completing recurrent training. The FAA offers the Part 107 Small UAS Recurrent online training courses (ALC-677, or ALC-515 for part 61 pilots with a current flight review) at no cost.",
    "citation": "14 CFR 107.65(b); FAA, Become a Certificated Remote Pilot",
    "free": true
  },
  {
    "id": "REC-003",
    "section": "recurrent",
    "topic": "Recency",
    "question": "Which of the following satisfies 107.65 recency for any remote pilot?",
    "choices": [
      "Passing a flight review with a drone instructor",
      "Completing recurrent training covering the areas of knowledge in 107.73",
      "Registering the aircraft again",
      "Logging 3 takeoffs and landings"
    ],
    "answerIndex": 1,
    "explanation": "Recency can be met by passing an initial aeronautical knowledge test covering 107.73 areas, or by completing recurrent training covering those areas. Part 61 pilots with a current flight review may instead complete training covering 107.74 areas.",
    "citation": "14 CFR 107.65",
    "free": false
  },
  {
    "id": "REC-004",
    "section": "recurrent",
    "topic": "Part 61 pilots",
    "question": "A part 61 pilot (other than a student pilot) who meets the flight review requirements of 61.56 may obtain a remote pilot certificate by:",
    "choices": [
      "Completing an initial training course covering the areas of knowledge in 107.74, instead of taking the knowledge test",
      "Skipping all training and testing",
      "Taking only the TRUST test",
      "Submitting a logbook with 50 hours"
    ],
    "answerIndex": 0,
    "explanation": "A person who holds a part 61 pilot certificate other than a student pilot certificate and meets the flight review requirements of 61.56 may demonstrate aeronautical knowledge by completing training covering the areas in 107.74, instead of passing the initial knowledge test.",
    "citation": "14 CFR 107.61(d)(2)",
    "free": false
  },
  {
    "id": "REC-005",
    "section": "recurrent",
    "topic": "Recurrent content",
    "question": "Recurrent training covers the areas of knowledge specified in:",
    "choices": [
      "14 CFR 107.51",
      "14 CFR 91.155",
      "14 CFR 48.15",
      "14 CFR 107.73"
    ],
    "answerIndex": 3,
    "explanation": "An initial aeronautical knowledge test and recurrent training cover the areas of knowledge listed in 107.73, which include regulations, airspace, weather, loading, emergency procedures, CRM, radio communications, performance, physiology, ADM, airport operations, maintenance, and night operations.",
    "citation": "14 CFR 107.65(b); 14 CFR 107.73",
    "free": false
  },
  {
    "id": "REC-006",
    "section": "recurrent",
    "topic": "Lapsed recency",
    "question": "A remote pilot's last recurrent training was 26 calendar months ago. The pilot:",
    "choices": [
      "May fly recreationally under part 107",
      "May fly if below 200 feet",
      "May not exercise the privileges of a remote PIC until recency is re-established",
      "May fly for 30 more days"
    ],
    "answerIndex": 2,
    "explanation": "A person may not exercise the privileges of a remote PIC unless the recency requirement has been met within the previous 24 calendar months. After 26 months, the pilot must complete recurrent training (or otherwise meet 107.65) before operating as remote PIC under part 107.",
    "citation": "14 CFR 107.65",
    "free": false
  },
  {
    "id": "RID-001",
    "section": "remoteid",
    "topic": "Remote ID requirement",
    "question": "Since September 16, 2023, an unmanned aircraft that is registered or required to be registered may be operated in U.S. airspace only if the operation:",
    "choices": [
      "Uses ADS-B Out",
      "Meets the requirements for standard Remote ID, a Remote ID broadcast module, or an FAA-recognized identification area",
      "Is below 200 feet AGL",
      "Is conducted only in daylight"
    ],
    "answerIndex": 1,
    "explanation": "After September 16, 2023, no person may operate an unmanned aircraft within U.S. airspace unless the operation meets 89.110 (standard Remote ID) or 89.115 (broadcast module or FAA-recognized identification area), except as otherwise authorized or provided in 89.120.",
    "citation": "14 CFR 89.105",
    "free": true
  },
  {
    "id": "RID-002",
    "section": "remoteid",
    "topic": "Standard Remote ID",
    "question": "A standard Remote ID unmanned aircraft must broadcast the required message elements:",
    "choices": [
      "From takeoff to shutdown",
      "Only while airborne above 100 feet",
      "Only when requested by the FAA",
      "Only during commercial flights"
    ],
    "answerIndex": 0,
    "explanation": "From takeoff to shutdown, the standard Remote ID unmanned aircraft must broadcast the message elements of 89.305.",
    "citation": "14 CFR 89.110(a)(1)",
    "free": false
  },
  {
    "id": "RID-003",
    "section": "remoteid",
    "topic": "Standard Remote ID",
    "question": "If a standard Remote ID aircraft is no longer broadcasting the required message elements in flight, the person manipulating the controls must:",
    "choices": [
      "Continue the flight if within visual line of sight",
      "Switch to ADS-B Out",
      "Land only after finishing the mission",
      "Land the unmanned aircraft as soon as practicable"
    ],
    "answerIndex": 3,
    "explanation": "The person manipulating the flight controls must land the unmanned aircraft as soon as practicable if the standard Remote ID aircraft is no longer broadcasting the message elements of 89.305.",
    "citation": "14 CFR 89.110(a)(2)",
    "free": false
  },
  {
    "id": "RID-004",
    "section": "remoteid",
    "topic": "Broadcast module",
    "question": "When operating with a Remote ID broadcast module, the person manipulating the flight controls must:",
    "choices": [
      "File a flight plan",
      "Stay within an FAA-recognized identification area",
      "Be able to see the unmanned aircraft at all times throughout the operation",
      "Keep the aircraft below 100 feet"
    ],
    "answerIndex": 2,
    "explanation": "When operating under 89.115(a), the person manipulating the flight controls must be able to see the unmanned aircraft at all times throughout the operation, and must ensure before takeoff that the module is functioning.",
    "citation": "14 CFR 89.115(a)(2)(ii)",
    "free": true
  },
  {
    "id": "RID-005",
    "section": "remoteid",
    "topic": "Broadcast module",
    "question": "Before takeoff with a Remote ID broadcast module, the person manipulating the controls must:",
    "choices": [
      "Call the nearest control tower",
      "Ensure the Remote ID broadcast module is functioning in accordance with part 89",
      "Register the module with the local police",
      "Disable the module to save battery"
    ],
    "answerIndex": 1,
    "explanation": "Prior to takeoff, the person manipulating the flight controls must ensure the Remote ID broadcast module is functioning in accordance with subpart B of part 89.",
    "citation": "14 CFR 89.115(a)(3)",
    "free": false
  },
  {
    "id": "RID-006",
    "section": "remoteid",
    "topic": "FAA-recognized identification areas",
    "question": "Who may apply to establish an FAA-recognized identification area (FRIA)?",
    "choices": [
      "A community-based organization recognized by the Administrator, or an educational institution",
      "Any individual remote pilot",
      "Any commercial drone business",
      "Any airport operator"
    ],
    "answerIndex": 0,
    "explanation": "Only a community-based organization recognized by the Administrator and educational institutions, including primary and secondary schools, trade schools, colleges, and universities, are eligible to apply for a FRIA.",
    "citation": "14 CFR 89.205",
    "free": false
  },
  {
    "id": "RID-007",
    "section": "remoteid",
    "topic": "FAA-recognized identification areas",
    "question": "An aircraft without Remote ID equipment may fly in a FRIA only if:",
    "choices": [
      "The aircraft stays below 400 feet anywhere in the county",
      "The pilot holds a waiver",
      "The flight is at night",
      "The aircraft and the person manipulating the controls remain within the FRIA boundaries, and that person can see the aircraft at all times"
    ],
    "answerIndex": 3,
    "explanation": "Operations without Remote ID equipment in a FRIA require that the unmanned aircraft and the person manipulating the flight controls remain within the boundaries of the FRIA throughout the operation, and that the person manipulating the controls can see the aircraft at all times.",
    "citation": "14 CFR 89.115(b)",
    "free": false
  },
  {
    "id": "RID-008",
    "section": "remoteid",
    "topic": "ADS-B and Remote ID",
    "question": "Can ADS-B Out equipment be used to comply with Remote ID requirements?",
    "choices": [
      "Yes, if it transmits on 1090 MHz",
      "Yes, for aircraft over 0.55 lb",
      "No, ADS-B Out cannot be used to comply with Remote ID",
      "Yes, in controlled airspace"
    ],
    "answerIndex": 2,
    "explanation": "Automatic Dependent Surveillance-Broadcast (ADS-B) Out equipment cannot be used to comply with the remote identification requirements of part 89.",
    "citation": "14 CFR 89.125",
    "free": false
  },
  {
    "id": "RID-009",
    "section": "remoteid",
    "topic": "Registration serial number",
    "question": "For a standard Remote ID aircraft, the Certificate of Aircraft Registration must include:",
    "choices": [
      "The pilot's certificate number",
      "The serial number of the unmanned aircraft",
      "The Remote ID broadcast frequency",
      "The aircraft's purchase price"
    ],
    "answerIndex": 1,
    "explanation": "The Certificate of Aircraft Registration must include the serial number of the unmanned aircraft, or the serial number must be provided to the FAA in a notice of identification before the operation. For broadcast modules, the registration must include the module's serial number.",
    "citation": "14 CFR 89.110(b)(4); 14 CFR 89.115(a)(1)(ii)",
    "free": false
  },
  {
    "id": "RID-010",
    "section": "remoteid",
    "topic": "Disabled equipment",
    "question": "May a remote pilot disable Remote ID equipment on a standard Remote ID aircraft before a flight?",
    "choices": [
      "No, the aircraft may be operated only if its Remote ID equipment and functionality have not been disabled",
      "Yes, for flights under 100 feet",
      "Yes, in Class G airspace",
      "Yes, if the pilot notifies the FAA afterward"
    ],
    "answerIndex": 0,
    "explanation": "A person may operate a standard Remote ID unmanned aircraft only if its Remote ID equipment is functional and complies with part 89 from takeoff to shutdown, and its Remote ID equipment and functionality have not been disabled.",
    "citation": "14 CFR 89.110(b)(2)-(3)",
    "free": false
  },
  {
    "id": "AIR-001",
    "section": "airspace",
    "topic": "Controlled airspace",
    "question": "Controlled airspace is a generic term that covers:",
    "choices": [
      "Class G airspace only",
      "Special use airspace only",
      "Class B and C airspace only",
      "Class A, B, C, D, and E airspace"
    ],
    "answerIndex": 3,
    "explanation": "Controlled airspace is airspace of defined dimensions within which ATC service is provided to IFR flights and to VFR flights in accordance with the airspace classification. It covers Class A, B, C, D, and E airspace.",
    "citation": "14 CFR 1.1; Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": true
  },
  {
    "id": "AIR-002",
    "section": "airspace",
    "topic": "Class B",
    "question": "Class B airspace generally extends from the surface to:",
    "choices": [
      "4,000 feet AGL around towered airports",
      "2,500 feet AGL",
      "10,000 feet MSL around the nation's busiest airports",
      "18,000 feet MSL"
    ],
    "answerIndex": 2,
    "explanation": "Class B airspace is generally airspace from the surface to 10,000 feet MSL surrounding the nation's busiest airports. It is individually tailored and often described as an upside-down wedding cake.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": true
  },
  {
    "id": "AIR-003",
    "section": "airspace",
    "topic": "Class B charting",
    "question": "On a sectional chart, Class B airspace is depicted with:",
    "choices": [
      "Solid magenta lines",
      "Solid blue lines",
      "Dashed blue lines",
      "Dashed magenta lines"
    ],
    "answerIndex": 1,
    "explanation": "Class B airspace is shown on sectional charts with solid blue lines. Class C is shown with solid magenta lines, Class D with dashed blue lines, and the surface area of Class E designated for an airport with dashed magenta lines.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2; FAA-CT-8080-2H",
    "free": false
  },
  {
    "id": "AIR-004",
    "section": "airspace",
    "topic": "Class C",
    "question": "Class C airspace generally surrounds airports that have:",
    "choices": [
      "An operational control tower, radar approach control, and a certain number of IFR operations or passenger enplanements",
      "No control tower",
      "Only military operations",
      "Only seaplane operations"
    ],
    "answerIndex": 0,
    "explanation": "Class C airspace surrounds airports with an operational control tower, that are serviced by a radar approach control, and that have a certain number of IFR operations or passenger enplanements. It usually consists of a 5 NM radius surface area and a 10 NM radius shelf.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-005",
    "section": "airspace",
    "topic": "Class C charting",
    "question": "Class C airspace is depicted on sectional charts by:",
    "choices": [
      "Solid blue lines",
      "Dashed blue lines",
      "Blue hatched lines",
      "Solid magenta lines"
    ],
    "answerIndex": 3,
    "explanation": "Class C airspace is depicted with solid magenta lines on sectional charts.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-006",
    "section": "airspace",
    "topic": "Class D",
    "question": "Class D airspace normally extends from the surface to:",
    "choices": [
      "4,000 feet AGL",
      "10,000 feet MSL",
      "2,500 feet above the airport elevation, charted in hundreds of feet MSL",
      "1,200 feet AGL"
    ],
    "answerIndex": 2,
    "explanation": "Class D airspace normally extends from the surface up to 2,500 feet above the airport elevation. The ceiling is charted in hundreds of feet MSL, shown as a number inside a dashed blue box.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-007",
    "section": "airspace",
    "topic": "Class D charting",
    "question": "A dashed blue line around an airport on a sectional chart indicates:",
    "choices": [
      "Class C airspace",
      "Class D airspace",
      "Class B airspace",
      "A prohibited area"
    ],
    "answerIndex": 1,
    "explanation": "Class D airspace is depicted with dashed blue lines. A dashed magenta line indicates the surface area of Class E airspace designated for an airport.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-008",
    "section": "airspace",
    "topic": "Class E surface area",
    "question": "A dashed magenta line surrounding an airport indicates:",
    "choices": [
      "Class E airspace that starts at the surface and is designated for an airport",
      "Class D airspace",
      "Class G airspace",
      "A military operations area"
    ],
    "answerIndex": 0,
    "explanation": "Dashed magenta lines depict Class E airspace that begins at the surface and is designated for an airport. Part 107 operations within the lateral boundaries of such a surface area require prior ATC authorization.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2; 14 CFR 107.41",
    "free": true
  },
  {
    "id": "AIR-009",
    "section": "airspace",
    "topic": "Class E",
    "question": "Class E airspace is:",
    "choices": [
      "Uncontrolled airspace",
      "Special use airspace",
      "Airspace above 18,000 feet only",
      "Controlled airspace that is not Class A, B, C, or D"
    ],
    "answerIndex": 3,
    "explanation": "Class E airspace is controlled airspace that is not designated as Class A, B, C, or D. Much Class E airspace begins at 700 or 1,200 feet AGL.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-010",
    "section": "airspace",
    "topic": "Class E floor",
    "question": "A magenta shaded (vignette) band on a sectional chart shows Class E airspace beginning at:",
    "choices": [
      "1,200 feet AGL",
      "The surface",
      "700 feet AGL",
      "14,500 feet MSL"
    ],
    "answerIndex": 2,
    "explanation": "A magenta vignette indicates Class E airspace beginning at 700 feet AGL. A blue vignette indicates Class E airspace beginning at 1,200 feet AGL.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-011",
    "section": "airspace",
    "topic": "Class E floor",
    "question": "A blue shaded (vignette) band on a sectional chart shows Class E airspace beginning at:",
    "choices": [
      "700 feet AGL",
      "1,200 feet AGL",
      "The surface",
      "10,000 feet MSL"
    ],
    "answerIndex": 1,
    "explanation": "A blue vignette indicates that Class E airspace begins at 1,200 feet AGL.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-012",
    "section": "airspace",
    "topic": "Class G",
    "question": "Class G airspace is:",
    "choices": [
      "Uncontrolled airspace that has not been designated as Class A, B, C, D, or E",
      "Controlled airspace around busy airports",
      "Airspace reserved for military use",
      "Airspace above FL 600"
    ],
    "answerIndex": 0,
    "explanation": "Class G airspace is uncontrolled airspace, meaning the portion of the airspace that has not been designated as Class A, B, C, D, or E. Part 107 operations in Class G do not require ATC authorization.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": true
  },
  {
    "id": "AIR-013",
    "section": "airspace",
    "topic": "Class G operations",
    "question": "A remote pilot plans to fly at 300 feet AGL in Class G airspace, away from any airport. ATC authorization is:",
    "choices": [
      "Required through LAANC",
      "Required from the nearest tower",
      "Required only at night",
      "Not required"
    ],
    "answerIndex": 3,
    "explanation": "ATC authorization under 107.41 is required only in Class B, C, or D airspace or within the lateral boundaries of the surface area of Class E airspace designated for an airport. Class G airspace does not require ATC authorization.",
    "citation": "14 CFR 107.41",
    "free": false
  },
  {
    "id": "AIR-014",
    "section": "airspace",
    "topic": "Class E transition area",
    "question": "A remote pilot flies at 350 feet AGL under a magenta vignette, where Class E begins at 700 feet AGL, outside any surface area. The airspace at 350 feet AGL is:",
    "choices": [
      "Class E, so ATC authorization is required",
      "Class D, so ATC authorization is required",
      "Class G, so no ATC authorization is required",
      "A restricted area"
    ],
    "answerIndex": 2,
    "explanation": "Under the magenta vignette, Class E begins at 700 feet AGL, so the airspace below 700 feet AGL is Class G. A flight at 350 feet AGL there is in Class G and does not need ATC authorization, unless it is within the lateral boundaries of a surface area of Class E designated for an airport.",
    "citation": "14 CFR 107.41; Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-015",
    "section": "airspace",
    "topic": "Prohibited areas",
    "question": "Prohibited areas are depicted on charts with:",
    "choices": [
      "An 'R' followed by a number",
      "A 'P' followed by a number, such as P-40",
      "A 'W' followed by a number",
      "An 'A' followed by a number"
    ],
    "answerIndex": 1,
    "explanation": "Prohibited areas are charted as 'P' followed by a number, for example P-40 around Camp David. Flight is prohibited in these areas for security or national welfare reasons.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-016",
    "section": "airspace",
    "topic": "Restricted areas",
    "question": "Restricted areas often contain:",
    "choices": [
      "Unusual, often invisible hazards such as artillery firing, aerial gunnery, or guided missiles",
      "Only parachute jumping",
      "Only glider operations",
      "Only weather balloons"
    ],
    "answerIndex": 0,
    "explanation": "Restricted areas denote unusual, often invisible hazards to aircraft, such as artillery firing, aerial gunnery, or guided missiles. They are charted with an 'R' followed by a number.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-017",
    "section": "airspace",
    "topic": "Warning areas",
    "question": "A warning area is:",
    "choices": [
      "An area where flight is always prohibited",
      "A military training route",
      "An area around a stadium",
      "Airspace of defined dimensions, extending from 3 NM outward from the coast of the United States, with hazards similar to restricted areas"
    ],
    "answerIndex": 3,
    "explanation": "Warning areas are similar to restricted areas, but the U.S. government does not have sole jurisdiction over the airspace. A warning area extends from 3 NM outward from the coast of the United States and is labeled with a 'W' and a number.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-018",
    "section": "airspace",
    "topic": "MOAs",
    "question": "Military operations areas (MOAs) are established to:",
    "choices": [
      "Prohibit all civil flight",
      "Protect the President",
      "Separate certain military training activities from IFR traffic",
      "Mark parachute jump zones"
    ],
    "answerIndex": 2,
    "explanation": "MOAs separate certain military training activities from IFR traffic. VFR pilots, including remote pilots, should exercise extreme caution in MOAs when military activity is being conducted. MOAs are shown with magenta hatched borders.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-019",
    "section": "airspace",
    "topic": "Alert areas",
    "question": "Alert areas are depicted to inform pilots of:",
    "choices": [
      "Areas where flight is prohibited",
      "Areas that may contain a high volume of pilot training or unusual aerial activity",
      "Controlled firing areas",
      "Temporary flight restrictions"
    ],
    "answerIndex": 1,
    "explanation": "Alert areas inform nonparticipating pilots of areas that may contain a high volume of pilot training or an unusual type of aerial activity. They are depicted with an 'A' followed by a number.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-020",
    "section": "airspace",
    "topic": "Controlled firing areas",
    "question": "Controlled firing areas differ from other special use airspace because:",
    "choices": [
      "Activities are suspended immediately when a spotter, radar, or ground lookout detects an approaching aircraft, and they are not charted",
      "They are always prohibited to all aircraft",
      "They are marked with solid blue lines",
      "They exist only over water"
    ],
    "answerIndex": 0,
    "explanation": "In a controlled firing area, activities are suspended when a spotter aircraft, radar, or ground lookout indicates an aircraft is approaching. CFAs are not charted because they do not cause a nonparticipating aircraft to change its flight path.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-021",
    "section": "airspace",
    "topic": "Military training routes",
    "question": "Military training routes (MTRs) labeled 'VR' are flown under:",
    "choices": [
      "Instrument flight rules",
      "Radar vectors only",
      "Night vision only",
      "Visual flight rules"
    ],
    "answerIndex": 3,
    "explanation": "MTRs labeled 'VR' are flown under visual flight rules, and those labeled 'IR' are flown under instrument flight rules. Routes flown at or below 1,500 feet AGL use four-digit identifiers, and routes with segments above 1,500 feet AGL use three-digit identifiers.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-022",
    "section": "airspace",
    "topic": "Military training routes",
    "question": "An MTR identified as VR-1207 is flown:",
    "choices": [
      "Under IFR, entirely above 1,500 feet AGL",
      "Under VFR, entirely above 1,500 feet AGL",
      "Under VFR, with at least one segment at or below 1,500 feet AGL",
      "Under IFR, at or below 1,500 feet AGL"
    ],
    "answerIndex": 2,
    "explanation": "'VR' means the route is flown under VFR. A four-digit identifier means the route includes at least one segment at or below 1,500 feet AGL, which is within the altitudes where small UAS fly.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-023",
    "section": "airspace",
    "topic": "TFRs",
    "question": "Temporary flight restrictions (TFRs) are issued by:",
    "choices": [
      "Sectional chart revisions",
      "NOTAM",
      "The Chart Supplement only",
      "LAANC"
    ],
    "answerIndex": 1,
    "explanation": "TFRs are issued by NOTAM and may be established to protect persons and property from hazards, provide a safe environment for disaster relief aircraft, protect public figures, and other reasons. Pilots can check for TFRs at tfr.faa.gov.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2; 14 CFR 107.47",
    "free": false
  },
  {
    "id": "AIR-024",
    "section": "airspace",
    "topic": "NOTAMs",
    "question": "A remote PIC must comply with flight restrictions in the proximity of certain areas designated by:",
    "choices": [
      "Notice to Air Missions (NOTAM), including 91.137 through 91.145 and 99.7",
      "The aircraft manufacturer",
      "The property owner",
      "The visual observer"
    ],
    "answerIndex": 0,
    "explanation": "A remote PIC must comply with 91.137 through 91.145 and 99.7, which cover flight restrictions near disaster areas, air shows, sporting events, space flight operations, and national security areas.",
    "citation": "14 CFR 107.47",
    "free": false
  },
  {
    "id": "AIR-025",
    "section": "airspace",
    "topic": "National security areas",
    "question": "In a national security area (NSA), pilots are:",
    "choices": [
      "Always prohibited from flying",
      "Required to get a LAANC authorization",
      "Required to fly above 10,000 feet",
      "Requested to voluntarily avoid flight through the area, and flight may be temporarily prohibited by regulation and NOTAM"
    ],
    "answerIndex": 3,
    "explanation": "NSAs are established where increased security of ground facilities is needed. Pilots are requested to voluntarily avoid them, and flight may be temporarily prohibited under 14 CFR part 99, with prohibitions disseminated by NOTAM.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-026",
    "section": "airspace",
    "topic": "LAANC",
    "question": "LAANC provides:",
    "choices": [
      "Weather briefings for drone pilots",
      "Drone registration numbers",
      "Near real-time airspace authorization for drone flights in controlled airspace, through FAA-approved service suppliers",
      "Remote pilot certificates"
    ],
    "answerIndex": 2,
    "explanation": "The Low Altitude Authorization and Notification Capability (LAANC) gives drone pilots access to controlled airspace at or below 400 feet through near real-time processing of airspace authorization requests, provided by FAA-approved UAS Service Suppliers.",
    "citation": "FAA, UAS Data Exchange (LAANC)",
    "free": true
  },
  {
    "id": "AIR-027",
    "section": "airspace",
    "topic": "LAANC",
    "question": "If a planned flight in controlled airspace is above the altitude shown on the UAS Facility Map grid, the remote pilot:",
    "choices": [
      "May fly anyway if below 400 feet",
      "Must request further coordination, which is reviewed by the FAA and is not approved in near real time",
      "Must get a waiver of 107.51 only",
      "Can get approval from the property owner"
    ],
    "answerIndex": 1,
    "explanation": "LAANC near real-time authorizations are available at or below the altitudes shown on UAS Facility Maps. Requests above those altitudes require further coordination with the FAA.",
    "citation": "FAA, UAS Data Exchange (LAANC)",
    "free": false
  },
  {
    "id": "AIR-028",
    "section": "airspace",
    "topic": "Airspace authorization",
    "question": "Where LAANC is not available, a part 107 pilot who needs to fly in controlled airspace can:",
    "choices": [
      "Apply for an authorization through the FAA's manual process (FAA DroneZone)",
      "Fly without authorization if below 200 feet",
      "Ask the airport manager for verbal permission",
      "Use a Remote ID broadcast module instead"
    ],
    "answerIndex": 0,
    "explanation": "At airports that do not offer LAANC, part 107 pilots can use the FAA's manual process to apply for an airspace authorization. Operations that need both a waiver and an airspace authorization must apply for both through FAA DroneZone.",
    "citation": "FAA, UAS Data Exchange (LAANC); FAA, Part 107 Airspace Authorizations",
    "free": false
  },
  {
    "id": "AIR-029",
    "section": "airspace",
    "topic": "UAS Facility Maps",
    "question": "UAS Facility Maps show:",
    "choices": [
      "Weather radar coverage",
      "Drone registration zones",
      "Remote ID broadcast ranges",
      "The maximum altitudes around airports where the FAA may authorize part 107 operations in controlled airspace"
    ],
    "answerIndex": 3,
    "explanation": "UAS Facility Maps show the maximum altitudes around airports at which the FAA may authorize part 107 UAS operations without additional safety analysis. They are used with LAANC and the manual authorization process.",
    "citation": "FAA, UAS Facility Maps",
    "free": false
  },
  {
    "id": "AIR-030",
    "section": "airspace",
    "topic": "Parachute operations",
    "question": "Sites used frequently for parachute jump operations are:",
    "choices": [
      "Shown only on IFR charts",
      "Not published anywhere",
      "Depicted on sectional charts, and published in the Chart Supplement",
      "Marked only by TFRs"
    ],
    "answerIndex": 2,
    "explanation": "Parachute jump aircraft operations are published in the Chart Supplement, and sites that are used frequently are depicted on sectional charts with a parachute symbol.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-031",
    "section": "airspace",
    "topic": "TRSA",
    "question": "Terminal Radar Service Areas (TRSAs) are depicted on sectional charts with:",
    "choices": [
      "A dashed magenta line",
      "A solid black line, with altitudes for each segment",
      "A solid blue line",
      "A magenta hatched line"
    ],
    "answerIndex": 1,
    "explanation": "TRSAs are depicted with a solid black line and altitudes for each segment. Participation in TRSA services is voluntary for VFR pilots.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-032",
    "section": "airspace",
    "topic": "Chart reading",
    "question": "On a sectional chart, the latitude and longitude grid is marked in:",
    "choices": [
      "Degrees and minutes",
      "Statute miles",
      "Nautical miles only",
      "Feet"
    ],
    "answerIndex": 0,
    "explanation": "Sectional charts use lines of latitude and longitude marked in degrees and minutes. One minute of latitude equals one nautical mile.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-033",
    "section": "airspace",
    "topic": "Chart reading",
    "question": "One minute of latitude equals:",
    "choices": [
      "1 statute mile",
      "1 kilometer",
      "60 nautical miles",
      "1 nautical mile"
    ],
    "answerIndex": 3,
    "explanation": "One minute of latitude equals one nautical mile, and one degree of latitude equals 60 nautical miles.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-034",
    "section": "airspace",
    "topic": "Chart reading",
    "question": "The number shown next to an obstruction symbol on a sectional chart, printed in bold with no parentheses, is the:",
    "choices": [
      "Height of the obstruction in feet AGL",
      "Elevation of the ground in meters",
      "Height of the top of the obstruction in feet MSL",
      "Distance to the nearest airport"
    ],
    "answerIndex": 2,
    "explanation": "The bold number next to an obstruction is the elevation of the top of the obstruction in feet MSL. The number in parentheses is the height of the obstruction in feet AGL.",
    "citation": "FAA-CT-8080-2H chart legend; Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-035",
    "section": "airspace",
    "topic": "Chart reading",
    "question": "Airport elevation on a sectional chart is given in:",
    "choices": [
      "Feet above ground level (AGL)",
      "Feet above mean sea level (MSL)",
      "Meters",
      "Flight levels"
    ],
    "answerIndex": 1,
    "explanation": "Airport elevations and obstruction elevations on sectional charts are given in feet above mean sea level. Remote pilots must account for the difference between MSL elevations and heights AGL.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-036",
    "section": "airspace",
    "topic": "Chart reading",
    "question": "A small unmanned aircraft is flying at 400 feet AGL near an airport whose elevation is 1,250 feet MSL. What is the aircraft's approximate altitude in MSL?",
    "choices": [
      "1,650 feet MSL",
      "400 feet MSL",
      "1,250 feet MSL",
      "850 feet MSL"
    ],
    "answerIndex": 0,
    "explanation": "MSL altitude equals field elevation plus height AGL: 1,250 + 400 = 1,650 feet MSL. Charted airspace ceilings are given in MSL, so remote pilots often need this conversion.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-037",
    "section": "airspace",
    "topic": "Chart Supplement",
    "question": "Which publication provides details about airports, such as runway data, communications frequencies, and parachute activity?",
    "choices": [
      "The Air Almanac",
      "A METAR",
      "The UAG test report",
      "The Chart Supplement U.S."
    ],
    "answerIndex": 3,
    "explanation": "The Chart Supplement U.S. (formerly the Airport/Facility Directory) provides detailed airport information, including communications frequencies, runway data, and parachute jump operations.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-038",
    "section": "airspace",
    "topic": "Chart scenarios",
    "question": "A sectional chart shows an airport surrounded by a dashed blue line with a dashed blue box reading '[26]'. A remote pilot wants to fly 1 NM from the airport at 200 feet AGL. What is required?",
    "choices": [
      "Nothing, because the flight is below 400 feet",
      "Permission from the using agency",
      "Prior ATC authorization, because the flight is in Class D airspace",
      "A waiver of 107.51"
    ],
    "answerIndex": 2,
    "explanation": "A dashed blue line marks Class D airspace, and the bracketed number is the ceiling in hundreds of feet MSL. Part 107 operations in Class D require prior authorization from ATC, which can often be obtained through LAANC.",
    "citation": "14 CFR 107.41; Remote Pilot Study Guide FAA-G-8082-22, ch. 2",
    "free": false
  },
  {
    "id": "AIR-039",
    "section": "airspace",
    "topic": "Chart scenarios",
    "question": "A sectional chart shows a magenta-colored area labeled 'R-2501'. Before flying a small UAS inside it, the remote pilot must:",
    "choices": [
      "Only check the weather",
      "Have permission from the using or controlling agency, as appropriate",
      "Get permission from the landowner only",
      "File a flight plan"
    ],
    "answerIndex": 1,
    "explanation": "An 'R' followed by a number marks a restricted area. Operating a small unmanned aircraft in prohibited or restricted areas requires permission from the using or controlling agency, as appropriate.",
    "citation": "14 CFR 107.45",
    "free": false
  },
  {
    "id": "WX-001",
    "section": "weather",
    "topic": "METAR",
    "question": "A METAR is:",
    "choices": [
      "An hourly surface aviation weather observation",
      "A forecast for an airport",
      "A pilot weather report",
      "A forecast of winds aloft"
    ],
    "answerIndex": 0,
    "explanation": "METARs are hourly surface aviation weather observations. A special report, SPECI, is issued when conditions change significantly between hourly reports.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": true
  },
  {
    "id": "WX-002",
    "section": "weather",
    "topic": "METAR time",
    "question": "In the METAR entry '121755Z', the '1755Z' means:",
    "choices": [
      "5:55 p.m. local time",
      "The 17th day at 55 minutes past noon",
      "Wind from 175 degrees at 55 knots",
      "17:55 Coordinated Universal Time (UTC) on the 12th day of the month"
    ],
    "answerIndex": 3,
    "explanation": "METAR date-time groups are given as the day of the month followed by the time in UTC, indicated by 'Z'. '121755Z' means the 12th day of the month at 17:55 UTC.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-003",
    "section": "weather",
    "topic": "METAR wind",
    "question": "In a METAR, '27010KT' means the wind is:",
    "choices": [
      "From 270 degrees magnetic at 10 mph",
      "Toward 270 degrees at 10 knots",
      "From 270 degrees true at 10 knots",
      "From 010 degrees at 270 knots"
    ],
    "answerIndex": 2,
    "explanation": "Wind is reported as a three-digit true direction followed by a two- or three-digit speed and 'KT' for knots. '27010KT' means wind from 270 degrees true at 10 knots.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": true
  },
  {
    "id": "WX-004",
    "section": "weather",
    "topic": "METAR wind",
    "question": "In a METAR, '18015G25KT' indicates:",
    "choices": [
      "Wind from 180 degrees at 25 knots, gusting to 15 knots",
      "Wind from 180 degrees at 15 knots, gusting to 25 knots",
      "Wind variable between 180 and 15 degrees",
      "Wind from 015 degrees at 180 knots"
    ],
    "answerIndex": 1,
    "explanation": "A 'G' followed by a number indicates gusts. '18015G25KT' means wind from 180 degrees at 15 knots with gusts to 25 knots.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-005",
    "section": "weather",
    "topic": "METAR wind",
    "question": "The METAR wind entry 'VRB03KT' means:",
    "choices": [
      "Wind direction is variable at 3 knots",
      "Wind is from 3 degrees at variable speed",
      "Wind is very rough at 3 knots",
      "Visibility is 3 miles"
    ],
    "answerIndex": 0,
    "explanation": "'VRB' indicates that the wind direction is variable, usually for light winds. 'VRB03KT' means variable direction at 3 knots.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-006",
    "section": "weather",
    "topic": "METAR visibility",
    "question": "In a METAR, visibility is reported in:",
    "choices": [
      "Nautical miles",
      "Kilometers",
      "Feet",
      "Statute miles"
    ],
    "answerIndex": 3,
    "explanation": "Visibility in a METAR is reported in statute miles, for example '10SM' for 10 statute miles. 'M' before a value means 'less than', as in 'M1/4SM'.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-007",
    "section": "weather",
    "topic": "METAR weather",
    "question": "In a METAR, '-RA BR' means:",
    "choices": [
      "Heavy rain and fog",
      "Freezing rain and haze",
      "Light rain and mist",
      "Rain showers and smoke"
    ],
    "answerIndex": 2,
    "explanation": "A minus sign indicates light intensity, 'RA' is rain, and 'BR' is mist. A plus sign indicates heavy intensity.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-008",
    "section": "weather",
    "topic": "METAR weather",
    "question": "In METAR codes, 'FG' means fog, which is reported when visibility is:",
    "choices": [
      "Less than 3 statute miles",
      "Less than 5/8 statute mile",
      "Less than 7 statute miles",
      "Less than 1/4 statute mile"
    ],
    "answerIndex": 1,
    "explanation": "Fog (FG) is reported when visibility is less than 5/8 statute mile. Mist (BR) is reported when visibility is 5/8 statute mile up to 7 statute miles.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-009",
    "section": "weather",
    "topic": "METAR sky",
    "question": "In a METAR, 'BKN025' means:",
    "choices": [
      "Broken clouds at 2,500 feet AGL",
      "Broken clouds at 250 feet AGL",
      "Broken clouds at 25,000 feet MSL",
      "A ceiling of 2,500 feet MSL"
    ],
    "answerIndex": 0,
    "explanation": "Sky cover is reported with a coverage abbreviation and a three-digit height in hundreds of feet AGL. 'BKN025' means broken clouds with bases at 2,500 feet above ground level.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": true
  },
  {
    "id": "WX-010",
    "section": "weather",
    "topic": "Ceiling",
    "question": "The ceiling is the height above the earth's surface of the lowest layer of clouds reported as:",
    "choices": [
      "Few or scattered",
      "Any cloud layer",
      "Scattered or broken",
      "Broken, overcast, or obscuration, and not classified as thin or partial"
    ],
    "answerIndex": 3,
    "explanation": "Ceiling means the height above the earth's surface of the lowest layer of clouds or obscuring phenomena reported as broken, overcast, or obscuration, and not classified as thin or partial.",
    "citation": "14 CFR 1.1",
    "free": false
  },
  {
    "id": "WX-011",
    "section": "weather",
    "topic": "METAR sky",
    "question": "Which sky cover report can constitute a ceiling?",
    "choices": [
      "SCT010",
      "FEW010",
      "OVC010",
      "CLR"
    ],
    "answerIndex": 2,
    "explanation": "Overcast (OVC) and broken (BKN) layers are ceilings. Few (FEW) and scattered (SCT) layers are not ceilings.",
    "citation": "14 CFR 1.1; Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-012",
    "section": "weather",
    "topic": "METAR temperature",
    "question": "In a METAR, '18/12' means:",
    "choices": [
      "Temperature 18°F, dew point 12°F",
      "Temperature 18°C, dew point 12°C",
      "Wind 18 knots gusting 12",
      "Visibility 18 miles, ceiling 1,200 feet"
    ],
    "answerIndex": 1,
    "explanation": "Temperature and dew point are reported in degrees Celsius, separated by a slash. '18/12' means a temperature of 18°C and a dew point of 12°C. An 'M' prefix indicates below zero.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-013",
    "section": "weather",
    "topic": "METAR altimeter",
    "question": "In a METAR, 'A2992' means the altimeter setting is:",
    "choices": [
      "29.92 inches of mercury",
      "299.2 millibars",
      "2,992 feet",
      "29.92 knots"
    ],
    "answerIndex": 0,
    "explanation": "The altimeter setting is reported with an 'A' followed by four digits in inches of mercury. 'A2992' means 29.92 inHg.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-014",
    "section": "weather",
    "topic": "TAF",
    "question": "A Terminal Aerodrome Forecast (TAF) is:",
    "choices": [
      "An observation of current conditions",
      "A report from a pilot in flight",
      "A forecast for an entire state",
      "A forecast of expected weather conditions within 5 statute miles of an airport, usually valid for 24 or 30 hours"
    ],
    "answerIndex": 3,
    "explanation": "A TAF is a concise statement of expected meteorological conditions within a 5 statute mile radius of an airport, usually valid for a 24-hour or 30-hour period.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": true
  },
  {
    "id": "WX-015",
    "section": "weather",
    "topic": "TAF",
    "question": "In a TAF, 'FM1500' indicates:",
    "choices": [
      "Fog and mist at 1500 feet",
      "A forecast issued at 1500",
      "A rapid change in conditions beginning at 15:00 UTC",
      "Wind from 150 degrees"
    ],
    "answerIndex": 2,
    "explanation": "'FM' (from) indicates a rapid change, usually within an hour, to a new set of prevailing conditions beginning at the time given in UTC.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-016",
    "section": "weather",
    "topic": "TAF",
    "question": "In a TAF, 'TEMPO' indicates:",
    "choices": [
      "A permanent change in conditions",
      "Temporary fluctuations expected to last less than one hour at a time and, in total, less than half the period",
      "A gradual change over the whole period",
      "The forecast is temporary and will be replaced"
    ],
    "answerIndex": 1,
    "explanation": "'TEMPO' describes temporary fluctuations in forecast conditions that are expected to last less than one hour in each instance and, in aggregate, cover less than half of the indicated period.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-017",
    "section": "weather",
    "topic": "TAF",
    "question": "In a TAF, 'PROB30' means:",
    "choices": [
      "A 30 percent probability of the conditions occurring",
      "A 30 percent chance the forecast is wrong",
      "Conditions lasting 30 minutes",
      "Visibility of 30 miles"
    ],
    "answerIndex": 0,
    "explanation": "'PROB30' or 'PROB40' indicates the probability, in percent, of thunderstorms or precipitation events occurring, along with associated conditions.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-018",
    "section": "weather",
    "topic": "PIREP",
    "question": "A pilot weather report (PIREP) is:",
    "choices": [
      "A forecast issued by a control tower",
      "A satellite image",
      "A ground observation",
      "A report of actual weather conditions encountered by an aircraft in flight"
    ],
    "answerIndex": 3,
    "explanation": "PIREPs are reports of weather conditions encountered by aircraft in flight, such as turbulence, icing, cloud tops, and visibility.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-019",
    "section": "weather",
    "topic": "Weather briefings",
    "question": "Which source provides official weather briefings and flight planning information for pilots?",
    "choices": [
      "The aircraft manufacturer",
      "The local airport restaurant",
      "Flight Service",
      "The Remote ID broadcast"
    ],
    "answerIndex": 2,
    "explanation": "Flight Service provides weather briefings and flight planning services to pilots, including remote pilots.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-020",
    "section": "weather",
    "topic": "Convective SIGMET",
    "question": "A convective SIGMET (WST) is issued for:",
    "choices": [
      "Light turbulence only",
      "Severe thunderstorms, embedded thunderstorms, lines of thunderstorms, or thunderstorms covering a large area",
      "Clear skies",
      "Light rain showers"
    ],
    "answerIndex": 1,
    "explanation": "Convective SIGMETs are issued for severe thunderstorms with surface winds of 50 knots or more, hail 3/4 inch or larger, or tornadoes; embedded thunderstorms; lines of thunderstorms; and thunderstorms affecting 40 percent or more of an area of at least 3,000 square miles.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a",
    "free": false
  },
  {
    "id": "WX-021",
    "section": "weather",
    "topic": "Density altitude",
    "question": "Density altitude is:",
    "choices": [
      "Pressure altitude corrected for nonstandard temperature",
      "The height above ground level",
      "The altitude shown on a GPS",
      "The altitude of the cloud base"
    ],
    "answerIndex": 0,
    "explanation": "Density altitude is pressure altitude corrected for nonstandard temperature. High density altitude reduces aircraft performance.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-022",
    "section": "weather",
    "topic": "Density altitude",
    "question": "Which conditions produce high density altitude?",
    "choices": [
      "Low elevations, high pressure, low temperatures, and low humidity",
      "High pressure and low temperature",
      "Low humidity and cold air",
      "High elevations, low atmospheric pressure, high temperatures, and high humidity"
    ],
    "answerIndex": 3,
    "explanation": "High elevations, low atmospheric pressure, high temperatures, high humidity, or a combination of these result in high density altitude. The opposite conditions produce low density altitude.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": true
  },
  {
    "id": "WX-023",
    "section": "weather",
    "topic": "Density altitude",
    "question": "How does high density altitude affect small UAS performance?",
    "choices": [
      "It improves performance",
      "It has no effect",
      "It reduces performance, because propellers and motors produce less thrust in thinner air",
      "It increases battery capacity"
    ],
    "answerIndex": 2,
    "explanation": "In high density altitude conditions, the air is less dense, so propellers produce less thrust and performance is reduced. Climb rate, lift, and maneuverability can suffer.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-024",
    "section": "weather",
    "topic": "Humidity",
    "question": "Why does moist air reduce performance compared with dry air?",
    "choices": [
      "Water vapor is heavier than air, so moist air is denser",
      "Water vapor is lighter than air, so moist air is less dense",
      "Moisture cools the motors",
      "Moisture increases air pressure"
    ],
    "answerIndex": 1,
    "explanation": "Water vapor is lighter than air, so moist air is lighter than dry air. As the water content of the air increases, the air becomes less dense, which reduces performance.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-025",
    "section": "weather",
    "topic": "Stability",
    "question": "Stable air is associated with:",
    "choices": [
      "Stratiform clouds, smooth air, poor visibility, and steady precipitation",
      "Cumuliform clouds, turbulence, and good visibility",
      "Thunderstorms and gusty winds",
      "Clear air turbulence only"
    ],
    "answerIndex": 0,
    "explanation": "Stable air tends to produce stratiform clouds and fog, smooth air, poor visibility, and steady precipitation. Unstable air produces cumuliform clouds, turbulence, good visibility, and showery precipitation.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-026",
    "section": "weather",
    "topic": "Thunderstorms",
    "question": "Thunderstorms require which conditions to form?",
    "choices": [
      "Stable air and low humidity",
      "Cold, dry air and high pressure",
      "A temperature inversion",
      "Sufficient water vapor, an unstable lapse rate, and an initial upward boost (lift)"
    ],
    "answerIndex": 3,
    "explanation": "Thunderstorm formation requires sufficient water vapor, an unstable lapse rate, and an initial upward boost (lift) to start the process.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-027",
    "section": "weather",
    "topic": "Thunderstorms",
    "question": "The mature stage of a thunderstorm is characterized by:",
    "choices": [
      "Updrafts only",
      "Downdrafts only",
      "Precipitation reaching the surface, with both updrafts and downdrafts",
      "Dissipation of all clouds"
    ],
    "answerIndex": 2,
    "explanation": "The cumulus stage has updrafts. The mature stage begins when precipitation reaches the surface and has both updrafts and downdrafts. The dissipating stage is dominated by downdrafts.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-028",
    "section": "weather",
    "topic": "Wind shear",
    "question": "Wind shear is:",
    "choices": [
      "A steady wind from one direction",
      "A sudden change in wind speed or direction over a short distance",
      "A decrease in air density",
      "A type of cloud"
    ],
    "answerIndex": 1,
    "explanation": "Wind shear is a sudden, drastic change in wind speed and/or direction over a short distance. It can occur at any altitude and can be hazardous to small UAS.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-029",
    "section": "weather",
    "topic": "Fog",
    "question": "Radiation fog usually forms:",
    "choices": [
      "On clear, calm nights when the ground cools and cools the air above it to the dew point",
      "When warm, moist air moves over a cold surface",
      "On windy afternoons",
      "Only over mountains"
    ],
    "answerIndex": 0,
    "explanation": "Radiation fog forms on clear, calm nights when the ground radiates heat and cools the air near the surface to its dew point. Advection fog forms when warm, moist air moves over a cooler surface.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-030",
    "section": "weather",
    "topic": "Fog",
    "question": "Advection fog is most likely to form when:",
    "choices": [
      "The ground cools on a calm, clear night",
      "Cold air moves over warm water",
      "Air rises up a mountain slope",
      "Warm, moist air moves over a cooler surface"
    ],
    "answerIndex": 3,
    "explanation": "Advection fog forms when warm, moist air moves over a cooler surface, and unlike radiation fog it needs wind. Upslope fog forms when moist, stable air is forced up sloping terrain.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-031",
    "section": "weather",
    "topic": "Icing",
    "question": "Structural icing on a small unmanned aircraft is most likely when:",
    "choices": [
      "The air is dry and warm",
      "The temperature is well above freezing",
      "Visible moisture is present and the temperature is at or below freezing",
      "The sky is clear"
    ],
    "answerIndex": 2,
    "explanation": "Structural icing requires visible moisture, such as clouds or rain, and aircraft surfaces at or below freezing. Ice adds weight and disrupts airflow over propellers, reducing performance.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-032",
    "section": "weather",
    "topic": "Temperature inversion",
    "question": "A temperature inversion, where temperature increases with altitude, is associated with:",
    "choices": [
      "Unstable air and good visibility",
      "Stable air and poor visibility from trapped smoke, dust, and moisture",
      "Strong thunderstorms",
      "High density altitude"
    ],
    "answerIndex": 1,
    "explanation": "A temperature inversion is a stable condition in which temperature increases with altitude. Inversions can trap smoke, dust, and moisture near the surface, reducing visibility.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "WX-033",
    "section": "weather",
    "topic": "Obstructions",
    "question": "Wind flowing over or around buildings and terrain can create:",
    "choices": [
      "Turbulence on the downwind side",
      "Smooth air on the downwind side",
      "Higher air density",
      "Lower density altitude"
    ],
    "answerIndex": 0,
    "explanation": "Obstructions such as buildings and terrain disturb wind flow and can create turbulence, especially on the downwind (leeward) side. Remote pilots should plan for this near structures.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b",
    "free": false
  },
  {
    "id": "LOAD-001",
    "section": "loading",
    "topic": "Weight",
    "question": "Adding weight to a small unmanned aircraft generally:",
    "choices": [
      "Improves performance",
      "Has no effect",
      "Increases battery life",
      "Reduces performance, such as climb rate and flight time"
    ],
    "answerIndex": 3,
    "explanation": "Excess weight reduces performance: the aircraft climbs more slowly, uses more power, and has shorter endurance. The remote PIC must ensure the aircraft stays within the manufacturer's weight limits.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 4",
    "free": true
  },
  {
    "id": "LOAD-002",
    "section": "loading",
    "topic": "Center of gravity",
    "question": "The center of gravity (CG) is:",
    "choices": [
      "The center of the battery",
      "The point where lift is zero",
      "The point at which the aircraft would balance if suspended",
      "The middle of the control station"
    ],
    "answerIndex": 2,
    "explanation": "The center of gravity is the point at which an aircraft would balance if it were suspended. Its location affects stability and controllability.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 4",
    "free": true
  },
  {
    "id": "LOAD-003",
    "section": "loading",
    "topic": "Center of gravity",
    "question": "If the CG of a small unmanned aircraft is outside the manufacturer's limits, the aircraft may:",
    "choices": [
      "Fly more efficiently",
      "Become difficult or impossible to control",
      "Use less battery power",
      "Become more stable in all cases"
    ],
    "answerIndex": 1,
    "explanation": "Operating outside the CG limits can make the aircraft unstable or uncontrollable. Payloads and batteries should be placed so the CG stays within limits.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 4",
    "free": false
  },
  {
    "id": "LOAD-004",
    "section": "loading",
    "topic": "Load factor",
    "question": "Load factor is:",
    "choices": [
      "The ratio of the load supported by the aircraft to its actual weight, often expressed in Gs",
      "The weight of the payload divided by battery weight",
      "The maximum payload allowed",
      "The ratio of thrust to drag"
    ],
    "answerIndex": 0,
    "explanation": "Load factor is the ratio of the total load supported by the aircraft's wings or rotors to the actual weight of the aircraft, expressed in Gs.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 4",
    "free": false
  },
  {
    "id": "LOAD-005",
    "section": "loading",
    "topic": "Load factor",
    "question": "In a level, coordinated turn, load factor:",
    "choices": [
      "Decreases as the bank angle increases",
      "Stays the same at any bank angle",
      "Becomes zero",
      "Increases as the bank angle increases"
    ],
    "answerIndex": 3,
    "explanation": "In a level turn, load factor increases with bank angle. At 60 degrees of bank, the load factor is 2 Gs, so the structure supports twice the aircraft's weight.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 4; FAA-CT-8080-2H, Figure 2",
    "free": false
  },
  {
    "id": "LOAD-006",
    "section": "loading",
    "topic": "Load factor",
    "question": "An increased load factor on a small unmanned aircraft:",
    "choices": [
      "Decreases stall speed",
      "Has no effect on stall speed",
      "Increases stall speed and structural stress",
      "Reduces structural stress"
    ],
    "answerIndex": 2,
    "explanation": "As load factor increases, stall speed increases and the structure carries more load. Steep turns and abrupt maneuvers raise load factor.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 4",
    "free": false
  },
  {
    "id": "LOAD-007",
    "section": "loading",
    "topic": "Performance",
    "question": "Which factor reduces the performance of a small unmanned aircraft?",
    "choices": [
      "Low temperature",
      "High density altitude",
      "Low humidity",
      "Low elevation"
    ],
    "answerIndex": 1,
    "explanation": "High density altitude, caused by high elevation, high temperature, low pressure, or high humidity, reduces performance. Heavy loads and high load factors also reduce performance.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 8",
    "free": false
  },
  {
    "id": "LOAD-008",
    "section": "loading",
    "topic": "Performance",
    "question": "Before a flight with an added payload, the remote PIC should:",
    "choices": [
      "Check the manufacturer's performance data and weight limits for the aircraft",
      "Assume performance will not change",
      "Fly higher to test it",
      "Remove the battery label"
    ],
    "answerIndex": 0,
    "explanation": "The remote PIC should consult the manufacturer's data for weight, CG, and performance limits, and ensure any attached object is secure and does not adversely affect flight characteristics or controllability.",
    "citation": "14 CFR 107.49(e); Remote Pilot Study Guide FAA-G-8082-22, ch. 8",
    "free": false
  },
  {
    "id": "LOAD-009",
    "section": "loading",
    "topic": "Payload",
    "question": "A payload attached to a small unmanned aircraft must be:",
    "choices": [
      "Lighter than the battery",
      "Mounted on top of the aircraft",
      "Approved by ATC",
      "Secure and not adversely affect the flight characteristics or controllability of the aircraft"
    ],
    "answerIndex": 3,
    "explanation": "Prior to flight, the remote PIC must ensure that any object attached or carried by the small unmanned aircraft is secure and does not adversely affect the flight characteristics or controllability of the aircraft.",
    "citation": "14 CFR 107.49(e)",
    "free": false
  },
  {
    "id": "LOAD-010",
    "section": "loading",
    "topic": "Battery",
    "question": "Cold temperatures can affect lithium polymer batteries by:",
    "choices": [
      "Increasing their capacity",
      "Having no effect",
      "Reducing their available capacity and performance",
      "Making them lighter"
    ],
    "answerIndex": 2,
    "explanation": "Cold temperatures reduce battery performance and available capacity, which can shorten flight time. Remote pilots should follow manufacturer guidance for battery temperature.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 8",
    "free": false
  },
  {
    "id": "LOAD-011",
    "section": "loading",
    "topic": "Stalls",
    "question": "A stall occurs when:",
    "choices": [
      "The aircraft runs out of battery",
      "The wing or rotor exceeds its critical angle of attack",
      "The aircraft exceeds its maximum speed",
      "The engine stops"
    ],
    "answerIndex": 1,
    "explanation": "A stall occurs when the critical angle of attack is exceeded, regardless of airspeed, attitude, or weight.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 4",
    "free": false
  },
  {
    "id": "OPS-001",
    "section": "operations",
    "topic": "Emergency procedures",
    "question": "If a small unmanned aircraft loses its control link (lost link), the remote pilot should:",
    "choices": [
      "Follow the manufacturer's lost-link procedures, such as a preprogrammed return-to-home",
      "Immediately turn off the controller",
      "Wait for the battery to run out",
      "Call ATC for vectors"
    ],
    "answerIndex": 0,
    "explanation": "Remote pilots should know and follow the manufacturer's procedures for lost link, which often include a return-to-home or landing function. Planning for lost link before flight is part of emergency preparedness.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 5",
    "free": true
  },
  {
    "id": "OPS-002",
    "section": "operations",
    "topic": "Emergency procedures",
    "question": "A flyaway is:",
    "choices": [
      "A planned flight beyond visual line of sight",
      "A normal return-to-home",
      "A landing at an alternate site",
      "An uncommanded flight in which the aircraft does not respond to control inputs"
    ],
    "answerIndex": 3,
    "explanation": "A flyaway is an uncommanded or uncontrolled flight. Remote pilots should plan contingency procedures, such as switching flight modes or activating return-to-home, and consider notifying ATC if the aircraft may enter controlled airspace or pose a hazard.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 5",
    "free": false
  },
  {
    "id": "OPS-003",
    "section": "operations",
    "topic": "Emergency procedures",
    "question": "If a small UAS emergency could affect manned aircraft, the remote pilot should:",
    "choices": [
      "Never contact ATC",
      "Only notify the client",
      "Notify ATC if the situation could endanger other aircraft",
      "Wait until the next day"
    ],
    "answerIndex": 2,
    "explanation": "If an emergency could affect other aircraft, such as a flyaway toward an airport or into controlled airspace, the remote pilot should notify ATC.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 5",
    "free": false
  },
  {
    "id": "OPS-004",
    "section": "operations",
    "topic": "Crew resource management",
    "question": "Crew resource management (CRM) is:",
    "choices": [
      "Managing the cost of the crew",
      "The effective use of all available resources, including people, equipment, and information, to achieve safe flight",
      "Scheduling crew shifts",
      "Programming the flight controller"
    ],
    "answerIndex": 1,
    "explanation": "CRM is the effective use of all available resources: human resources, hardware, and information. Good CRM improves situational awareness and decision-making.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 6",
    "free": true
  },
  {
    "id": "OPS-005",
    "section": "operations",
    "topic": "Crew resource management",
    "question": "Before flight, the remote PIC should brief the crew on:",
    "choices": [
      "Roles, responsibilities, communication methods, and emergency procedures",
      "Only the flight time",
      "Only the camera settings",
      "The client's budget"
    ],
    "answerIndex": 0,
    "explanation": "Briefing the crew on roles, responsibilities, communication, and emergency and contingency procedures helps the team work together and respond correctly if something goes wrong.",
    "citation": "14 CFR 107.49(b); Remote Pilot Study Guide FAA-G-8082-22, ch. 6",
    "free": false
  },
  {
    "id": "OPS-006",
    "section": "operations",
    "topic": "Crew resource management",
    "question": "Effective communication between the remote pilot and visual observer should be:",
    "choices": [
      "Limited to hand signals at long distances",
      "Done only after the flight",
      "Avoided to reduce distractions",
      "Clear, concise, and confirmed by the receiver"
    ],
    "answerIndex": 3,
    "explanation": "Effective communication is clear and concise, and the receiver should acknowledge and confirm the message. Standard terms reduce confusion.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 6",
    "free": false
  },
  {
    "id": "OPS-007",
    "section": "operations",
    "topic": "Radio communications",
    "question": "The Common Traffic Advisory Frequency (CTAF) is used:",
    "choices": [
      "Only by ATC to issue clearances",
      "Only for emergency calls",
      "By pilots at airports without an operating control tower to announce their positions and intentions",
      "Only by military aircraft"
    ],
    "answerIndex": 2,
    "explanation": "CTAF is used by pilots at non-towered airports to announce their positions and intentions and coordinate with other traffic.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 7",
    "free": false
  },
  {
    "id": "OPS-008",
    "section": "operations",
    "topic": "Radio communications",
    "question": "Airport advisory frequencies are listed in:",
    "choices": [
      "METARs only",
      "The Chart Supplement and on sectional charts",
      "The remote pilot certificate",
      "The Remote ID broadcast"
    ],
    "answerIndex": 1,
    "explanation": "Frequencies such as CTAF, UNICOM, and tower frequencies are published in the Chart Supplement and shown on sectional charts near the airport data.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 7",
    "free": false
  },
  {
    "id": "OPS-009",
    "section": "operations",
    "topic": "Radio communications",
    "question": "When transmitting on an aviation radio, the pilot should:",
    "choices": [
      "Listen before transmitting, then speak clearly and concisely",
      "Transmit continuously to hold the frequency",
      "Speak as quickly as possible",
      "Use slang to save time"
    ],
    "answerIndex": 0,
    "explanation": "Pilots should listen before transmitting to avoid blocking others, and speak clearly and concisely using standard phraseology.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 7",
    "free": false
  },
  {
    "id": "OPS-010",
    "section": "operations",
    "topic": "Radio communications",
    "question": "The emergency frequency monitored by most aviation facilities is:",
    "choices": [
      "122.8 MHz",
      "123.0 MHz",
      "118.0 MHz",
      "121.5 MHz"
    ],
    "answerIndex": 3,
    "explanation": "121.5 MHz is the international emergency frequency, monitored by most towers and Flight Service.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 7",
    "free": false
  },
  {
    "id": "OPS-011",
    "section": "operations",
    "topic": "Radio communications",
    "question": "In the aviation phonetic alphabet, the letters 'U', 'A', and 'G' are spoken as:",
    "choices": [
      "Uncle, Adam, George",
      "Union, Able, Gold",
      "Uniform, Alfa, Golf",
      "Ultra, Alpha, Green"
    ],
    "answerIndex": 2,
    "explanation": "The ICAO phonetic alphabet uses Uniform for U, Alfa for A, and Golf for G.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 7",
    "free": false
  },
  {
    "id": "OPS-012",
    "section": "operations",
    "topic": "ADM",
    "question": "Aeronautical decision-making (ADM) is:",
    "choices": [
      "A method of programming autopilots",
      "A systematic approach to the mental process used by pilots to determine the best course of action",
      "A type of weather forecast",
      "A maintenance checklist"
    ],
    "answerIndex": 1,
    "explanation": "ADM is a systematic approach to the mental process used by pilots to consistently determine the best course of action in response to a given set of circumstances.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 10",
    "free": true
  },
  {
    "id": "OPS-013",
    "section": "operations",
    "topic": "ADM",
    "question": "The hazardous attitude of 'anti-authority' is best countered by thinking:",
    "choices": [
      "Follow the rules. They are usually right.",
      "Not so fast. Think first.",
      "It could happen to me.",
      "I'm not helpless. I can make a difference."
    ],
    "answerIndex": 0,
    "explanation": "The antidote for anti-authority is 'Follow the rules. They are usually right.' The other antidotes match impulsivity, invulnerability, macho, and resignation.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 10",
    "free": true
  },
  {
    "id": "OPS-014",
    "section": "operations",
    "topic": "ADM",
    "question": "A pilot who thinks 'What's the use?' is showing which hazardous attitude?",
    "choices": [
      "Macho",
      "Impulsivity",
      "Invulnerability",
      "Resignation"
    ],
    "answerIndex": 3,
    "explanation": "Resignation is the attitude of someone who feels they cannot make a difference. The antidote is 'I'm not helpless. I can make a difference.'",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 10",
    "free": false
  },
  {
    "id": "OPS-015",
    "section": "operations",
    "topic": "ADM",
    "question": "The antidote for the 'impulsivity' hazardous attitude is:",
    "choices": [
      "Follow the rules. They are usually right.",
      "Taking chances is foolish.",
      "Not so fast. Think first.",
      "It could happen to me."
    ],
    "answerIndex": 2,
    "explanation": "Impulsivity is the attitude of doing something quickly without thinking. The antidote is 'Not so fast. Think first.'",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 10",
    "free": false
  },
  {
    "id": "OPS-016",
    "section": "operations",
    "topic": "ADM",
    "question": "The IMSAFE checklist helps a pilot assess:",
    "choices": [
      "The aircraft's maintenance status",
      "Illness, Medication, Stress, Alcohol, Fatigue, and Eating/Emotion",
      "Weather conditions",
      "Airspace restrictions"
    ],
    "answerIndex": 1,
    "explanation": "IMSAFE is a personal checklist: Illness, Medication, Stress, Alcohol, Fatigue, and Eating/Emotion. It helps pilots judge their fitness for flight.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 10",
    "free": false
  },
  {
    "id": "OPS-017",
    "section": "operations",
    "topic": "ADM",
    "question": "The PAVE checklist identifies risk in which areas?",
    "choices": [
      "Pilot, Aircraft, enVironment, and External pressures",
      "Power, Altitude, Velocity, and Endurance",
      "Planning, Approach, Visibility, and Emergencies",
      "Payload, Airspace, Voltage, and Equipment"
    ],
    "answerIndex": 0,
    "explanation": "PAVE divides the risks of flight into Pilot, Aircraft, enVironment, and External pressures.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 10",
    "free": false
  },
  {
    "id": "OPS-018",
    "section": "operations",
    "topic": "ADM",
    "question": "External pressures in ADM are:",
    "choices": [
      "Wind and turbulence",
      "Battery voltage limits",
      "ATC instructions",
      "Influences outside the flight, such as a client's desire to finish a job, that can lead to poor decisions"
    ],
    "answerIndex": 3,
    "explanation": "External pressures are influences from outside the flight, such as pressure from clients, employers, or schedules, that can push pilots to continue when it is not safe.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 10",
    "free": false
  },
  {
    "id": "OPS-019",
    "section": "operations",
    "topic": "Physiology",
    "question": "Hyperventilation is:",
    "choices": [
      "A lack of oxygen at altitude",
      "A type of fatigue",
      "Breathing too rapidly, which lowers carbon dioxide in the blood",
      "An inner ear problem"
    ],
    "answerIndex": 2,
    "explanation": "Hyperventilation is breathing too rapidly, often caused by stress or anxiety, which lowers carbon dioxide in the blood. Slowing the breathing rate or breathing into a bag helps.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 9",
    "free": false
  },
  {
    "id": "OPS-020",
    "section": "operations",
    "topic": "Physiology",
    "question": "Dehydration can affect a remote pilot by:",
    "choices": [
      "Improving concentration",
      "Causing fatigue, headaches, and reduced alertness",
      "Having no effect",
      "Improving night vision"
    ],
    "answerIndex": 1,
    "explanation": "Dehydration can cause fatigue, headaches, dizziness, and reduced alertness. Remote pilots often work outdoors and should drink plenty of water.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 9",
    "free": false
  },
  {
    "id": "OPS-021",
    "section": "operations",
    "topic": "Physiology",
    "question": "Over-the-counter medications can be a concern for remote pilots because:",
    "choices": [
      "Some cause drowsiness or other side effects that impair performance",
      "They are always safe",
      "They improve reaction time",
      "They are prohibited by the FAA in all cases"
    ],
    "answerIndex": 0,
    "explanation": "Many over-the-counter medications, such as cold and allergy remedies, can cause drowsiness or other side effects. Pilots should read labels and consult a physician or aviation medical examiner if unsure.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 9",
    "free": false
  },
  {
    "id": "OPS-022",
    "section": "operations",
    "topic": "Physiology",
    "question": "Stress and fatigue can:",
    "choices": [
      "Improve focus",
      "Have no effect on performance",
      "Increase night vision",
      "Reduce attention, slow reactions, and lead to poor decisions"
    ],
    "answerIndex": 3,
    "explanation": "Stress and fatigue degrade attention, reaction time, and judgment. Remote pilots should recognize these effects and avoid flying when impaired.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 9",
    "free": false
  },
  {
    "id": "OPS-023",
    "section": "operations",
    "topic": "Night vision",
    "question": "At night, the eyes adapt to darkness best after about:",
    "choices": [
      "5 minutes",
      "2 hours",
      "30 minutes in the dark",
      "1 minute"
    ],
    "answerIndex": 2,
    "explanation": "The eyes take about 30 minutes to fully adapt to darkness. Bright lights can destroy night adaptation quickly.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 9",
    "free": false
  },
  {
    "id": "OPS-024",
    "section": "operations",
    "topic": "Night vision",
    "question": "To scan for traffic at night, pilots should:",
    "choices": [
      "Stare directly at the object",
      "Look slightly off-center from the object, using peripheral vision",
      "Use only the display screen",
      "Close one eye"
    ],
    "answerIndex": 1,
    "explanation": "At night, the center of the eye is less sensitive, so off-center viewing uses the more sensitive rods in peripheral vision. Scanning in short movements also helps.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 9",
    "free": false
  },
  {
    "id": "OPS-025",
    "section": "operations",
    "topic": "Night illusions",
    "question": "Autokinesis is an illusion in which:",
    "choices": [
      "A stationary light appears to move when stared at in the dark",
      "The horizon appears tilted",
      "A runway appears longer than it is",
      "The aircraft appears closer than it is"
    ],
    "answerIndex": 0,
    "explanation": "Autokinesis occurs when a static light appears to move when stared at for several seconds in the dark. Shifting the gaze can reduce it.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 9",
    "free": false
  },
  {
    "id": "OPS-026",
    "section": "operations",
    "topic": "Airport operations",
    "question": "At an airport, the traffic pattern direction is usually:",
    "choices": [
      "Right turns, unless left turns are indicated",
      "Straight in only",
      "Determined by the remote pilot",
      "Left turns, unless right turns are indicated"
    ],
    "answerIndex": 3,
    "explanation": "Standard traffic patterns use left turns. Right-hand patterns are indicated in the Chart Supplement or by visual indicators.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 11",
    "free": false
  },
  {
    "id": "OPS-027",
    "section": "operations",
    "topic": "Airport operations",
    "question": "Runway numbers correspond to the runway's magnetic direction:",
    "choices": [
      "In true degrees",
      "Rounded to the nearest degree",
      "Rounded to the nearest 10 degrees",
      "In kilometers"
    ],
    "answerIndex": 2,
    "explanation": "Runway numbers are the magnetic direction of the runway rounded to the nearest 10 degrees, with the last digit dropped. Runway 27 points roughly 270 degrees magnetic.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 11",
    "free": false
  },
  {
    "id": "OPS-028",
    "section": "operations",
    "topic": "Airport operations",
    "question": "A windsock indicates:",
    "choices": [
      "The runway heading",
      "Wind direction, with the sock pointing downwind, and an estimate of wind speed",
      "The traffic pattern direction",
      "The ceiling height"
    ],
    "answerIndex": 1,
    "explanation": "The windsock points away from the wind, so the wind blows into its large end. The more the sock extends, the stronger the wind.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 11; FAA-CT-8080-2H, Figure 50",
    "free": false
  },
  {
    "id": "OPS-029",
    "section": "operations",
    "topic": "Airport operations",
    "question": "Pilots operating near an airport should be especially alert for:",
    "choices": [
      "Manned aircraft taking off, landing, and flying in the traffic pattern",
      "Only ground vehicles",
      "Only birds",
      "Only other drones"
    ],
    "answerIndex": 0,
    "explanation": "Aircraft near airports fly at low altitudes in traffic patterns, on approach, and on departure. Remote pilots must not interfere with operations and traffic patterns at any airport, heliport, or seaplane base.",
    "citation": "14 CFR 107.43; Remote Pilot Study Guide FAA-G-8082-22, ch. 11",
    "free": false
  },
  {
    "id": "OPS-030",
    "section": "operations",
    "topic": "Airport operations",
    "question": "Aircraft in a traffic pattern typically fly the downwind leg:",
    "choices": [
      "Perpendicular to the runway",
      "Directly over the runway in the landing direction",
      "Away from the airport",
      "Parallel to the runway, in the opposite direction of landing"
    ],
    "answerIndex": 3,
    "explanation": "The downwind leg is flown parallel to the runway in the direction opposite to landing. The base leg is perpendicular, and the final approach is aligned with the runway.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 11",
    "free": false
  },
  {
    "id": "OPS-031",
    "section": "operations",
    "topic": "Maintenance",
    "question": "Who may perform maintenance on a small UAS operated under part 107 (other than Category 4)?",
    "choices": [
      "Only an FAA-certificated mechanic",
      "Only the manufacturer",
      "The owner, operator, or anyone the owner chooses, following the manufacturer's recommendations",
      "Only a repair station"
    ],
    "answerIndex": 2,
    "explanation": "Part 107 does not require certificated mechanics for small UAS maintenance, except for Category 4 aircraft with airworthiness certificates. Owners should follow the manufacturer's instructions.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 12",
    "free": false
  },
  {
    "id": "OPS-032",
    "section": "operations",
    "topic": "Maintenance",
    "question": "Keeping maintenance records for a small UAS is:",
    "choices": [
      "Required by part 107 for all small UAS",
      "Recommended, to document inspections, repairs, and battery cycles",
      "Prohibited",
      "Required only for flights over people in Category 1"
    ],
    "answerIndex": 1,
    "explanation": "Part 107 does not require maintenance records for most small UAS, but keeping them is a recommended practice that helps track the condition of the aircraft. Category 4 aircraft have specific record requirements.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 12; 14 CFR 107.140(c)",
    "free": false
  },
  {
    "id": "OPS-033",
    "section": "operations",
    "topic": "Preflight inspection",
    "question": "A preflight inspection of a small UAS should include:",
    "choices": [
      "Checking propellers, batteries, control links, firmware, and the airframe for damage",
      "Only checking the camera",
      "Only checking the weather",
      "Only checking the registration"
    ],
    "answerIndex": 0,
    "explanation": "A preflight inspection checks the condition of the aircraft and its components, including propellers, motors, batteries, control links, software, and any payload, to confirm it is in a condition for safe operation.",
    "citation": "14 CFR 107.15; Remote Pilot Study Guide FAA-G-8082-22, ch. 12",
    "free": false
  },
  {
    "id": "OPS-034",
    "section": "operations",
    "topic": "Maintenance",
    "question": "A lithium polymer battery that is swollen or damaged should be:",
    "choices": [
      "Used until it fails",
      "Charged at a higher rate",
      "Punctured to release pressure",
      "Removed from service and handled according to the manufacturer's instructions"
    ],
    "answerIndex": 3,
    "explanation": "Swollen or damaged lithium batteries can catch fire. They should be removed from service and disposed of or handled as the manufacturer directs.",
    "citation": "Remote Pilot Study Guide FAA-G-8082-22, ch. 12",
    "free": false
  },
  {
    "id": "OPS-035",
    "section": "operations",
    "topic": "Night preflight",
    "question": "Before a night flight, the remote PIC should also check:",
    "choices": [
      "That the landing gear is retracted",
      "That the transponder is on",
      "That the anti-collision lighting works and is visible for at least 3 statute miles",
      "That ADS-B Out is transmitting"
    ],
    "answerIndex": 2,
    "explanation": "Night and civil twilight operations require lighted anti-collision lighting visible for at least 3 statute miles. Checking the lights is part of the preflight inspection for night operations.",
    "citation": "14 CFR 107.29; Remote Pilot ACS UA.V.F.K6",
    "free": false
  }
];
  if (typeof module !== "undefined" && module.exports) module.exports = questions;
  else root.P107_QUESTIONS = questions;
})(typeof window !== "undefined" ? window : globalThis);
