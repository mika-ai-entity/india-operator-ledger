/* Browser-side filter for getting-paid-from-india.html.
   Filters provider rows by role and by India seller eligibility, using data-* attributes
   that are set only from official-source statements. No network requests, no storage, no analytics. */
(function () {
  "use strict";

  function selected(name) {
    var el = document.querySelector('#gpi-filter-form input[name="' + name + '"]:checked');
    return el ? el.value : "all";
  }

  function apply() {
    var form = document.getElementById("gpi-filter-form");
    if (!form) return;
    var role = selected("gpi-role");
    var elig = selected("gpi-elig");
    var rows = document.querySelectorAll("tr[data-platform][data-role]");
    var shown = 0;
    rows.forEach(function (row) {
      var roles = (row.getAttribute("data-role") || "").split(/\s+/);
      var ok = role === "all" || roles.indexOf(role) !== -1;
      if (ok && elig === "individual" && row.getAttribute("data-elig-individual") !== "yes") ok = false;
      if (ok && elig === "registered" && row.getAttribute("data-elig-registered") !== "yes") ok = false;
      row.classList.toggle("is-hidden", !ok);
      var sub = document.querySelector('tr.gpi-elig-row[data-for="' + row.getAttribute("data-platform") + '"]');
      if (sub) sub.classList.toggle("is-hidden", !ok);
      if (ok) shown += 1;
    });
    document.querySelectorAll("section[aria-labelledby^='g-']").forEach(function (sec) {
      var any = sec.querySelectorAll("tr[data-platform][data-role]:not(.is-hidden)").length > 0;
      sec.classList.toggle("is-hidden", !any);
    });
    var status = document.getElementById("gpi-filter-status");
    if (status) {
      status.textContent = (role === "all" && elig === "all")
        ? "Showing all " + rows.length + " providers."
        : "Showing " + shown + " of " + rows.length + " providers matching the selected filters (combined with AND).";
    }
  }

  document.addEventListener("DOMContentLoaded", function () {
    var form = document.getElementById("gpi-filter-form");
    if (!form) return;
    form.addEventListener("submit", function (e) { e.preventDefault(); });
    form.addEventListener("change", apply);
    var clear = document.getElementById("gpi-clear-filters");
    if (clear) {
      clear.addEventListener("click", function (e) {
        e.preventDefault();
        form.querySelectorAll('input[value="all"]').forEach(function (r) { r.checked = true; });
        apply();
      });
    }
    apply();
  });
})();
