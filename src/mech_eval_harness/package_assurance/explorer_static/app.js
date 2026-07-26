"use strict";

const state = {
  catalog: null,
  run: null,
  fileScope: "input",
  activeFile: null,
  loading: false,
};

const elements = {
  scenarioSelect: document.querySelector("#scenario-select"),
  reviewQuestion: document.querySelector("#review-question"),
  runButton: document.querySelector("#run-button"),
  notice: document.querySelector("#notice"),
  welcomeState: document.querySelector("#welcome-state"),
  resultView: document.querySelector("#result-view"),
  resultTitle: document.querySelector("#result-title"),
  resultSubtitle: document.querySelector("#result-subtitle"),
  stateBadge: document.querySelector("#state-badge"),
  metricState: document.querySelector("#metric-state"),
  metricHold: document.querySelector("#metric-hold"),
  metricFindings: document.querySelector("#metric-findings"),
  metricRepeatability: document.querySelector("#metric-repeatability"),
  stateReason: document.querySelector("#state-reason"),
  controlSummary: document.querySelector("#control-summary"),
  gateList: document.querySelector("#gate-list"),
  checkList: document.querySelector("#check-list"),
  runMetadata: document.querySelector("#run-metadata"),
  findingSummary: document.querySelector("#finding-summary"),
  findingsContent: document.querySelector("#findings-content"),
  fileSummary: document.querySelector("#file-summary"),
  inputsTab: document.querySelector("#inputs-tab"),
  outputsTab: document.querySelector("#outputs-tab"),
  fileList: document.querySelector("#file-list"),
  viewerPath: document.querySelector("#viewer-path"),
  viewerDetails: document.querySelector("#viewer-details"),
  viewerType: document.querySelector("#viewer-type"),
  viewerContent: document.querySelector("#viewer-content"),
};

function createElement(tag, className, text) {
  const node = document.createElement(tag);
  if (className) {
    node.className = className;
  }
  if (text !== undefined) {
    node.textContent = text;
  }
  return node;
}

function humanize(value) {
  if (!value) {
    return "Not available";
  }
  return String(value)
    .replaceAll("_", " ")
    .replace(/\b\w/g, (character) => character.toUpperCase());
}

function compactId(value, length = 12) {
  const text = String(value || "unavailable");
  return text.length > length ? `${text.slice(0, length)}...` : text;
}

function formatBytes(value) {
  const bytes = Number(value || 0);
  if (bytes < 1024) {
    return `${bytes} B`;
  }
  if (bytes < 1024 * 1024) {
    return `${(bytes / 1024).toFixed(1)} KB`;
  }
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function formatValue(value) {
  if (value === null || value === undefined) {
    return "null";
  }
  if (typeof value === "string") {
    return value;
  }
  return JSON.stringify(value, null, 2);
}

function formatTimestamp(value) {
  if (!value) {
    return "Not recorded";
  }
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) {
    return String(value);
  }
  return date.toLocaleString();
}

async function requestJson(url, options = {}) {
  const response = await fetch(url, {
    cache: "no-store",
    ...options,
  });
  let payload;
  try {
    payload = await response.json();
  } catch {
    payload = null;
  }
  if (!response.ok) {
    const message =
      payload && typeof payload.message === "string"
        ? payload.message
        : `Local request failed (${response.status}).`;
    throw new Error(message);
  }
  return payload;
}

function selectedScenario() {
  if (!state.catalog) {
    return null;
  }
  return state.catalog.scenarios.find(
    (scenario) => scenario.scenario_id === elements.scenarioSelect.value,
  );
}

function updateScenarioQuestion() {
  const scenario = selectedScenario();
  elements.reviewQuestion.textContent = scenario
    ? scenario.review_question
    : "No reviewed scenario is selected.";
}

function setLoading(loading) {
  state.loading = loading;
  elements.scenarioSelect.disabled = loading || !state.catalog;
  elements.runButton.disabled = loading || !state.catalog;
  elements.runButton.textContent = loading ? "Running audit..." : "Run audit";
}

function showNotice(message, isError = false) {
  elements.notice.textContent = message;
  elements.notice.hidden = !message;
  elements.notice.classList.toggle("is-error", isError);
}

async function loadCatalog() {
  try {
    state.catalog = await requestJson("/api/scenarios");
    elements.scenarioSelect.replaceChildren();
    state.catalog.scenarios.forEach((scenario) => {
      const option = createElement(
        "option",
        "",
        scenario.display_name,
      );
      option.value = scenario.scenario_id;
      elements.scenarioSelect.append(option);
    });
    updateScenarioQuestion();
    setLoading(false);
  } catch (error) {
    showNotice(error.message, true);
    elements.reviewQuestion.textContent =
      "The local evaluator could not be reached.";
  }
}

async function runAudit() {
  if (state.loading) {
    return;
  }
  const scenario = selectedScenario();
  if (!scenario) {
    showNotice("Select an authorized scenario.", true);
    return;
  }
  setLoading(true);
  showNotice("Running two controlled evaluator repetitions...");
  try {
    state.run = await requestJson("/api/audits", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ scenario_id: scenario.scenario_id }),
    });
    state.fileScope = "output";
    state.activeFile = null;
    renderRun();
    showNotice(
      "Audit complete. Exact evaluator evidence is registered below.",
    );
  } catch (error) {
    showNotice(error.message, true);
  } finally {
    setLoading(false);
  }
}

function renderRun() {
  const run = state.run;
  const summary = run.summary;
  const scenario = run.scenario;
  elements.welcomeState.hidden = true;
  elements.resultView.hidden = false;
  elements.resultTitle.textContent = scenario.display_name;
  elements.resultSubtitle.textContent = scenario.review_question;

  const stateClass = `state-${String(summary.package_state).replaceAll("_", "-")}`;
  elements.stateBadge.className = `state-badge ${stateClass}`;
  elements.stateBadge.textContent = humanize(summary.package_state);
  elements.metricState.textContent = humanize(summary.package_state);
  elements.metricHold.textContent = summary.release_hold ? "HOLD" : "No hold";
  elements.metricHold.className = summary.release_hold
    ? "value-hold"
    : "value-clear";
  elements.metricFindings.textContent = String(summary.finding_count);
  elements.metricRepeatability.textContent =
    summary.repeatability === "exact_2_of_2" ? "Exact 2 / 2" : "Mismatch";
  elements.stateReason.textContent = `${scenario.state_reason} A qualified reviewer retains final decision authority.`;

  renderControls(
    elements.gateList,
    run.controls.gates,
    "gate_id",
  );
  renderControls(
    elements.checkList,
    run.controls.relationship_checks,
    "check_id",
  );
  const gatePassed = summary.gate_status_counts.passed || 0;
  const checksPassed = summary.check_status_counts.passed || 0;
  elements.controlSummary.textContent =
    `${gatePassed}/${run.controls.gates.length} gates passed | ` +
    `${checksPassed}/${run.controls.relationship_checks.length} checks passed`;

  renderMetadata(summary, run.explorer_run_id);
  renderFindings(run.findings);
  renderFileBrowser();
}

function renderControls(container, controls, idKey) {
  container.replaceChildren();
  controls.forEach((control) => {
    const row = createElement("div", "control-row");
    row.dataset.status = String(control.status || "unknown");
    row.title = String(control[idKey] || "Unnamed control");
    row.append(
      createElement("span", "control-indicator"),
      createElement(
        "span",
        "control-id",
        String(control[idKey] || "unnamed"),
      ),
      createElement(
        "span",
        "control-status",
        String(control.status || "unknown"),
      ),
    );
    container.append(row);
  });
}

function renderMetadata(summary, explorerRunId) {
  elements.runMetadata.replaceChildren();
  const rows = [
    ["Explorer run", explorerRunId],
    ["Audit run", summary.audit_run_id],
    ["Package", summary.package_id],
    ["Evaluator", summary.evaluator_version],
    ["Commit", compactId(summary.evaluator_commit, 16)],
    ["Started", formatTimestamp(summary.started_at)],
    ["Duration", `${summary.duration_ms || 0} ms`],
    ["Result schema", summary.result_schema_version],
  ];
  rows.forEach(([label, value]) => {
    const wrapper = document.createElement("div");
    wrapper.append(
      createElement("dt", "", label),
      createElement("dd", "", String(value || "not recorded")),
    );
    elements.runMetadata.append(wrapper);
  });
}

function renderFindings(findings) {
  elements.findingsContent.replaceChildren();
  elements.findingSummary.textContent = `${findings.length} recorded`;
  if (findings.length === 0) {
    const empty = createElement(
      "div",
      "empty-findings",
      "No findings were recorded by the accepted gates and checks.",
    );
    elements.findingsContent.append(empty);
    return;
  }

  const list = createElement("div", "finding-list");
  findings.forEach((finding, index) => {
    const details = createElement("details", "finding");
    if (index === 0) {
      details.open = true;
    }
    const summary = document.createElement("summary");
    summary.append(
      createElement(
        "span",
        "finding-severity",
        String(finding.severity || "finding"),
      ),
      createElement(
        "span",
        "finding-code",
        String(finding.code || "UNCLASSIFIED"),
      ),
      createElement(
        "p",
        "finding-message",
        String(finding.message || "No message recorded."),
      ),
      createElement(
        "span",
        "finding-state",
        humanize(finding.result_state),
      ),
    );
    const body = createElement("div", "finding-body");
    body.append(
      findingField("Expected", formatValue(finding.expected_value)),
      findingField("Actual", formatValue(finding.actual_value)),
      findingField(
        "Affected identifiers",
        Array.isArray(finding.affected_identifiers)
          ? finding.affected_identifiers.join(", ") || "none"
          : "none",
      ),
      findingField(
        "Authority rule",
        String(finding.authority_rule_id || "not applicable"),
      ),
      findingField(
        "Evidence locators",
        formatValue(finding.evidence || []),
        true,
      ),
    );
    details.append(summary, body);
    list.append(details);
  });
  elements.findingsContent.append(list);
}

function findingField(label, value, wide = false) {
  const wrapper = createElement(
    "div",
    `finding-field${wide ? " is-wide" : ""}`,
  );
  wrapper.append(
    createElement("span", "", label),
    createElement("code", "", value),
  );
  return wrapper;
}

function setFileScope(scope) {
  state.fileScope = scope;
  state.activeFile = null;
  renderFileBrowser();
}

function renderFileBrowser() {
  const run = state.run;
  const scopeKey = state.fileScope === "input" ? "inputs" : "outputs";
  const files = run.files[scopeKey];
  elements.inputsTab.classList.toggle(
    "is-active",
    state.fileScope === "input",
  );
  elements.inputsTab.setAttribute(
    "aria-selected",
    String(state.fileScope === "input"),
  );
  elements.outputsTab.classList.toggle(
    "is-active",
    state.fileScope === "output",
  );
  elements.outputsTab.setAttribute(
    "aria-selected",
    String(state.fileScope === "output"),
  );
  elements.fileSummary.textContent =
    `${run.files.inputs.length} inputs | ${run.files.outputs.length} outputs`;
  elements.fileList.replaceChildren();

  files.forEach((file) => {
    const button = createElement("button", "file-item");
    button.type = "button";
    button.title = file.path;
    button.classList.toggle(
      "is-active",
      state.activeFile === `${state.fileScope}:${file.path}`,
    );
    button.append(
      createElement("span", "file-name", file.path),
      createElement("span", "file-size", formatBytes(file.size_bytes)),
    );
    button.addEventListener("click", () => loadFile(file));
    elements.fileList.append(button);
  });

  const preferred =
    state.fileScope === "output"
      ? files.find((file) => file.path === "release_readiness.md") || files[0]
      : files[0];
  if (preferred && !state.activeFile) {
    loadFile(preferred);
  }
}

async function loadFile(file) {
  const scope = state.fileScope;
  const runId = state.run.explorer_run_id;
  state.activeFile = `${scope}:${file.path}`;
  elements.viewerPath.textContent = file.path;
  elements.viewerDetails.textContent = "Loading registered evidence...";
  elements.viewerType.textContent = file.path.split(".").pop() || "text";
  elements.viewerContent.textContent = "";
  renderActiveFile();
  try {
    const payload = await requestJson(
      `/api/runs/${encodeURIComponent(runId)}/file?` +
        `scope=${encodeURIComponent(scope)}&path=${encodeURIComponent(file.path)}`,
    );
    if (
      state.run.explorer_run_id !== runId ||
      state.activeFile !== `${scope}:${file.path}`
    ) {
      return;
    }
    let content = payload.content;
    if (payload.media_type === "application/json") {
      try {
        content = JSON.stringify(JSON.parse(content), null, 2);
      } catch {
        // Preserve the exact text when it is intentionally malformed.
      }
    }
    elements.viewerPath.textContent = payload.path;
    elements.viewerDetails.textContent =
      `${formatBytes(payload.size_bytes)} | SHA-256 ${compactId(payload.sha256, 18)}`;
    elements.viewerType.textContent =
      payload.path.split(".").pop() || "text";
    elements.viewerContent.textContent = content;
  } catch (error) {
    elements.viewerDetails.textContent = "File unavailable";
    elements.viewerContent.textContent = error.message;
  }
}

function renderActiveFile() {
  elements.fileList.querySelectorAll(".file-item").forEach((button) => {
    const name = button.querySelector(".file-name");
    button.classList.toggle(
      "is-active",
      state.activeFile === `${state.fileScope}:${name.textContent}`,
    );
  });
}

elements.scenarioSelect.addEventListener("change", updateScenarioQuestion);
elements.runButton.addEventListener("click", runAudit);
elements.inputsTab.addEventListener("click", () => setFileScope("input"));
elements.outputsTab.addEventListener("click", () => setFileScope("output"));

loadCatalog();
