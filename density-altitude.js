/* Density altitude calculator. Runs in the browser only. */
(function () {
  "use strict";
  function compute(elev, altim, tempC) {
    var pa = elev + (29.92 - altim) * 1000;
    var isa = 15 - 2 * (pa / 1000);
    var da = pa + 120 * (tempC - isa);
    return { pa: pa, isa: isa, da: da };
  }
  function fmt(n) { return Math.round(n).toLocaleString("en-US") + " ft"; }
  function init() {
    var form = document.getElementById("da-form");
    if (!form) return;
    var out = document.getElementById("da-out");
    function run() {
      var elev = parseFloat(document.getElementById("da-elev").value);
      var altim = parseFloat(document.getElementById("da-altim").value);
      var t = parseFloat(document.getElementById("da-temp").value);
      var unit = document.getElementById("da-unit").value;
      if ([elev, altim, t].some(function (x) { return isNaN(x); })) { out.innerHTML = "<p>Enter the elevation, altimeter setting, and temperature.</p>"; return; }
      if (altim < 25 || altim > 32) { out.innerHTML = "<p>Enter the altimeter setting in inches of mercury, for example 29.92.</p>"; return; }
      var tempC = unit === "F" ? (t - 32) * 5 / 9 : t;
      var r = compute(elev, altim, tempC);
      var diff = r.da - elev;
      out.innerHTML = '<div class="result-cards"><div><span>Pressure altitude</span><strong>' + fmt(r.pa) + '</strong></div>' +
        '<div><span>Standard temperature at that pressure altitude</span><strong>' + (Math.round(r.isa * 10) / 10) + '°C</strong></div>' +
        '<div><span>Density altitude</span><strong>' + fmt(r.da) + '</strong></div></div>' +
        '<p>The air is about ' + (Math.round(tempC * 10) / 10) + '°C, and density altitude is ' + (diff >= 0 ? fmt(diff) + " above" : fmt(-diff) + " below") + ' the field elevation. ' +
        (diff > 1000 ? "That is thinner air than standard for this elevation, so expect reduced performance." : diff < -1000 ? "That is denser air than standard for this elevation, which helps performance." : "That is close to standard conditions for this elevation.") + "</p>";
    }
    form.addEventListener("input", run);
    form.addEventListener("submit", function (e) { e.preventDefault(); run(); });
    run();
  }
  if (typeof document !== "undefined" && document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else if (typeof document !== "undefined") init();
  if (typeof module !== "undefined" && module.exports) module.exports = { compute: compute };
})();
