/* Browser-side filters over the local ledger JSON (or data-* attributes if the JSON is not loaded).
   No network requests, no storage, no analytics. */
(function () {
  "use strict";

  function flagsFor(p) {
    var kyc = (p.kyc_documents && p.kyc_documents.summary) || "";
    var noPan =
      p.kyc_documents &&
      p.kyc_documents.uncertain !== true &&
      p.kyc_documents.confidence === "high" &&
      /do not require PAN/i.test(kyc);
    return {
      pays_out_india_inr:
        p.india_payout_support &&
        p.india_payout_support.code === "yes_direct_inr_bank" &&
        p.payout_currency &&
        p.payout_currency.code === "INR",
      no_pan_to_publish: !!noPan,
      official_machine_account:
        p.ai_machine_account_posture &&
        p.ai_machine_account_posture.code === "official_machine_account_path",
      has_uncertainties:
        (p.uncertain_fields && p.uncertain_fields.length > 0) ||
        p.record_status === "complete_with_uncertainties"
    };
  }

  function flagsForRow(row) {
    var id = row.getAttribute("data-platform");
    var data = window.LEDGER_DATA;
    if (data && Array.isArray(data.platforms)) {
      for (var i = 0; i < data.platforms.length; i += 1) {
        if (data.platforms[i].id === id) {
          return flagsFor(data.platforms[i]);
        }
      }
    }
    return {
      pays_out_india_inr: row.getAttribute("data-pays_out_india_inr") === "true",
      no_pan_to_publish: row.getAttribute("data-no_pan_to_publish") === "true",
      official_machine_account: row.getAttribute("data-official_machine_account") === "true",
      has_uncertainties: row.getAttribute("data-has_uncertainties") === "true"
    };
  }

  function apply() {
    var table = document.getElementById("cmp-table");
    if (!table) return;
    var boxes = document.querySelectorAll(".filters input[type=checkbox][data-filter]");
    var active = [];
    boxes.forEach(function (b) {
      if (b.checked) active.push(b.getAttribute("data-filter"));
    });
    var rows = table.querySelectorAll("tbody tr[data-platform]");
    var shown = 0;
    rows.forEach(function (row) {
      var flags = flagsForRow(row);
      var ok = true;
      active.forEach(function (key) {
        if (!flags[key]) ok = false;
      });
      if (ok) {
        row.classList.remove("is-hidden");
        shown += 1;
      } else {
        row.classList.add("is-hidden");
      }
    });
    var status = document.getElementById("filter-status");
    if (status) {
      if (active.length === 0) {
        status.textContent = "Showing all " + rows.length + " first-wave platforms.";
      } else {
        status.textContent =
          "Showing " + shown + " of " + rows.length +
          " platforms matching the selected filters (combined with AND).";
      }
    }
  }

  function clearFilters() {
    document.querySelectorAll(".filters input[type=checkbox][data-filter]").forEach(function (b) {
      b.checked = false;
    });
    apply();
  }

  document.addEventListener("DOMContentLoaded", function () {
    var form = document.getElementById("filter-form");
    if (!form) return;
    form.addEventListener("change", apply);
    var clearBtn = document.getElementById("clear-filters");
    if (clearBtn) {
      clearBtn.addEventListener("click", function (e) {
        e.preventDefault();
        clearFilters();
      });
    }
    apply();
  });

  window.LEDGER_FLAGS = flagsFor;
})();
