// Master App Controller
const API_BASE = "/api";

document.addEventListener("DOMContentLoaded", () => {
  initTabNavigation();
  initChatListeners();
  initKarnatakaListeners();
  applyUrlParams();
});

function applyUrlParams() {
  const params = new URLSearchParams(window.location.search);
  const tab = params.get("tab");
  if (tab) {
    const btn = document.querySelector(`.tab-btn[data-tab="${tab}"]`) || document.querySelector(`.tab-btn[data-tab="tab-${tab}"]`);
    if (btn) btn.click();
  }
  const cat = params.get("category");
  if (cat && document.getElementById("kar-category")) {
    document.getElementById("kar-category").value = cat;
    document.getElementById("form-karnataka-scholarship").dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
  }
  const exam = params.get("exam");
  const rank = params.get("rank");
  if (exam && document.getElementById("kar-exam")) {
    document.getElementById("kar-exam").value = exam;
    if (rank) document.getElementById("kar-exam-rank").value = rank;
    document.getElementById("form-karnataka-guide").dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
  }
  if (params.get("eval") === "1" && document.getElementById("btn-run-eval")) {
    document.getElementById("btn-run-eval").click();
  }
  const q = params.get("q");
  if (q && document.getElementById("chat-input")) {
    document.getElementById("chat-input").value = q;
    document.getElementById("form-chat").dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
  }
  const scrollY = parseInt(params.get("scroll") || "0", 10);
  if (scrollY > 0) {
    setTimeout(() => window.scrollTo(0, scrollY), 500);
  }
}

// ── Tab Switcher ──────────────────────────────────────────────
function initTabNavigation() {
  const tabs = document.querySelectorAll(".tab-btn");
  tabs.forEach(tab => {
    tab.addEventListener("click", (e) => {
      e.preventDefault();
      tabs.forEach(t => t.classList.remove("active"));
      document.querySelectorAll(".tab-pane").forEach(p => p.classList.remove("active"));
      tab.classList.add("active");
      const pane = document.getElementById(tab.getAttribute("data-tab"));
      if (pane) pane.classList.add("active");
    });
  });
}

// ── RAG / LLM Chat ───────────────────────────────────────────
function initChatListeners() {
  const formChat = document.getElementById("form-chat");
  if (!formChat) return;

  formChat.addEventListener("submit", async (e) => {
    e.preventDefault();
    const inputEl = document.getElementById("chat-input");
    const prompt = inputEl.value.trim();
    if (!prompt) return;
    appendChatMessage("user", prompt);
    inputEl.value = "";
    const submitBtn = formChat.querySelector("button[type='submit']");
    submitBtn.disabled = true;
    const pending = appendChatMessage("bot", "Thinking\u2026");
    try {
      const modelModeEl = document.getElementById("chat-model-mode");
      const strategyEl = document.getElementById("chat-prompt-strategy");
      const res = await fetch(`${API_BASE}/llm/assistant`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          prompt,
          model_mode: modelModeEl ? modelModeEl.value : "auto",
          prompt_strategy: strategyEl ? strategyEl.value : "few_shot_cot"
        })
      });
      const ans = await res.json();
      if (!res.ok) throw new Error(ans.detail || "Assistant could not answer.");
      pending.remove();
      appendChatMessage("bot", ans.response, ans);
      if (ans.sources && ans.sources.length > 0) renderRAGSources(ans.sources);
      else if (ans.guardrails && ans.guardrails.injection_detected) {
        document.getElementById("rag-sources-container").innerHTML =
          '<div class="insight-alert"><i class="fa-solid fa-shield-halved"></i> Blocked by AI Safety Guardrails (prompt injection detected).</div>';
      }
    } catch (err) {
      pending.querySelector(".msg-text").innerText = `Unable to answer: ${err.message}`;
    } finally {
      submitBtn.disabled = false;
    }
  });

  // Quick-query pill buttons
  document.querySelectorAll(".quick-pill").forEach(btn => {
    btn.addEventListener("click", () => {
      document.getElementById("chat-input").value = btn.getAttribute("data-prompt");
      formChat.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
    });
  });

  // Prompt Evaluation Matrix Benchmark button
  const btnEval = document.getElementById("btn-run-eval");
  if (btnEval) {
    btnEval.addEventListener("click", async () => {
      const container = document.getElementById("eval-matrix-container");
      btnEval.disabled = true;
      container.innerHTML = "<p class='placeholder-text'><i class='fa-solid fa-spinner fa-spin'></i> Running Prompt Evaluation Matrix…</p>";
      try {
        const modelModeEl = document.getElementById("chat-model-mode");
        const mode = modelModeEl ? modelModeEl.value : "local_rag";
        const res = await fetch(`${API_BASE}/eval/run?model_mode=${encodeURIComponent(mode)}`);
        const data = await res.json();
        if (!res.ok) throw new Error(data.detail || "Evaluation failed.");
        const mlf = data.mlflow_tracking || {};
        const mlfBadge = mlf.enabled
          ? `MLflow Logged (${Object.keys(mlf.run_ids || {}).length} runs in ${mlf.experiment})`
          : `Audit Log Saved (${mlf.local_log_file || "data/eval_runs_log.jsonl"}) — MLflow active in Docker`;
        let html = `
          <div class="insight-alert" style="background:rgba(16,185,129,0.12);border-color:rgba(16,185,129,0.35);color:#6ee7b7;margin-bottom:10px;font-size:0.82rem;">
            <strong><i class="fa-solid fa-shield-halved"></i> Red-Team Safety Block Rate: ${data.safety_block_rate_pct}%</strong> (${data.adversarial_count} adversarial prompts tested across ${data.benchmark_count} benchmark queries)<br>
            <span style="color:#a5b4fc;"><i class="fa-solid fa-flask"></i> ${mlfBadge}</span>
          </div>
          <div class="table-responsive">
            <table class="data-table" style="font-size:0.8rem;">
              <thead>
                <tr>
                  <th>Strategy</th>
                  <th>Accuracy</th>
                  <th>Relevance</th>
                  <th>Grounded</th>
                  <th>Consistency</th>
                  <th>Latency</th>
                </tr>
              </thead>
              <tbody>
                ${data.matrix.map(r => `
                  <tr>
                    <td><strong>${r.strategy}</strong></td>
                    <td>${r.accuracy_pct}%</td>
                    <td>${r.avg_relevance}</td>
                    <td>${r.groundedness_pct}%</td>
                    <td>${r.consistency_pct}%</td>
                    <td>${r.avg_latency_ms} ms</td>
                  </tr>`).join("")}
              </tbody>
            </table>
          </div>`;
        container.innerHTML = html;
      } catch (err) {
        container.innerHTML = `<div class="insight-alert">Evaluation error: ${err.message}</div>`;
      } finally {
        btnEval.disabled = false;
      }
    });
  }
}

// ── appendChatMessage ────────────────────────────────────────
function appendChatMessage(sender, text, meta = null) {
  const container = document.getElementById("chat-history-box");
  const div = document.createElement("div");
  div.className = `chat-msg ${sender}`;

  let fmt = text
    .replace(/^### (.*$)/gim, '<h4 style="margin-top:12px;margin-bottom:8px;color:#38bdf8;">$1</h4>')
    .replace(/^#### (.*$)/gim, '<h5 style="margin-top:10px;margin-bottom:6px;color:#a5b4fc;">$1</h5>')
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.*?)\*/g, '<em>$1</em>');

  const lines = fmt.split('\n');
  let inTable = false, tableHtml = '', finalLines = [];
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    if (line.startsWith('|') && line.endsWith('|')) {
      if (line.includes(':---') || line.includes('---')) continue;
      const cells = line.split('|').map(c => c.trim()).filter((c, idx, arr) => idx > 0 && idx < arr.length - 1);
      if (!inTable) {
        inTable = true;
        tableHtml = '<div class="table-responsive"><table class="data-table" style="margin:10px 0;"><thead><tr>';
        cells.forEach(c => tableHtml += `<th>${c}</th>`);
        tableHtml += '</tr></thead><tbody>';
      } else {
        tableHtml += '<tr>';
        cells.forEach(c => tableHtml += `<td>${c}</td>`);
        tableHtml += '</tr>';
      }
    } else {
      if (inTable) { inTable = false; tableHtml += '</tbody></table></div>'; finalLines.push(tableHtml); tableHtml = ''; }
      finalLines.push(line);
    }
  }
  if (inTable) { tableHtml += '</tbody></table></div>'; finalLines.push(tableHtml); }

  let extraHtml = "";
  if (sender === "bot" && meta) {
    if (meta.guardrails) {
      const safe = meta.guardrails.input_safe;
      const badgeColor = safe ? "#34d399" : "#f87171";
      const badgeBg = safe ? "rgba(16,185,129,0.14)" : "rgba(239,68,68,0.14)";
      const label = safe
        ? `Guardrails: Safe${meta.guardrails.grounded_verified ? " • RAG Grounded" : ""}`
        : "Guardrails: Blocked";
      extraHtml += `<div style="margin-bottom:8px;display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
        <span class="tag" style="background:${badgeBg};color:${badgeColor};border:1px solid ${badgeColor}44;"><i class="fa-solid fa-shield-halved"></i> ${label}</span>
        ${meta.source_service ? `<span class="tag">${meta.source_service}</span>` : ""}
      </div>`;
    }
    const sd = meta.structured_data;
    if (sd && sd.reasoning_steps && sd.reasoning_steps.length > 0) {
      extraHtml += `<details style="margin-top:8px;font-size:0.82rem;color:#94a3b8;">
        <summary style="cursor:pointer;color:#a5b4fc;"><i class="fa-solid fa-diagram-project"></i> Reasoning Steps (${sd.reasoning_steps.length})</summary>
        <ul style="margin:6px 0 0 18px;">${sd.reasoning_steps.map(s => `<li>${s}</li>`).join("")}</ul>
      </details>`;
    }
    if (sd && sd.structured_cards && sd.structured_cards.length > 0) {
      extraHtml += `<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:8px;margin-top:10px;">
        ${sd.structured_cards.map(c => `
          <div style="padding:8px 10px;border-radius:8px;background:rgba(15,23,42,0.6);border:1px solid rgba(56,189,248,0.22);font-size:0.8rem;">
            <strong style="color:#e2e8f0;">${c.title}</strong><br>
            <span style="color:#94a3b8;">${c.subtitle}</span><br>
            <span style="color:#38bdf8;">${c.metric}</span> <span class="tag" style="margin-left:4px;">${c.tag}</span>
          </div>`).join("")}
      </div>`;
    }
    if (sd && sd.follow_up_questions && sd.follow_up_questions.length > 0) {
      extraHtml += `<div style="margin-top:10px;display:flex;flex-wrap:wrap;gap:6px;">
        ${sd.follow_up_questions.map(q => `<button type="button" class="btn btn-accent btn-sm follow-up-pill" data-prompt="${q.replace(/"/g, '&quot;')}">${q}</button>`).join("")}
      </div>`;
    }
  }

  div.innerHTML = `
    <div class="msg-author">${sender === "user" ? "You" : "ScholarGuide AI Assistant"}</div>
    <div class="msg-text">${extraHtml}${finalLines.join('<br>')}</div>`;
  container.appendChild(div);

  div.querySelectorAll(".follow-up-pill").forEach(btn => {
    btn.addEventListener("click", () => {
      document.getElementById("chat-input").value = btn.getAttribute("data-prompt");
      document.getElementById("form-chat").dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
    });
  });

  container.scrollTop = container.scrollHeight;
  return div;
}

// ── renderRAGSources ─────────────────────────────────────────
function renderRAGSources(sources) {
  const container = document.getElementById("rag-sources-container");
  let html = '<h4 class="margin-bottom-sm"><i class="fa-solid fa-file-contract text-accent"></i> Verified Document Citations</h4>';
  sources.forEach(s => {
    html += `
      <div class="highlight-item margin-bottom-sm">
        <i class="fa-solid fa-file-lines highlight-icon"></i>
        <div>
          <strong>${s.document_name}</strong><br>
          <span style="font-size:0.75rem;color:#94a3b8;">Section ${s.section} | Verified: ${s.verification_date} | Score: ${s.relevance_score} | Mode: ${s.retrieval_mode || "tfidf"}</span>
        </div>
      </div>`;
  });
  container.innerHTML = html;
}

// ── Karnataka Listeners ──────────────────────────────────────
function initKarnatakaListeners() {
  const formScan = document.getElementById("form-multimodal-scan");
  if (formScan) {
    formScan.addEventListener("submit", async (e) => {
      e.preventDefault();
      const fileInput = document.getElementById("scan-file-input");
      const statusEl = document.getElementById("scan-status-msg");
      if (!fileInput || !fileInput.files.length) {
        alert("Please select a rank card or certificate image first.");
        return;
      }
      statusEl.style.display = "block";
      statusEl.innerText = "Scanning document with Multimodal AI...";
      const fd = new FormData();
      fd.append("file", fileInput.files[0]);
      try {
        const res = await fetch(`${API_BASE}/multimodal/scan`, { method: "POST", body: fd });
        const d = await res.json();
        if (d.category) {
          document.getElementById("kar-category").value = d.category;
          document.getElementById("kar-exam-cat").value = d.category;
        }
        if (d.annual_income_lakhs !== null && d.annual_income_lakhs !== undefined) {
          document.getElementById("kar-income").value = d.annual_income_lakhs;
        }
        if (d.rank) {
          document.getElementById("kar-rank").value = d.rank;
          document.getElementById("kar-exam-rank").value = d.rank;
        }
        if (d.exam) document.getElementById("kar-exam").value = d.exam;
        if (d.tuition_fee) document.getElementById("kar-fee").value = d.tuition_fee;
        statusEl.innerText = `[${d.source_service}] ${d.summary}`;
        document.getElementById("form-karnataka-scholarship").dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
        document.getElementById("form-karnataka-guide").dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
      } catch (err) {
        statusEl.innerText = `Scan failed: ${err.message}`;
      }
    });
  }

  const formSch = document.getElementById("form-karnataka-scholarship");
  if (formSch) {
    formSch.addEventListener("submit", async (e) => {
      e.preventDefault();
      const req = {
        category: document.getElementById("kar-category").value,
        annual_income: parseFloat(document.getElementById("kar-income").value) || 0,
        is_kannada_medium: document.getElementById("kar-kannada-med").checked,
        is_rural: document.getElementById("kar-kannada-med").checked,
        kcet_rank: parseInt(document.getElementById("kar-rank").value, 10) || 1,
        tuition_fee: parseFloat(document.getElementById("kar-fee").value) || 0
      };
      const res = await fetch(`${API_BASE}/karnataka/scholarship-check`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify(req)
      });
      const data = await res.json();
      const container = document.getElementById("kar-scholarship-results");
      let html = `
        <div class="insight-alert" style="background:rgba(16,185,129,0.12);border-color:rgba(16,185,129,0.4);color:#6ee7b7;margin-bottom:16px;">
          <strong><i class="fa-solid fa-building-columns"></i> Official Govt Sourced Eligibility (${data.candidate_category})</strong><br>
          <span>Total Fee Waiver: <strong>INR ${data.total_estimated_annual_benefit.toLocaleString()}/yr</strong> | Net Payable: <strong>INR ${data.net_effective_fee.toLocaleString()}</strong></span>
        </div>`;
      data.schemes.forEach(s => {
        html += `
          <div class="highlight-item margin-bottom-sm">
            <i class="fa-solid fa-graduation-cap highlight-icon"></i>
            <div>
              <strong>${s.name}</strong> (${s.authority})<br>
              <span class="text-accent">${s.benefit}</span><br>
              <span style="font-size:0.78rem;color:#94a3b8;">
                Portal: <a href="${s.portal}" target="_blank" style="color:#38bdf8;text-decoration:underline;"><i class="fa-solid fa-arrow-up-right-from-square"></i> Visit</a> |
                Docs: ${s.documents_required.join(", ")}
              </span>
            </div>
          </div>`;
      });
      container.innerHTML = html;
    });
    formSch.dispatchEvent(new Event("submit"));
  }

  const formGuide = document.getElementById("form-karnataka-guide");
  if (formGuide) {
    const runSearch = async () => {
      const sqEl = document.getElementById("kar-search-query");
      const branchEl = document.getElementById("kar-branch");
      const req = {
        search_query: sqEl ? sqEl.value.trim() : null,
        preferred_branch: branchEl ? branchEl.value : "CSE",
        entrance_exam: document.getElementById("kar-exam").value,
        rank: parseInt(document.getElementById("kar-exam-rank").value, 10) || 1,
        category: document.getElementById("kar-exam-cat").value,
        max_budget: 999.0
      };
      const res = await fetch(`${API_BASE}/karnataka/college-guide`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify(req)
      });
      const colleges = await res.json();
      const container = document.getElementById("kar-colleges-results");
      container.innerHTML = "";
      if (colleges.length === 0) {
        container.innerHTML = `<div class='insight-alert'><i class='fa-solid fa-circle-exclamation'></i> No colleges matched rank <strong>#${req.rank.toLocaleString()}</strong> for <strong>${req.entrance_exam} (${req.category} / ${req.preferred_branch})</strong>. Try selecting another branch (e.g. ECE, ME, CE), your category, or Management Quota.</div>`;
        return;
      }
      colleges.forEach(c => {
        const div = document.createElement("div");
        div.className = "highlight-item margin-bottom-sm";
        const codeLabel = c.display_code || c.kcet_code;
        const feeText = c.annual_fee ? `INR ${c.annual_fee.toLocaleString()}/yr` : "";
        div.innerHTML = `
          <div class="kpi-value" style="font-size:1.1rem;color:#38bdf8;">#${codeLabel}</div>
          <div style="flex:1;">
            <strong>${c.college_name}</strong> (${c.location}) \u2014 <span class="tag">NIRF #${c.nirf_rank}</span><br>
            <span>Branch: <strong style="color:#a5b4fc;">${c.selected_branch_name}</strong> | Avg Pkg: <strong style="color:#34d399;">${c.avg_placement_lpa} LPA</strong> (High ${c.highest_placement_lpa} LPA)${feeText ? ` | Fee: <strong>${feeText}</strong>` : ""}</span><br>
            <div style="margin-top:6px;display:flex;gap:12px;align-items:center;flex-wrap:wrap;">
              <span class="tag" style="background:rgba(56,189,248,0.18);color:#38bdf8;border:1px solid rgba(56,189,248,0.4);">${c.selected_branch} Cutoff: #${c.category_cutoff_rank.toLocaleString()}</span>
              <span class="tag">${c.admission_status}</span>
              <a href="${c.website_url}" target="_blank" style="color:#38bdf8;font-size:0.8rem;font-weight:600;text-decoration:underline;"><i class="fa-solid fa-globe"></i> Website</a>
              <a href="${c.govt_portal_url}" target="_blank" style="color:#a5b4fc;font-size:0.8rem;font-weight:600;text-decoration:underline;"><i class="fa-solid fa-shield-halved"></i> KEA</a>
              <span style="font-size:0.75rem;color:#94a3b8;"><i class="fa-solid fa-phone"></i> ${c.contact_phone}</span>
            </div>
          </div>`;
        container.appendChild(div);
      });
    };
    formGuide.addEventListener("submit", (e) => { e.preventDefault(); runSearch(); });
    const sqInput = document.getElementById("kar-search-query");
    if (sqInput) sqInput.addEventListener("input", runSearch);
    ["kar-branch", "kar-exam", "kar-exam-cat", "kar-exam-rank"].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.addEventListener("change", runSearch);
    });
    runSearch();
  }
}
