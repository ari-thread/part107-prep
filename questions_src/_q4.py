W = "weather"
q(W, "METAR", "A METAR is:",
  ["An hourly surface aviation weather observation", "A forecast for an airport", "A pilot weather report", "A forecast of winds aloft"],
  "METARs are hourly surface aviation weather observations. A special report, SPECI, is issued when conditions change significantly between hourly reports.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a", True)
q(W, "METAR time", "In the METAR entry '121755Z', the '1755Z' means:",
  ["17:55 Coordinated Universal Time (UTC) on the 12th day of the month", "5:55 p.m. local time", "The 17th day at 55 minutes past noon", "Wind from 175 degrees at 55 knots"],
  "METAR date-time groups are given as the day of the month followed by the time in UTC, indicated by 'Z'. '121755Z' means the 12th day of the month at 17:55 UTC.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "METAR wind", "In a METAR, '27010KT' means the wind is:",
  ["From 270 degrees true at 10 knots", "From 270 degrees magnetic at 10 mph", "Toward 270 degrees at 10 knots", "From 010 degrees at 270 knots"],
  "Wind is reported as a three-digit true direction followed by a two- or three-digit speed and 'KT' for knots. '27010KT' means wind from 270 degrees true at 10 knots.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a", True)
q(W, "METAR wind", "In a METAR, '18015G25KT' indicates:",
  ["Wind from 180 degrees at 15 knots, gusting to 25 knots", "Wind from 180 degrees at 25 knots, gusting to 15 knots", "Wind variable between 180 and 15 degrees", "Wind from 015 degrees at 180 knots"],
  "A 'G' followed by a number indicates gusts. '18015G25KT' means wind from 180 degrees at 15 knots with gusts to 25 knots.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "METAR wind", "The METAR wind entry 'VRB03KT' means:",
  ["Wind direction is variable at 3 knots", "Wind is from 3 degrees at variable speed", "Wind is very rough at 3 knots", "Visibility is 3 miles"],
  "'VRB' indicates that the wind direction is variable, usually for light winds. 'VRB03KT' means variable direction at 3 knots.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "METAR visibility", "In a METAR, visibility is reported in:",
  ["Statute miles", "Nautical miles", "Kilometers", "Feet"],
  "Visibility in a METAR is reported in statute miles, for example '10SM' for 10 statute miles. 'M' before a value means 'less than', as in 'M1/4SM'.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "METAR weather", "In a METAR, '-RA BR' means:",
  ["Light rain and mist", "Heavy rain and fog", "Freezing rain and haze", "Rain showers and smoke"],
  "A minus sign indicates light intensity, 'RA' is rain, and 'BR' is mist. A plus sign indicates heavy intensity.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "METAR weather", "In METAR codes, 'FG' means fog, which is reported when visibility is:",
  ["Less than 5/8 statute mile", "Less than 3 statute miles", "Less than 7 statute miles", "Less than 1/4 statute mile"],
  "Fog (FG) is reported when visibility is less than 5/8 statute mile. Mist (BR) is reported when visibility is 5/8 statute mile up to 7 statute miles.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "METAR sky", "In a METAR, 'BKN025' means:",
  ["Broken clouds at 2,500 feet AGL", "Broken clouds at 250 feet AGL", "Broken clouds at 25,000 feet MSL", "A ceiling of 2,500 feet MSL"],
  "Sky cover is reported with a coverage abbreviation and a three-digit height in hundreds of feet AGL. 'BKN025' means broken clouds with bases at 2,500 feet above ground level.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a", True)
q(W, "Ceiling", "The ceiling is the height above the earth's surface of the lowest layer of clouds reported as:",
  ["Broken, overcast, or obscuration, and not classified as thin or partial", "Few or scattered", "Any cloud layer", "Scattered or broken"],
  "Ceiling means the height above the earth's surface of the lowest layer of clouds or obscuring phenomena reported as broken, overcast, or obscuration, and not classified as thin or partial.",
  "14 CFR 1.1")
q(W, "METAR sky", "Which sky cover report can constitute a ceiling?",
  ["OVC010", "SCT010", "FEW010", "CLR"],
  "Overcast (OVC) and broken (BKN) layers are ceilings. Few (FEW) and scattered (SCT) layers are not ceilings.",
  "14 CFR 1.1; Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "METAR temperature", "In a METAR, '18/12' means:",
  ["Temperature 18°C, dew point 12°C", "Temperature 18°F, dew point 12°F", "Wind 18 knots gusting 12", "Visibility 18 miles, ceiling 1,200 feet"],
  "Temperature and dew point are reported in degrees Celsius, separated by a slash. '18/12' means a temperature of 18°C and a dew point of 12°C. An 'M' prefix indicates below zero.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "METAR altimeter", "In a METAR, 'A2992' means the altimeter setting is:",
  ["29.92 inches of mercury", "299.2 millibars", "2,992 feet", "29.92 knots"],
  "The altimeter setting is reported with an 'A' followed by four digits in inches of mercury. 'A2992' means 29.92 inHg.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "TAF", "A Terminal Aerodrome Forecast (TAF) is:",
  ["A forecast of expected weather conditions within 5 statute miles of an airport, usually valid for 24 or 30 hours", "An observation of current conditions", "A report from a pilot in flight", "A forecast for an entire state"],
  "A TAF is a concise statement of expected meteorological conditions within a 5 statute mile radius of an airport, usually valid for a 24-hour or 30-hour period.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a", True)
q(W, "TAF", "In a TAF, 'FM1500' indicates:",
  ["A rapid change in conditions beginning at 15:00 UTC", "Fog and mist at 1500 feet", "A forecast issued at 1500", "Wind from 150 degrees"],
  "'FM' (from) indicates a rapid change, usually within an hour, to a new set of prevailing conditions beginning at the time given in UTC.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "TAF", "In a TAF, 'TEMPO' indicates:",
  ["Temporary fluctuations expected to last less than one hour at a time and, in total, less than half the period", "A permanent change in conditions", "A gradual change over the whole period", "The forecast is temporary and will be replaced"],
  "'TEMPO' describes temporary fluctuations in forecast conditions that are expected to last less than one hour in each instance and, in aggregate, cover less than half of the indicated period.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "TAF", "In a TAF, 'PROB30' means:",
  ["A 30 percent probability of the conditions occurring", "A 30 percent chance the forecast is wrong", "Conditions lasting 30 minutes", "Visibility of 30 miles"],
  "'PROB30' or 'PROB40' indicates the probability, in percent, of thunderstorms or precipitation events occurring, along with associated conditions.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "PIREP", "A pilot weather report (PIREP) is:",
  ["A report of actual weather conditions encountered by an aircraft in flight", "A forecast issued by a control tower", "A satellite image", "A ground observation"],
  "PIREPs are reports of weather conditions encountered by aircraft in flight, such as turbulence, icing, cloud tops, and visibility.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "Weather briefings", "Which source provides official weather briefings and flight planning information for pilots?",
  ["Flight Service", "The aircraft manufacturer", "The local airport restaurant", "The Remote ID broadcast"],
  "Flight Service provides weather briefings and flight planning services to pilots, including remote pilots.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "Convective SIGMET", "A convective SIGMET (WST) is issued for:",
  ["Severe thunderstorms, embedded thunderstorms, lines of thunderstorms, or thunderstorms covering a large area", "Light turbulence only", "Clear skies", "Light rain showers"],
  "Convective SIGMETs are issued for severe thunderstorms with surface winds of 50 knots or more, hail 3/4 inch or larger, or tornadoes; embedded thunderstorms; lines of thunderstorms; and thunderstorms affecting 40 percent or more of an area of at least 3,000 square miles.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3a")
q(W, "Density altitude", "Density altitude is:",
  ["Pressure altitude corrected for nonstandard temperature", "The height above ground level", "The altitude shown on a GPS", "The altitude of the cloud base"],
  "Density altitude is pressure altitude corrected for nonstandard temperature. High density altitude reduces aircraft performance.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Density altitude", "Which conditions produce high density altitude?",
  ["High elevations, low atmospheric pressure, high temperatures, and high humidity", "Low elevations, high pressure, low temperatures, and low humidity", "High pressure and low temperature", "Low humidity and cold air"],
  "High elevations, low atmospheric pressure, high temperatures, high humidity, or a combination of these result in high density altitude. The opposite conditions produce low density altitude.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b", True)
q(W, "Density altitude", "How does high density altitude affect small UAS performance?",
  ["It reduces performance, because propellers and motors produce less thrust in thinner air", "It improves performance", "It has no effect", "It increases battery capacity"],
  "In high density altitude conditions, the air is less dense, so propellers produce less thrust and performance is reduced. Climb rate, lift, and maneuverability can suffer.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Humidity", "Why does moist air reduce performance compared with dry air?",
  ["Water vapor is lighter than air, so moist air is less dense", "Water vapor is heavier than air, so moist air is denser", "Moisture cools the motors", "Moisture increases air pressure"],
  "Water vapor is lighter than air, so moist air is lighter than dry air. As the water content of the air increases, the air becomes less dense, which reduces performance.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Stability", "Stable air is associated with:",
  ["Stratiform clouds, smooth air, poor visibility, and steady precipitation", "Cumuliform clouds, turbulence, and good visibility", "Thunderstorms and gusty winds", "Clear air turbulence only"],
  "Stable air tends to produce stratiform clouds and fog, smooth air, poor visibility, and steady precipitation. Unstable air produces cumuliform clouds, turbulence, good visibility, and showery precipitation.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Thunderstorms", "Thunderstorms require which conditions to form?",
  ["Sufficient water vapor, an unstable lapse rate, and an initial upward boost (lift)", "Stable air and low humidity", "Cold, dry air and high pressure", "A temperature inversion"],
  "Thunderstorm formation requires sufficient water vapor, an unstable lapse rate, and an initial upward boost (lift) to start the process.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Thunderstorms", "The mature stage of a thunderstorm is characterized by:",
  ["Precipitation reaching the surface, with both updrafts and downdrafts", "Updrafts only", "Downdrafts only", "Dissipation of all clouds"],
  "The cumulus stage has updrafts. The mature stage begins when precipitation reaches the surface and has both updrafts and downdrafts. The dissipating stage is dominated by downdrafts.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Wind shear", "Wind shear is:",
  ["A sudden change in wind speed or direction over a short distance", "A steady wind from one direction", "A decrease in air density", "A type of cloud"],
  "Wind shear is a sudden, drastic change in wind speed and/or direction over a short distance. It can occur at any altitude and can be hazardous to small UAS.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Fog", "Radiation fog usually forms:",
  ["On clear, calm nights when the ground cools and cools the air above it to the dew point", "When warm, moist air moves over a cold surface", "On windy afternoons", "Only over mountains"],
  "Radiation fog forms on clear, calm nights when the ground radiates heat and cools the air near the surface to its dew point. Advection fog forms when warm, moist air moves over a cooler surface.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Fog", "Advection fog is most likely to form when:",
  ["Warm, moist air moves over a cooler surface", "The ground cools on a calm, clear night", "Cold air moves over warm water", "Air rises up a mountain slope"],
  "Advection fog forms when warm, moist air moves over a cooler surface, and unlike radiation fog it needs wind. Upslope fog forms when moist, stable air is forced up sloping terrain.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Icing", "Structural icing on a small unmanned aircraft is most likely when:",
  ["Visible moisture is present and the temperature is at or below freezing", "The air is dry and warm", "The temperature is well above freezing", "The sky is clear"],
  "Structural icing requires visible moisture, such as clouds or rain, and aircraft surfaces at or below freezing. Ice adds weight and disrupts airflow over propellers, reducing performance.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Temperature inversion", "A temperature inversion, where temperature increases with altitude, is associated with:",
  ["Stable air and poor visibility from trapped smoke, dust, and moisture", "Unstable air and good visibility", "Strong thunderstorms", "High density altitude"],
  "A temperature inversion is a stable condition in which temperature increases with altitude. Inversions can trap smoke, dust, and moisture near the surface, reducing visibility.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
q(W, "Obstructions", "Wind flowing over or around buildings and terrain can create:",
  ["Turbulence on the downwind side", "Smooth air on the downwind side", "Higher air density", "Lower density altitude"],
  "Obstructions such as buildings and terrain disturb wind flow and can create turbulence, especially on the downwind (leeward) side. Remote pilots should plan for this near structures.",
  "Remote Pilot Study Guide FAA-G-8082-22, ch. 3b")
