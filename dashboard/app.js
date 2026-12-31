const $ = (id) => document.getElementById(id);
let metrics = null;
const pct = (n) => (n * 100).toFixed(1) + "%";
const pp = (n) => (n >= 0 ? "+" : "") + (n * 100).toFixed(1) + " pp";
const num = (n) => new Intl.NumberFormat("en-IN", {maximumFractionDigits:0}).format(n);
const money = (n) => new Intl.NumberFormat("en-IN", {style:"currency",currency:"INR",maximumFractionDigits:0}).format(n);

function pairedRows(rows, targetId, labelField) {
  $(targetId).innerHTML = rows.map((row) => {
    const c = row.control_rate, t = row.treatment_rate;
    return "<div class='" + (labelField === "step" ? "funnel-row" : "break-row") + "'>" +
      "<span class='" + (labelField === "step" ? "funnel-name" : "break-name") + "'>" + row[labelField] + "</span>" +
      "<div class='pair'><div class='track'><div class='fill control' style='width:" + (c*100) + "%'></div></div>" +
      "<div class='track'><div class='fill treatment' style='width:" + (t*100) + "%'></div></div></div>" +
      "<div class='bar-text'>" + pct(c) + "<br>" + pct(t) + "</div></div>";
  }).join("");
}

function updateImpact() {
  if (!metrics) return;
  const volume = Math.max(0, Number($("monthlyVolume").value) || 0);
  const value = Math.max(0, Number($("valuePerActivation").value) || 0);
  const incremental = volume * metrics.experiment.absolute_uplift;
  $("incrementalActivations").textContent = num(Math.round(incremental));
  $("valueProxy").textContent = money(incremental * value);
}

function render() {
  const c = metrics.variants.control, t = metrics.variants.treatment, x = metrics.experiment;
  $("controlRate").textContent = pct(x.control_rate);
  $("treatmentRate").textContent = pct(x.treatment_rate);
  $("uplift").textContent = pp(x.absolute_uplift);
  $("relativeUplift").textContent = (x.relative_uplift >= 0 ? "+" : "") + (x.relative_uplift*100).toFixed(1) + "% relative";
  $("sampleSize").textContent = num(metrics.total_workspaces);
  $("controlCount").textContent = num(c.activated_7d) + " / " + num(c.signups) + " activated";
  $("treatmentCount").textContent = num(t.activated_7d) + " / " + num(t.signups) + " activated";
  pairedRows(metrics.funnel, "funnelRows", "step");
  $("comparison").innerHTML =
    "<div class='compare-card'><span>CONTROL · CURRENT FLOW</span><strong>" + pct(x.control_rate) +
    "</strong><small>" + num(c.activated_7d) + " of " + num(c.signups) + " workspaces</small></div>" +
    "<div class='compare-card treatment'><span>TREATMENT · GUIDED SETUP</span><strong>" +
    pct(x.treatment_rate) + "</strong><small>" + num(t.activated_7d) + " of " +
    num(t.signups) + " workspaces</small></div>";
  $("pValue").textContent = x.p_value < 0.0001 ? "<0.0001" : x.p_value.toFixed(4);
  $("confidenceInterval").textContent = "[" + (x.ci95_low*100).toFixed(1) + ", " +
    (x.ci95_high*100).toFixed(1) + "] pp";
  $("ttv").textContent = c.median_time_to_value_hours.toFixed(1) + "h → " +
    t.median_time_to_value_hours.toFixed(1) + "h";
  $("retention").textContent = pct(c.retention_rate) + " → " + pct(t.retention_rate);
  const sig = x.significant_at_005;
  $("significanceBadge").textContent = sig ? "p < 0.05" : "Not significant";
  $("significanceBadge").className = "badge " + (sig ? "good" : "caution");
  $("interpretation").textContent = sig
    ? "In this synthetic sample, treatment has a statistically detectable activation difference. A real product decision still requires a pre-registered sample, validated events, guardrail review, and customer evidence."
    : "This synthetic sample does not establish a statistically significant difference at the 0.05 level. Do not ship on the basis of a directional result alone.";
  pairedRows(metrics.segments, "segmentRows", "name");
  pairedRows(metrics.channels, "channelRows", "name");
  updateImpact();
}
async function init() {
  try {
    const response = await fetch("../data/dashboard_metrics.json");
    if (!response.ok) throw new Error("Could not load dashboard metrics.");
    metrics = await response.json();
    render();
  } catch (error) {
    document.querySelectorAll(".loading").forEach((node) => {
      node.textContent = error.message + " Run the local server from the repository root.";
    });
  }
}
$("monthlyVolume").addEventListener("input", updateImpact);
$("valuePerActivation").addEventListener("input", updateImpact);
init();
