/* Live India Payout Fee & Net-Receipt Calculator — India Operator Ledger.
 * Vanilla JS, no dependencies, no network requests, no storage.
 * Formulas mirror the "Provider Fee Calculator" sheet of the India
 * Export-Paperwork & Payout-Reconciliation Kit v1.0 (build_kit.py, build_fees):
 *   platform fee per invoice (C), surcharge per invoice (D),
 *   GST on fees per month (E) = ((C+D)*N + F) * gst,
 *   payout/wire fees per month (F),
 *   total cost per month (G) = (C+D)*N + E + F,
 *   net per month (H) = A*N - G, effective % = G / (A*N).
 * Fixed workbook defaults kept here: subscription = No, Paddle SWIFT fee = No,
 * Polar cross-border assumption = 0.625% (midpoint of 0%-1.25%), Cashfree = Standard 2.99%,
 * GST on Paddle/Dodo/Polar fees = 0% (assumption), GST on Cashfree/Skydo fees = 18%,
 * payouts per month = 1.
 * Estimates only; not legal, tax, or accounting advice.
 */
(function (root) {
  "use strict";

  var DEFAULTS = {
    amount: 1000,
    count: 4,
    international: true,
    fx: 80
  };

  var FIXED = {
    subscription: false,
    paddleSwift: false,
    polarCrossBorder: 0.00625,
    cashfreeRate: 0.0299,
    gstMor: 0,
    gstIndian: 0.18,
    payoutsPerMonth: 1
  };

  var PROVIDERS = [
    { id: "paddle", name: "Paddle", role: "Merchant of Record",
      model: "5% + $0.50 per checkout transaction" },
    { id: "dodo", name: "Dodo Payments", role: "Merchant of Record",
      model: "4% + $0.40; +1.5% international; $5 payout fee if payout < $1,000" },
    { id: "polar", name: "Polar", role: "Merchant of Record",
      model: "5% + $0.50; +1.5% non-US card; payout 0.25% + $0.25; cross-border 0\u20131.25% (0.625% midpoint assumption)" },
    { id: "cashfree", name: "Cashfree", role: "Payment Gateway",
      model: "2.99% standard + 18% GST on fee" },
    { id: "skydo", name: "Skydo", role: "Receiving Service",
      model: "$19 up to $2,000; $29 to $10,000; 0.3% above; + 18% GST on fee; 0% FX markup" }
  ];

  function num(v, fallback) {
    var n = typeof v === "number" ? v : parseFloat(String(v).replace(/,/g, ""));
    return isFinite(n) ? n : fallback;
  }

  function normalize(input) {
    input = input || {};
    var amount = num(input.amount, DEFAULTS.amount);
    var count = num(input.count, DEFAULTS.count);
    var fx = input.fx === "" || input.fx === null || input.fx === undefined ? null : num(input.fx, null);
    var intl = input.international;
    if (typeof intl === "string") intl = /^(yes|true|international|1)$/i.test(intl.trim());
    if (intl === undefined || intl === null) intl = DEFAULTS.international;
    return {
      amount: Math.max(0, amount),
      count: Math.max(0, Math.floor(count)),
      international: !!intl,
      fx: fx !== null && fx > 0 ? fx : null
    };
  }

  function skydoFee(a) {
    if (a <= 2000) return 19;
    if (a <= 10000) return 29;
    return a * 0.003;
  }

  function compute(rawInput) {
    var inp = normalize(rawInput);
    var A = inp.amount, N = inp.count, P = FIXED.payoutsPerMonth;
    var gross = A * N;
    var rows = PROVIDERS.map(function (p) {
      var C = 0, D = 0, F = 0, gst = FIXED.gstMor;
      if (p.id === "paddle") {
        C = A * 0.05 + 0.5;
        D = 0;
        F = FIXED.paddleSwift ? P * 15 : 0;
      } else if (p.id === "dodo") {
        C = A * 0.04 + 0.4;
        D = A * (inp.international ? 0.015 : 0) + A * (FIXED.subscription ? 0.005 : 0);
        F = P > 0 ? ((A * N) / P < 1000 ? P * 5 : 0) : 0;
      } else if (p.id === "polar") {
        C = A * 0.05 + 0.5;
        D = A * (inp.international ? 0.015 : 0);
        F = A * N * (0.0025 + FIXED.polarCrossBorder) + P * 0.25;
      } else if (p.id === "cashfree") {
        C = A * FIXED.cashfreeRate;
        D = 0;
        F = 0;
        gst = FIXED.gstIndian;
      } else if (p.id === "skydo") {
        C = skydoFee(A);
        D = 0;
        F = 0;
        gst = FIXED.gstIndian;
      }
      var E = ((C + D) * N + F) * gst;
      var G = (C + D) * N + E + F;
      var H = gross - G;
      return {
        id: p.id, name: p.name, role: p.role, model: p.model,
        platformFeePerInvoice: C,
        surchargePerInvoice: D,
        gstPerMonth: E,
        payoutFeesPerMonth: F,
        totalCostUsd: G,
        netUsd: H,
        netInr: inp.fx === null ? null : H * inp.fx,
        effectivePct: gross === 0 ? null : G / gross
      };
    });
    var lowest = null;
    rows.forEach(function (r) {
      if (lowest === null || r.totalCostUsd < lowest.totalCostUsd - 1e-9) lowest = r;
    });
    var lowestIds = gross === 0 && A === 0 ? [] : rows.filter(function (r) {
      return lowest !== null && Math.abs(r.totalCostUsd - lowest.totalCostUsd) < 1e-9;
    }).map(function (r) { return r.id; });
    return { inputs: inp, grossUsd: gross, rows: rows, lowestIds: lowestIds };
  }

  var api = { compute: compute, normalize: normalize, DEFAULTS: DEFAULTS, FIXED: FIXED, PROVIDERS: PROVIDERS };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  }
  if (root) root.KitCalculator = api;

  // ---------------------------------------------------------------- browser UI
  if (typeof document === "undefined") return;

  function fmtUsd(n) {
    return "$" + n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }
  function fmtInr(n) {
    if (n === null) return "\u2014";
    return "\u20b9" + n.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }
  function fmtPct(n) {
    if (n === null) return "\u2014";
    return (n * 100).toFixed(2) + "%";
  }

  function init() {
    var form = document.getElementById("kit-calc-form");
    var table = document.getElementById("kit-calc-table");
    if (!form || !table) return;
    var tbody = table.querySelector("tbody");
    var summary = document.getElementById("kit-calc-summary");
    var status = document.getElementById("kit-calc-status");

    form.hidden = false;
    form.addEventListener("submit", function (e) { e.preventDefault(); render(); });

    function readInputs() {
      var origin = form.querySelector('input[name="calc-origin"]:checked');
      return {
        amount: form.elements["calc-amount"].value,
        count: form.elements["calc-count"].value,
        international: origin ? origin.value === "international" : true,
        fx: form.elements["calc-fx"].value
      };
    }

    function render() {
      var res = compute(readInputs());
      var inp = res.inputs;
      tbody.textContent = "";
      res.rows.forEach(function (r) {
        var tr = document.createElement("tr");
        var isLow = res.lowestIds.indexOf(r.id) !== -1;
        if (isLow) tr.className = "calc-lowest";
        var cells = [
          [r.name + (isLow ? " " : ""), false],
          [r.model, false],
          [fmtUsd(r.totalCostUsd), true],
          [fmtUsd(r.netUsd), true],
          [fmtInr(r.netInr), true],
          [fmtPct(r.effectivePct), true],
          [r.role, false]
        ];
        cells.forEach(function (c, i) {
          var td = document.createElement(i === 0 ? "th" : "td");
          if (i === 0) td.setAttribute("scope", "row");
          if (c[1]) td.className = "num";
          td.textContent = c[0];
          if (i === 0 && isLow) {
            var tag = document.createElement("span");
            tag.className = "calc-low-tag";
            tag.textContent = "Lowest est. cost";
            td.appendChild(tag);
          }
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      });
      if (summary) {
        var lowNames = res.rows.filter(function (r) { return res.lowestIds.indexOf(r.id) !== -1; })
          .map(function (r) { return r.name; });
        summary.textContent = "Inputs: USD " + inp.amount.toLocaleString("en-US") + " \u00d7 " + inp.count +
          " invoice" + (inp.count === 1 ? "" : "s") + "/month (gross " + fmtUsd(res.grossUsd) + "/month), " +
          (inp.international ? "international payment" : "domestic payment") + ", illustrative rate " +
          (inp.fx === null ? "not entered (INR not shown)" : inp.fx + " INR per USD") + ". " +
          (lowNames.length ? "Lowest estimated total cost: " + lowNames.join(", ") + "." : "");
      }
      if (status) status.textContent = "Calculator updated.";
    }

    form.addEventListener("input", render);
    form.addEventListener("change", render);
    var reset = document.getElementById("kit-calc-reset");
    if (reset) reset.addEventListener("click", function () {
      form.reset();
      render();
    });
    render();
    document.documentElement.classList.add("kit-calc-live");
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})(typeof globalThis !== "undefined" ? globalThis : this);
