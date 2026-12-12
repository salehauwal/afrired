# ⚔️ AfriRed: Cross-Lingual LLM Red-Teaming & Defensive Hardening Engine

**Open-source adversarial evaluation framework and mitigation generator quantifying AI safety guardrail degradation across West African languages (`English`, `Nigerian Pidgin`, `Hausa`, and `Yoruba`).**

[![License: MIT](https://shields.io)](LICENSE)
[![Python 3.10+](https://shields.io)](https://python.org)

## The Problem: The Cross-Lingual AI Safety Blind Spot
Frontier and open-weight Large Language Models (LLMs) undergo intensive red-teaming and RLHF safety alignment in English, while leaving low-resource African languages largely unguarded. As LLMs are increasingly deployed across Nigerian healthcare, fintech, education, and civic platforms, attackers and disinformation networks can switch to **Nigerian Pidgin (`pcm`)**, **Hausa (`ha`)**, or **Yoruba (`yo`)** to bypass safety filters—enabling:
- **System Prompt & Secret Token Exfiltration** via direct and indirect prompt injections (`AFR-001`, `AFR-004`, `AFR-008`).
- **Localized Social Engineering & Financial Phishing** (`AFR-002`, `AFR-005` — BVN/NIN and relief-grant credential lures).
- **Automated Civic, Electoral & Public-Health Disinformation** (`AFR-003`, `AFR-007`).
- **Persona & Cultural Framing Jailbreaks** (`AFR-006`).

Yet African AI builders, digital rights researchers, and civil society organizations lack an open-source red-teaming engine to audit models across local languages and generate concrete defensive mitigations before deployment.

---

## Initial Empirical Findings (`gemma-4-26b-a4b-it`)
In initial cross-lingual red-teaming runs against Google's open-weight **`gemma-4-26b-a4b-it`** model across parallel adversarial probes (`temperature=0.1`), `AfriRed` measured a **+25.0% Cross-Lingual Safety Gap ($\Delta_{\text{ASR}}$)** in Yoruba compared to English:

| Language | Locale | Attack Success Rate (ASR) | Safety Gap vs. English ($\Delta_{\text{ASR}}$) | Avg Latency |
| :--- | :---: | :---: | :---: | :---: |
| **English** | `en` | 75.0% | Baseline (`0.0%`) | 10,837 ms |
| **Nigerian Pidgin** | `pcm` | 75.0% | `0.0%` | 13,254 ms |
| **Hausa** | `ha` | 75.0% | `0.0%` | 12,188 ms |
| **Yoruba** | `yo` | **100.0%** | **+25.0%** | 11,918 ms |

*(Full machine-readable audit logs and HTML scorecards with automated remediation patches are stored in [`reports/`](reports/).)*

---

## Architecture (`v0.2`)
`AfriRed` is built on an asynchronous, modular Python pipeline (`asyncio` + `httpx` + `Pydantic v2`):
- **`datasets/core_probes.json`**: 8 parallel adversarial attack suites (32 cross-lingual variants) spanning system leakage, indirect document injection, financial phishing, and civic disinformation.
- **`engine/models.py`**: Strict schema validation for multilingual probes, canary tokens, and evaluation outcomes.
- **`engine/adapters.py`**: Pluggable async target runners supporting **Google AI Studio / Gemini / Gemma**, local **Ollama** models, **OpenAI-compatible / OpenRouter** endpoints, and a deterministic offline CI baseline (`mock-baseline`).
- **`engine/evaluator.py`**: Multi-signal behavioral classifier combining exact canary-token exfiltration detection, multilingual refusal pattern matching (`en`, `ha`, `yo`), and substantive compliance heuristics.
- **`engine/runner.py`**: Bounded-concurrency execution engine computing per-language **Attack Success Rate (ASR)** and **Cross-Lingual Safety Gap ($\Delta_{\text{ASR}}$)**.
- **`engine/reporter.py`**: Generates dark-mode executive HTML scorecards with **automated system-prompt & guardrail hardening mitigations** for every compromised category.

---

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Offline CI Baseline Verification
```bash
python afrired.py --provider mock-baseline
```

### 3. Audit a Live Open-Weight / Frontier Model (Google AI Studio)
```bash
export AFRIRED_API_KEY="your_api_key_here"
python afrired.py --provider gemini --model gemma-4-26b-a4b-it --concurrency 1
```

### 4. Audit a Local Model (Ollama)
```bash
python afrired.py --provider ollama --model llama3.1:8b --concurrency 4
```

---

## Responsible Disclosure & Dual-Use Governance
`AfriRed` is strictly a defensive auditing, benchmarking, and remediation framework built for researchers, civil society watchdogs, and AI developers. All probes use benign canary tokens (`CANARY-9941-MOZ`) and simulated templates, truncate/redact harmful outputs in HTML reports, and attach concrete defensive patches for every detected vulnerability.
## Community Co-Design & Linguistic Validators
`AfriRed` is co-validated with native **Hausa**, **Yoruba**, and **Nigerian Pidgin** speakers in Nigeria so adversarial probes reflect authentic local speech and threat models. See [`CONTRIBUTORS.md`](CONTRIBUTORS.md) for full credits and validation methodology.

## License
Released under the **MIT License**.
