/* METAR and TAF decoder. Runs entirely in the browser; nothing is sent anywhere. */
(function () {
  "use strict";
  var WX = {
    DZ: "drizzle", RA: "rain", SN: "snow", SG: "snow grains", IC: "ice crystals", PL: "ice pellets", GR: "hail", GS: "small hail or snow pellets",
    UP: "unknown precipitation", BR: "mist", FG: "fog", FU: "smoke", VA: "volcanic ash", DU: "widespread dust", SA: "sand", HZ: "haze",
    PY: "spray", PO: "dust or sand whirls", SQ: "squalls", FC: "funnel cloud", SS: "sandstorm", DS: "duststorm"
  };
  var DESC = { MI: "shallow", PR: "partial", BC: "patches of", DR: "low drifting", BL: "blowing", SH: "showers of", TS: "thunderstorm", FZ: "freezing" };
  var CLOUD = { FEW: "few clouds", SCT: "scattered clouds", BKN: "broken clouds", OVC: "overcast", VV: "vertical visibility (indefinite ceiling)" };
  var COVER_OKTAS = { FEW: "1 to 2 oktas", SCT: "3 to 4 oktas", BKN: "5 to 7 oktas", OVC: "8 oktas" };

  function num(n) { return Number(n).toLocaleString("en-US"); }
  function pad(n) { return ("000" + n).slice(-3); }

  function wind(tok) {
    var m = /^(\d{3}|VRB)(\d{2,3})(?:G(\d{2,3}))?(KT|MPS|KMH)$/.exec(tok);
    if (!m) return null;
    var unit = { KT: "knots", MPS: "meters per second", KMH: "km/h" }[m[4]];
    var dir = m[1] === "VRB" ? "variable direction" : "from " + m[1] + "° true";
    var s = "Wind " + dir + " at " + parseInt(m[2], 10) + " " + unit;
    if (parseInt(m[2], 10) === 0 && m[1] === "000") s = "Calm wind";
    if (m[3]) s += ", gusting to " + parseInt(m[3], 10) + " " + unit;
    return s;
  }
  function variableWind(tok) {
    var m = /^(\d{3})V(\d{3})$/.exec(tok);
    return m ? "Wind direction varies between " + m[1] + "° and " + m[2] + "°" : null;
  }
  function visSM(tok) {
    var m = /^(M|P)?(\d+)? ?(?:(\d)\/(\d))?SM$/.exec(tok);
    if (!m || (!m[2] && !m[3])) return null;
    var v = (m[2] ? m[2] + " " : "") + (m[3] ? m[3] + "/" + m[4] + " " : "");
    v = v.trim();
    var prefix = m[1] === "M" ? "less than " : m[1] === "P" ? "greater than " : "";
    return "Visibility " + prefix + v + " statute miles";
  }
  function visM(tok) {
    if (/^\d{4}$/.test(tok)) {
      if (tok === "9999") return "Visibility 10 km or more";
      if (tok === "0000") return "Visibility less than 50 m";
      return "Visibility " + num(parseInt(tok, 10)) + " meters";
    }
    return null;
  }
  function weather(tok) {
    var m = /^(-|\+|VC)?(MI|PR|BC|DR|BL|SH|TS|FZ)?((?:DZ|RA|SN|SG|IC|PL|GR|GS|UP|BR|FG|FU|VA|DU|SA|HZ|PY|PO|SQ|FC|SS|DS|NSW)+)$/.exec(tok);
    if (!m) return null;
    var rest = m[3], parts = [];
    while (rest.length) {
      var code = rest.slice(0, 2);
      if (!WX[code] && code !== "NS") return null;
      parts.push(code === "NS" ? "no significant weather" : WX[code]);
      rest = rest.slice(code === "NS" ? 3 : 2);
    }
    var intensity = m[1] === "-" ? "light " : m[1] === "+" ? "heavy " : "";
    var vicinity = m[1] === "VC" ? " in the vicinity" : "";
    var desc = m[2] ? DESC[m[2]] + " " : "";
    var text = intensity + desc + parts.join(" and ") + vicinity;
    var precip = /DZ|RA|SN|SG|PL|GR|GS|UP/.test(m[3]);
    if (!intensity && !m[2] && m[1] !== "VC" && precip) text = "moderate " + text;
    if (/BR$/.test(m[3])) text += " (mist: visibility 5/8 SM up to 7 SM)";
    if (/FG$/.test(m[3]) && m[2] !== "MI" && m[2] !== "BC" && m[2] !== "PR") text += " (fog: visibility below 5/8 SM)";
    return text.charAt(0).toUpperCase() + text.slice(1);
  }
  function sky(tok) {
    if (/^(SKC|CLR|NSC|NCD)$/.test(tok)) return { text: { SKC: "Sky clear", CLR: "Clear below 12,000 ft (automated station)", NSC: "No significant cloud", NCD: "No cloud detected" }[tok], ceiling: false };
    var m = /^(FEW|SCT|BKN|OVC|VV)(\d{3}|\/{3})(CB|TCU)?$/.exec(tok);
    if (!m) return null;
    var h = m[2] === "///" ? "unknown height" : num(parseInt(m[2], 10) * 100) + " ft AGL";
    var t = CLOUD[m[1]] + " at " + h;
    if (COVER_OKTAS[m[1]]) t += " (" + COVER_OKTAS[m[1]] + ")";
    if (m[3]) t += m[3] === "CB" ? ", cumulonimbus" : ", towering cumulus";
    var ceiling = m[1] === "BKN" || m[1] === "OVC" || m[1] === "VV";
    t = t.charAt(0).toUpperCase() + t.slice(1);
    return { text: t + (ceiling ? "; this layer is a ceiling" : "; not a ceiling"), ceiling: ceiling, height: m[2] === "///" ? null : parseInt(m[2], 10) * 100, cover: m[1] };
  }
  function temp(tok) {
    var m = /^(M?\d{2}|\/{2})\/(M?\d{2}|\/{2})?$/.exec(tok);
    if (!m) return null;
    function t(x) { if (!x || x === "//") return "not reported"; return (x[0] === "M" ? "−" : "") + parseInt(x.replace("M", ""), 10) + "°C"; }
    return "Temperature " + t(m[1]) + ", dew point " + t(m[2]);
  }
  function altim(tok) {
    var m = /^A(\d{4})$/.exec(tok);
    if (m) return "Altimeter setting " + m[1].slice(0, 2) + "." + m[1].slice(2) + " inHg";
    m = /^Q(\d{4})$/.exec(tok);
    if (m) return "QNH " + parseInt(m[1], 10) + " hPa";
    return null;
  }
  function time(tok) {
    var m = /^(\d{2})(\d{2})(\d{2})Z$/.exec(tok);
    return m ? "Day " + m[1] + " of the month at " + m[2] + ":" + m[3] + " UTC" : null;
  }
  function period(tok) {
    var m = /^(\d{2})(\d{2})\/(\d{2})(\d{2})$/.exec(tok);
    return m ? "From day " + m[1] + " at " + m[2] + ":00 UTC to day " + m[3] + " at " + m[4] + ":00 UTC" : null;
  }
  function fm(tok) {
    var m = /^FM(\d{2})(\d{2})(\d{2})$/.exec(tok);
    return m ? "Rapid change beginning on day " + m[1] + " at " + m[2] + ":" + m[3] + " UTC" : null;
  }

  function decode(input) {
    var text = String(input || "").toUpperCase().replace(/=/g, " ").replace(/\s+/g, " ").trim();
    if (!text) return null;
    var tokens = text.split(" ");
    var rows = [], notes = [], remarks = false;
    var isTaf = tokens.indexOf("TAF") !== -1;
    var summary = { vis: null, ceiling: null, ceilingCover: null, wind: null, gust: null };
    var groupTitle = null;
    for (var i = 0; i < tokens.length; i++) {
      var tok = tokens[i], meaning = null;
      if (/^\d$/.test(tok) && tokens[i + 1] && /^\d\/\dSM$/.test(tokens[i + 1])) { tok = tok + " " + tokens[i + 1]; i++; }
      if (remarks) { rows.push([tok, "Remark", groupTitle]); continue; }
      if (tok === "RMK") { remarks = true; rows.push([tok, "Remarks follow (not decoded)", groupTitle]); continue; }
      if (tok === "METAR" || tok === "SPECI") meaning = tok === "METAR" ? "Routine hourly observation" : "Special observation issued between hourly reports";
      else if (tok === "TAF") meaning = "Terminal aerodrome forecast";
      else if (tok === "AMD") meaning = "Amended forecast";
      else if (tok === "COR") meaning = "Corrected report";
      else if (tok === "AUTO") meaning = "Automated station report";
      else if (/^FM\d{6}$/.test(tok)) { meaning = fm(tok); groupTitle = meaning; }
      else if (tok === "TEMPO" || tok === "BECMG" || /^PROB[34]0$/.test(tok)) {
        var next = tokens[i + 1] && period(tokens[i + 1]);
        var label = tok === "TEMPO" ? "Temporary fluctuations" : tok === "BECMG" ? "Gradual change (becoming)" : tok.slice(4) + "% probability of thunderstorms or precipitation and associated conditions";
        meaning = label;
        if (next) { meaning += ": " + next.charAt(0).toLowerCase() + next.slice(1); i++; rows.push([tok + " " + tokens[i], meaning, null]); groupTitle = label + " (" + tokens[i] + ")"; continue; }
        groupTitle = label;
      }
      else if (period(tok)) meaning = (isTaf ? "Valid " : "Period ") + period(tok).charAt(0).toLowerCase() + period(tok).slice(1);
      else if (time(tok)) meaning = (isTaf ? "Issued on " : "Observed on ") + time(tok).charAt(0).toLowerCase() + time(tok).slice(1);
      else if (wind(tok)) {
        meaning = wind(tok);
        var wm = /^(?:\d{3}|VRB)(\d{2,3})(?:G(\d{2,3}))?/.exec(tok);
        if (!groupTitle) { summary.wind = parseInt(wm[1], 10); summary.gust = wm[2] ? parseInt(wm[2], 10) : null; }
      }
      else if (variableWind(tok)) meaning = variableWind(tok);
      else if (visSM(tok)) {
        meaning = visSM(tok);
        if (!groupTitle && summary.vis === null) {
          var vm = /^(M|P)?(\d+)? ?(?:(\d)\/(\d))?SM$/.exec(tok);
          var val = (vm[2] ? parseInt(vm[2], 10) : 0) + (vm[3] ? parseInt(vm[3], 10) / parseInt(vm[4], 10) : 0);
          summary.vis = vm[1] === "M" ? val - 0.001 : val; summary.visPlus = vm[1] === "P";
        }
      }
      else if (/^\d{4}\/\d{4}$/.test(tok)) meaning = "Period " + period(tok.slice(0, 4) + "/" + tok.slice(5)).toLowerCase();
      else if (sky(tok)) {
        var s = sky(tok); meaning = s.text;
        if (!groupTitle && s.ceiling && summary.ceiling === null && s.height !== null) { summary.ceiling = s.height; summary.ceilingCover = s.cover; }
      }
      else if (weather(tok)) meaning = weather(tok);
      else if (temp(tok) && /\//.test(tok)) meaning = temp(tok);
      else if (altim(tok)) meaning = altim(tok);
      else if (/^[A-Z]{4}$/.test(tok) && i <= 2) meaning = "Station identifier";
      else if (/^(WS|WV)/.test(tok)) meaning = "Wind shear information";
      else if (/^TX|^TN/.test(tok)) meaning = "Maximum or minimum temperature group";
      else if (visM(tok) && i > 1) meaning = visM(tok);
      else meaning = null;
      rows.push([tok, meaning, groupTitle]);
    }
    return { rows: rows, summary: summary, isTaf: isTaf };
  }

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function render(result) {
    if (!result) return "";
    var html = "";
    var s = result.summary;
    if (!result.isTaf && (s.vis !== null || s.ceiling !== null)) {
      var bits = [];
      if (s.vis !== null) {
        var meets = s.vis >= 3;
        bits.push("Reported visibility is " + (meets ? "at least" : "below") + " the Part 107 minimum of 3 statute miles (14 CFR 107.51(c)).");
      }
      if (s.ceiling !== null) {
        var maxAlt = s.ceiling - 500;
        if (maxAlt <= 0) bits.push("The ceiling is " + num(s.ceiling) + " ft AGL, which is less than 500 ft, so a flight under these clouds cannot meet the 500 ft below-cloud rule (14 CFR 107.51(d)).");
        else bits.push("The ceiling is " + num(s.ceiling) + " ft AGL, so to stay 500 ft below clouds (14 CFR 107.51(d)) the aircraft would need to be at or below " + num(maxAlt) + " ft AGL" + (maxAlt < 400 ? ", which is below the usual 400 ft AGL limit" : "") + ".");
      } else {
        bits.push("No broken, overcast, or vertical-visibility layer is reported in the main body, so no ceiling is reported.");
      }
      bits.push("Part 107 visibility is judged from the control station, which may differ from the reporting station.");
      html += '<div class="decode-summary"><strong>For drone pilots:</strong> ' + bits.map(esc).join(" ") + "</div>";
    }
    var current = undefined;
    html += '<div class="table-wrap"><table class="keep-table"><thead><tr><th scope="col">Group</th><th scope="col">Meaning</th></tr></thead><tbody>';
    result.rows.forEach(function (r) {
      if (r[2] !== current) { current = r[2]; if (current) html += '<tr><th colspan="2" scope="rowgroup">' + esc(current) + "</th></tr>"; }
      html += '<tr><td data-label="Group">' + esc(r[0]) + '</td><td data-label="Meaning">' + (r[1] ? esc(r[1]) : "<em>Not recognized by this decoder</em>") + "</td></tr>";
    });
    html += "</tbody></table></div>";
    return html;
  }

  function init() {
    var input = document.getElementById("metar-input");
    var out = document.getElementById("decode-out");
    if (!input || !out) return;
    function run() { out.innerHTML = render(decode(input.value)); }
    input.addEventListener("input", run);
    document.querySelectorAll("[data-sample]").forEach(function (b) {
      b.addEventListener("click", function () { input.value = b.getAttribute("data-sample"); run(); input.focus(); });
    });
    var clear = document.getElementById("metar-clear");
    if (clear) clear.addEventListener("click", function () { input.value = ""; run(); input.focus(); });
    if (input.value) run();
  }
  if (typeof document !== "undefined" && document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else if (typeof document !== "undefined") init();
  if (typeof module !== "undefined" && module.exports) module.exports = { decode: decode };
})();
