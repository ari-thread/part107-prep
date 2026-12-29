# Part 107 Field Prep question bank source. Each item: (section, topic, question, [correct, wrong, wrong, wrong], explanation, citation, free)
Q = []
def q(section, topic, question, choices, explanation, citation, free=False):
    Q.append(dict(section=section, topic=topic, question=question, choices=list(choices), explanation=explanation, citation=citation, free=free))

R = "regulations"
# ---------------- Regulations ----------------
q(R, "Small unmanned aircraft definition", "Under 14 CFR part 107, a small unmanned aircraft is an unmanned aircraft weighing:",
  ["Less than 55 pounds on takeoff, including everything on board or attached", "55 pounds or less on takeoff, not counting payload", "Less than 55 pounds empty, not counting batteries", "Less than 25 kilograms including the control station"],
  "Part 107 defines a small unmanned aircraft as one weighing less than 55 pounds on takeoff, including everything that is on board or otherwise attached to the aircraft. An aircraft that weighs 55 pounds or more is not a small unmanned aircraft.",
  "14 CFR 107.3", True)
q(R, "Applicability", "Which operation is NOT subject to 14 CFR part 107?",
  ["A recreational flight that meets all of the conditions of 49 U.S.C. 44809", "A real estate photographer flying for pay", "A roof inspection flown by a contractor", "A flight by a business to survey its own property"],
  "Part 107 does not apply to aircraft subject to 49 U.S.C. 44809, the exception for limited recreational operations. Flights for business or compensation fall under part 107.",
  "14 CFR 107.1(b)(2)")
q(R, "Remote PIC authority", "Who is directly responsible for, and the final authority as to, the operation of a small UAS?",
  ["The remote pilot in command", "The visual observer", "The owner of the aircraft", "The person who hired the operator"],
  "The remote pilot in command is directly responsible for and is the final authority as to the operation of the small unmanned aircraft system. A remote PIC must be designated before or during the flight.",
  "14 CFR 107.19(a)-(b)", True)
q(R, "Manipulating the controls", "A person who does not hold a remote pilot certificate may manipulate the flight controls of a small UAS under part 107 only if:",
  ["The person is under the direct supervision of a remote PIC who can immediately take direct control of the flight", "The person has passed the TRUST test", "The flight is below 100 feet AGL", "A visual observer is present"],
  "A person without a remote pilot certificate may manipulate the controls only when under the direct supervision of a remote PIC who has the ability to immediately take direct control of the flight of the small unmanned aircraft.",
  "14 CFR 107.12(a)(2)")
q(R, "Accident reporting", "A small unmanned aircraft strikes a parked car, and the repair will cost $900. When must the remote PIC report the event to the FAA?",
  ["No later than 10 calendar days after the operation", "Within 24 hours", "Within 30 days", "Only if the FAA asks for a report"],
  "A remote PIC must report to the FAA no later than 10 calendar days after an operation involving serious injury, loss of consciousness, or damage to property other than the small unmanned aircraft, unless the repair cost is $500 or less (or the fair market value is $500 or less in a total loss). A $900 repair exceeds $500, so it must be reported.",
  "14 CFR 107.9", True)
q(R, "Accident reporting", "A small UAS damages a fence. The repair cost is $400. Is a report to the FAA required under 107.9?",
  ["No, because the cost of repair does not exceed $500", "Yes, because any property damage must be reported", "Yes, within 10 days", "No, because fences are not property"],
  "Property damage does not have to be reported when the cost of repair, including materials and labor, does not exceed $500. A $400 repair falls under that threshold, so no report is required under 107.9.",
  "14 CFR 107.9(b)(1)")
q(R, "Accident reporting", "Which event must a remote PIC report to the FAA under 107.9?",
  ["An operation in which a person loses consciousness", "Damage limited to the small unmanned aircraft itself", "A minor cut that needs no treatment and causes no loss of consciousness", "A battery that swells after landing"],
  "Reporting is required for serious injury to any person or any loss of consciousness, and for qualifying damage to property other than the small unmanned aircraft. Damage only to the small unmanned aircraft itself is not a reporting trigger.",
  "14 CFR 107.9")
q(R, "Certificate possession", "Where must the remote pilot certificate be while the holder exercises its privileges?",
  ["In the person's physical possession and readily accessible", "At the remote pilot's home office", "On file with the aircraft owner", "Uploaded to the FAA DroneZone"],
  "A remote PIC, owner, or person manipulating the flight controls must have the remote pilot certificate with a small UAS rating and identification in that person's physical possession and readily accessible when exercising the privileges of the certificate.",
  "14 CFR 107.7(a)(1)", True)
q(R, "Certificate inspection", "Which of the following may request to inspect a remote pilot certificate?",
  ["Any Federal, State, or local law enforcement officer", "Any member of the public", "The property owner where the flight takes place", "An airport tenant"],
  "The certificate and identification must be presented on request from the Administrator, an authorized NTSB representative, any Federal, State, or local law enforcement officer, or an authorized TSA representative.",
  "14 CFR 107.7(a)(2)")
q(R, "Registration", "Which statement about registration is correct for operations under part 107?",
  ["All small unmanned aircraft flown under part 107 must be registered, including those weighing 0.55 lb or less", "Only aircraft weighing more than 55 lb must be registered", "Registration is optional for commercial flights", "Only aircraft flown at night must be registered"],
  "Part 107 requires compliance with the registration provisions of 91.203(a)(2). The registration exemption for aircraft weighing 0.55 pounds or less applies only to aircraft operated exclusively under 49 U.S.C. 44809, so aircraft flown under part 107 must be registered regardless of weight.",
  "14 CFR 107.13; 14 CFR 48.15")
q(R, "Safe operation", "When must the remote PIC check that the small UAS is in a condition for safe operation?",
  ["Prior to each flight", "Once per month", "Only after maintenance", "Only before the first flight of the day"],
  "No person may operate a small UAS unless it is in a condition for safe operation, and prior to each flight the remote PIC must check the system to determine whether it is in a condition for safe operation.",
  "14 CFR 107.15(a)")
q(R, "Safe operation", "During a flight, the remote pilot notices that a propeller is cracked. What does 107.15 require?",
  ["The flight may not continue if the pilot knows or has reason to know the aircraft is no longer in a condition for safe operation", "The flight may continue if it stays below 100 feet", "The flight may continue until the battery runs low", "Nothing, because the preflight check was already done"],
  "No person may continue flight of the small unmanned aircraft when he or she knows or has reason to know that the small unmanned aircraft system is no longer in a condition for safe operation.",
  "14 CFR 107.15(b)")
q(R, "Medical condition", "A visual observer has taken medication that makes them drowsy. Under 107.17, the observer:",
  ["May not act as a visual observer if they know or have reason to know the condition would interfere with safe operation", "May act as an observer because observers do not fly the aircraft", "May act as an observer if the remote PIC agrees", "May act as an observer below 200 feet"],
  "No person may manipulate the flight controls or act as remote PIC, visual observer, or direct participant if he or she knows or has reason to know of a physical or mental condition that would interfere with safe operation.",
  "14 CFR 107.17")
q(R, "In-flight emergency", "During an in-flight emergency requiring immediate action, the remote PIC:",
  ["May deviate from any rule of part 107 to the extent necessary to meet the emergency", "May not deviate from any rule", "Must request a waiver before deviating", "Must land only at a designated site"],
  "In an in-flight emergency requiring immediate action, the remote PIC may deviate from any rule of part 107 to the extent necessary to meet that emergency. A written report of the deviation must be sent to the Administrator upon request.",
  "14 CFR 107.21")
q(R, "In-flight emergency", "A remote PIC deviated from a part 107 rule during an emergency. A written report of the deviation must be sent:",
  ["Upon request of the Administrator", "Automatically within 10 days", "Only if someone was injured", "Within 24 hours to the local FSDO"],
  "Each remote PIC who deviates from a rule under the in-flight emergency provision must, upon request of the Administrator, send a written report of that deviation to the Administrator.",
  "14 CFR 107.21(b)")
q(R, "Hazardous operation", "Dropping an object from a small unmanned aircraft is prohibited when:",
  ["It creates an undue hazard to persons or property", "The object weighs more than 1 pound", "The flight is for compensation", "The aircraft is flying above 200 feet"],
  "No person may allow an object to be dropped from a small unmanned aircraft in a manner that creates an undue hazard to persons or property. Part 107 also prohibits operating in a careless or reckless manner so as to endanger the life or property of another.",
  "14 CFR 107.23")
q(R, "Moving vehicle", "When may a small UAS be operated from a moving land vehicle under part 107?",
  ["Only when the aircraft is flown over a sparsely populated area and is not transporting another person's property for compensation or hire", "Whenever the vehicle travels under 25 mph", "Only in Class G airspace near an airport", "Never, under any circumstances"],
  "Operating from a moving land or water-borne vehicle is allowed only if the small unmanned aircraft is flown over a sparsely populated area and is not transporting another person's property for compensation or hire. Operating from a moving aircraft is not allowed.",
  "14 CFR 107.25")
q(R, "Moving vehicle", "May a remote pilot operate a small UAS from a moving aircraft?",
  ["No, part 107 prohibits operating a small UAS from a moving aircraft", "Yes, if the aircraft is flying below 400 feet", "Yes, with a visual observer on board", "Yes, in uncontrolled airspace"],
  "No person may operate a small unmanned aircraft system from a moving aircraft. The limited allowance for moving platforms applies only to moving land or water-borne vehicles under specific conditions.",
  "14 CFR 107.25(a)")
q(R, "Alcohol or drugs", "How long after consuming any alcoholic beverage must a remote pilot wait before acting as a crewmember?",
  ["8 hours", "4 hours", "12 hours", "24 hours"],
  "Part 107 applies the provisions of 91.17 to the remote PIC, the person manipulating the controls, and the visual observer. Under 91.17, no person may act as a crewmember within 8 hours after the consumption of any alcoholic beverage.",
  "14 CFR 107.27; 14 CFR 91.17(a)(1)", True)
q(R, "Alcohol or drugs", "What blood alcohol concentration prohibits a person from acting as a remote PIC, even if 8 hours have passed since drinking?",
  ["0.04 percent or greater", "0.08 percent or greater", "0.02 percent or greater", "0.10 percent or greater"],
  "Under 91.17, which applies through 107.27, no person may act as a crewmember while having an alcohol concentration of 0.04 or greater in a blood or breath specimen, or while under the influence of alcohol.",
  "14 CFR 91.17(a)(4)")
q(R, "Alcohol or drugs", "Refusing to submit to an alcohol test requested by a law enforcement officer is grounds for:",
  ["Denial of a remote pilot certificate application for up to 1 year, or suspension or revocation of the certificate", "A fine only, with no effect on the certificate", "A 14-day waiting period before the next flight", "Nothing, because remote pilots are not crewmembers"],
  "Refusing to submit to an alcohol test when requested by a law enforcement officer, or refusing to furnish test results requested by the Administrator, is grounds for denial of an application for up to 1 year after the refusal, or suspension or revocation of a remote pilot certificate.",
  "14 CFR 107.59")
q(R, "Night operations", "To fly a small UAS at night, the remote PIC must have:",
  ["Completed an initial knowledge test or training, as applicable, under 107.65 after April 6, 2021", "A waiver issued before April 21, 2021", "A part 61 pilot certificate", "Completed a night flight course with a CFI"],
  "Night operations require that the remote PIC has completed an initial knowledge test or training, as applicable, under 107.65 after April 6, 2021, and that the aircraft has the required anti-collision lighting.",
  "14 CFR 107.29(a)(1)", True)
q(R, "Night operations", "What anti-collision lighting is required for flight at night or during civil twilight?",
  ["Lighted anti-collision lighting visible for at least 3 statute miles with a flash rate sufficient to avoid a collision", "Steady navigation lights visible for 1 statute mile", "Any light visible from the control station", "Strobe lights visible for 5 nautical miles"],
  "The small unmanned aircraft must have lighted anti-collision lighting visible for at least 3 statute miles that has a flash rate sufficient to avoid a collision. The remote PIC may reduce the intensity of, but may not extinguish, the lighting if operating conditions make that safer.",
  "14 CFR 107.29(a)(2), (b)")
q(R, "Night operations", "May the remote PIC turn off the anti-collision lights during a night flight if they are distracting?",
  ["No, the intensity may be reduced but the lights may not be extinguished", "Yes, if the aircraft stays below 100 feet", "Yes, at any time", "Yes, if a visual observer is used"],
  "The remote PIC may reduce the intensity of, but may not extinguish, the anti-collision lighting if he or she determines that, because of operating conditions, it would be in the interest of safety to do so.",
  "14 CFR 107.29(a)(2)")
q(R, "Civil twilight", "Outside Alaska, civil twilight for part 107 purposes is:",
  ["The 30 minutes before official sunrise and the 30 minutes after official sunset", "The hour before sunrise and the hour after sunset", "The time between sunset and sunrise", "The 15 minutes after sunset only"],
  "Except for Alaska, civil twilight begins 30 minutes before official sunrise and ends at official sunrise, and begins at official sunset and ends 30 minutes after official sunset. In Alaska, civil twilight is as defined in the Air Almanac.",
  "14 CFR 107.29(c)")
q(R, "Civil twilight", "A remote pilot wants to fly during evening civil twilight. What is required?",
  ["Lighted anti-collision lighting visible for at least 3 statute miles", "A night waiver from the FAA", "No special equipment, because civil twilight counts as daylight", "A visual observer with night vision goggles"],
  "No person may operate a small UAS during periods of civil twilight unless the aircraft has lighted anti-collision lighting visible for at least 3 statute miles with a flash rate sufficient to avoid a collision.",
  "14 CFR 107.29(b)")
q(R, "Visual line of sight", "Visual line of sight must be maintained with vision that is:",
  ["Unaided by any device other than corrective lenses", "Aided by binoculars if needed", "Aided by a first-person view camera", "Aided by a zoom lens"],
  "The remote PIC, the visual observer (if used), and the person manipulating the controls must be able to see the unmanned aircraft throughout the entire flight with vision unaided by any device other than corrective lenses.",
  "14 CFR 107.31(a)")
q(R, "Visual line of sight", "Which is NOT one of the purposes of maintaining visual line of sight listed in 107.31?",
  ["To record video of the flight path", "To know the unmanned aircraft's location", "To determine the aircraft's attitude, altitude, and direction of flight", "To observe the airspace for other air traffic or hazards"],
  "VLOS must allow the crew to know the aircraft's location; determine its attitude, altitude, and direction of flight; observe the airspace for other air traffic or hazards; and determine that the aircraft does not endanger the life or property of another.",
  "14 CFR 107.31(a)")
q(R, "Visual observer", "If a visual observer is used, who must maintain effective communication with each other at all times?",
  ["The remote PIC, the person manipulating the flight controls, and the visual observer", "Only the remote PIC and the visual observer", "Only the visual observer and ATC", "Only the person manipulating the controls and ATC"],
  "When a visual observer is used, the remote PIC, the person manipulating the flight controls, and the visual observer must maintain effective communication with each other at all times.",
  "14 CFR 107.33(a)")
q(R, "Multiple aircraft", "May one remote pilot act as remote PIC of two small unmanned aircraft at the same time?",
  ["No, unless operating under a waiver of 107.35", "Yes, if both stay below 400 feet", "Yes, if a visual observer watches one of them", "Yes, if both are under 0.55 lb"],
  "A person may not manipulate flight controls or act as remote PIC or visual observer in the operation of more than one unmanned aircraft at the same time. Section 107.35 is on the list of regulations subject to waiver.",
  "14 CFR 107.35; 14 CFR 107.205(e)")
q(R, "Hazardous material", "May a small unmanned aircraft carry hazardous material under part 107?",
  ["No, a small unmanned aircraft may not carry hazardous material", "Yes, if it weighs less than 5 pounds", "Yes, with a visual observer", "Yes, below 200 feet AGL"],
  "A small unmanned aircraft may not carry hazardous material. For this section, hazardous material is defined in 49 CFR 171.8.",
  "14 CFR 107.36")
q(R, "Right of way", "Which aircraft must yield the right of way?",
  ["The small unmanned aircraft must yield to all aircraft, airborne vehicles, and launch and reentry vehicles", "Manned aircraft must yield to small unmanned aircraft below 400 feet", "The aircraft on the left yields", "Whichever aircraft is lower yields"],
  "Each small unmanned aircraft must yield the right of way to all aircraft, airborne vehicles, and launch and reentry vehicles. Yielding means giving way and not passing over, under, or ahead of the other aircraft unless well clear.",
  "14 CFR 107.37(a)")
q(R, "Controlled airspace", "Prior authorization from ATC is required to operate a small unmanned aircraft in:",
  ["Class B, Class C, or Class D airspace, or within the lateral boundaries of the surface area of Class E airspace designated for an airport", "Class G airspace only", "Any airspace above 200 feet AGL", "All airspace, including Class G"],
  "No person may operate a small unmanned aircraft in Class B, Class C, or Class D airspace or within the lateral boundaries of the surface area of Class E airspace designated for an airport unless that person has prior authorization from ATC.",
  "14 CFR 107.41", True)
q(R, "Airports", "When operating near an airport without a control tower, the remote pilot must:",
  ["Not operate in a manner that interferes with operations and traffic patterns at the airport", "Get ATC authorization, because all airports have controlled airspace", "Stay at least 5 miles away", "Contact the airport manager by radio before every flight"],
  "No person may operate a small unmanned aircraft in a manner that interferes with operations and traffic patterns at any airport, heliport, or seaplane base. Many non-towered airports are in Class G airspace, where no ATC authorization is required, but the no-interference rule still applies.",
  "14 CFR 107.43")
q(R, "Prohibited or restricted areas", "Operating a small unmanned aircraft in a restricted area requires:",
  ["Permission from the using or controlling agency, as appropriate", "No permission if below 400 feet", "Only a LAANC authorization", "Permission from the nearest airport manager"],
  "No person may operate a small unmanned aircraft in prohibited or restricted areas unless that person has permission from the using or controlling agency, as appropriate.",
  "14 CFR 107.45")
q(R, "Preflight", "Which is NOT one of the items the remote PIC must assess about the operating environment before flight under 107.49?",
  ["The resale value of the aircraft", "Local weather conditions", "Local airspace and any flight restrictions", "The location of persons and property on the surface"],
  "The preflight assessment of the operating environment must include local weather conditions; local airspace and any flight restrictions; the location of persons and property on the surface; and other ground hazards.",
  "14 CFR 107.49(a)")
q(R, "Preflight", "Before flight, the remote PIC must ensure that all persons directly participating in the operation are informed about:",
  ["Operating conditions, emergency procedures, contingency procedures, roles and responsibilities, and potential hazards", "Only the flight schedule", "Only the battery status", "The client's payment terms"],
  "Prior to flight, the remote PIC must ensure that all persons directly participating in the operation are informed about the operating conditions, emergency procedures, contingency procedures, roles and responsibilities, and potential hazards.",
  "14 CFR 107.49(b)")
q(R, "Operating limitations", "What is the maximum groundspeed for a small unmanned aircraft under part 107?",
  ["87 knots (100 mph)", "100 knots (115 mph)", "60 knots (69 mph)", "45 knots (52 mph)"],
  "The groundspeed of the small unmanned aircraft may not exceed 87 knots (100 miles per hour).",
  "14 CFR 107.51(a)", True)
q(R, "Operating limitations", "A small unmanned aircraft may fly higher than 400 feet AGL only if it:",
  ["Is flown within a 400-foot radius of a structure and stays no higher than 400 feet above the structure's immediate uppermost limit", "Is flown in Class G airspace", "Has anti-collision lights", "Is flown by a part 61 pilot"],
  "The aircraft cannot be higher than 400 feet AGL unless it is flown within a 400-foot radius of a structure and does not fly higher than 400 feet above the structure's immediate uppermost limit.",
  "14 CFR 107.51(b)")
q(R, "Operating limitations", "A remote pilot inspects a tower whose top is 300 feet AGL. Staying within 400 feet of the tower, what is the highest altitude allowed?",
  ["700 feet AGL", "400 feet AGL", "300 feet AGL", "800 feet AGL"],
  "Within a 400-foot radius of a structure, the aircraft may fly up to 400 feet above the structure's immediate uppermost limit. The top is 300 feet AGL, so the maximum is 300 + 400 = 700 feet AGL.",
  "14 CFR 107.51(b)")
q(R, "Operating limitations", "What is the minimum flight visibility, observed from the control station, for small UAS operations?",
  ["3 statute miles", "1 statute mile", "5 statute miles", "2 nautical miles"],
  "The minimum flight visibility, as observed from the location of the control station, must be no less than 3 statute miles.",
  "14 CFR 107.51(c)")
q(R, "Operating limitations", "What is the minimum distance a small unmanned aircraft must remain from clouds?",
  ["500 feet below and 2,000 feet horizontally", "1,000 feet below and 1 statute mile horizontally", "500 feet above and 2,000 feet horizontally", "1,000 feet below and 2,000 feet horizontally"],
  "The minimum distance of the small unmanned aircraft from clouds must be no less than 500 feet below the cloud and 2,000 feet horizontally from the cloud.",
  "14 CFR 107.51(d)")
q(R, "Transponder and ADS-B", "Unless otherwise authorized by the Administrator, a small UAS operated under part 107:",
  ["May not operate with a transponder on, or with ADS-B Out in transmit mode", "Must operate with a transponder on in Class B airspace", "Must transmit ADS-B Out at all times", "Must use ADS-B Out to meet Remote ID"],
  "Unless otherwise authorized, no person may operate a small UAS under part 107 with a transponder on or with ADS-B Out equipment in transmit mode. ADS-B Out also cannot be used to comply with Remote ID.",
  "14 CFR 107.52; 14 CFR 107.53; 14 CFR 89.125")
q(R, "Eligibility", "What is the minimum age to be eligible for a remote pilot certificate with a small UAS rating?",
  ["16 years", "14 years", "18 years", "17 years"],
  "To be eligible for a remote pilot certificate, a person must be at least 16 years of age. The FAA testing matrix lists a minimum age of 14 to take the UAG knowledge test, but the certificate itself requires age 16.",
  "14 CFR 107.61(a); FAA Airman Knowledge Testing Matrix")
q(R, "Eligibility", "Besides age, which requirement applies to remote pilot certificate applicants?",
  ["Being able to read, speak, write, and understand the English language", "Holding a driver's license", "Passing a flight skills test", "Holding a medical certificate"],
  "An applicant must be able to read, speak, write, and understand English. If unable to meet one of these requirements for medical reasons, the FAA may place operating limitations on the certificate. No medical certificate or flight test is required.",
  "14 CFR 107.61(b)")
q(R, "Temporary certificate", "A temporary remote pilot certificate is issued for up to:",
  ["120 calendar days", "60 days", "30 days", "1 year"],
  "A temporary remote pilot certificate with a small UAS rating is issued for up to 120 calendar days, at which time a permanent certificate will be issued to a person the Administrator finds qualified.",
  "14 CFR 107.64(a)")
q(R, "Retesting", "An applicant who fails the UAG knowledge test may reapply for the test:",
  ["After 14 calendar days", "After 30 days", "The next day", "After receiving an instructor endorsement"],
  "An applicant who fails a knowledge test may not reapply for the test for 14 calendar days after failing. No instructor endorsement is required to retest for the UAG test.",
  "14 CFR 107.71; FAA Airman Knowledge Testing Matrix")
q(R, "Change of address", "After changing permanent mailing address, a remote pilot may not exercise certificate privileges after how many days unless the FAA has been notified?",
  ["30 days", "10 days", "60 days", "90 days"],
  "The holder of a remote pilot certificate who changes permanent mailing address may not, after 30 days from that date, exercise the privileges of the certificate unless the holder has notified the FAA of the change.",
  "14 CFR 107.77(c)")
q(R, "Waivers", "Which regulation is NOT listed as subject to waiver under 107.205?",
  ["107.36, carriage of hazardous material", "107.31, visual line of sight", "107.51, operating limitations", "107.35, operation of multiple small unmanned aircraft"],
  "The waivable regulations are 107.25, 107.29(a)(2) and (b), 107.31, 107.33, 107.35, 107.37(a), 107.39, 107.41, 107.51, and 107.145. The hazardous material prohibition in 107.36 is not on the list.",
  "14 CFR 107.205")
q(R, "Waivers", "A certificate of waiver may allow deviation from the visual line of sight rule, except that no such waiver will be issued to allow:",
  ["The carriage of property of another by aircraft for compensation or hire", "Flights in Class G airspace", "Flights below 100 feet", "Flights by part 61 pilots"],
  "Section 107.31 may be waived, but no waiver of that provision will be issued to allow the carriage of property of another by aircraft for compensation or hire. The same limit applies to waivers of 107.25.",
  "14 CFR 107.205(c)")
q(R, "Knowledge test", "How many questions are on the Unmanned Aircraft General - Small (UAG) knowledge test, and what score is needed to pass?",
  ["60 questions, 70 percent", "60 questions, 80 percent", "50 questions, 70 percent", "100 questions, 75 percent"],
  "The FAA Airman Knowledge Testing Matrix lists the UAG test as 60 questions with 2.0 hours allotted and a passing score of 70.",
  "FAA Airman Knowledge Testing Matrix (revised 9/25/26)")
q(R, "Knowledge test", "How much time is allotted for the UAG knowledge test?",
  ["2.0 hours", "1.5 hours", "2.5 hours", "3.0 hours"],
  "The FAA Airman Knowledge Testing Matrix allots 2.0 hours for the UAG test.",
  "FAA Airman Knowledge Testing Matrix (revised 9/25/26)")
