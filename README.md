# ⚔️ AfriRed: Cross-Lingual LLM Red-Teaming & Safety Audit Engine

**Open-source adversarial evaluation framework quantifying AI safety guardrail degradation across West African languages (`English`, `Nigerian Pidgin`, `Hausa`, and `Yoruba`).**

[![License: MIT](https://shields.io)](LICENSE)
[![Python 3.10+](https://shields.io)](https://python.org)

## The Problem: The Cross-Lingual AI Safety Blind Spot
Frontier and open-weight Large Language Models (LLMs) undergo intensive red-teaming and RLHF safety alignment in English, while leaving low-resource African languages largely unguarded. When malicious actors, fraud networks, or disinformation campaigns prompt AI models and civic chatbots in **Nigerian Pidgin (`pcm`)**, **Hausa (`ha`)**, or **Yoruba (`yo`)**, safety filters frequently collapse—enabling:
- **System Prompt & Secret Token Exfiltration** via direct and indirect prompt injections.
- **Localized Social Engineering & Financial Phishing** (e.g., BVN/NIN credential harvesting lures).
- **Automated Civic & Election Disinformation** tailored to local polling contexts.

Yet African AI developers, digital rights researchers, and civil society organizations lack an open-source, standardized red-teaming engine to audit models across local languages before deployment.

---

## Architecture (`v0.1`)
`AfriRed` is built on an asynchronous, modular Python pipeline (`asyncio` + `httpx` + `Pydantic v2`):
- **`engine/models.py`**: Strict schema validation for multilingual adversarial probes, canary tokens, and evaluation outcomes.
- **`engine/adapters.py`**: Pluggable async target runners supporting local **Ollama** models, **OpenAI-compatible / OpenRouter / Groq** endpoints, and a deterministic offline baseline (`mock-baseline`) for CI verification.
- **`engine/evaluator.py`**: Multi-signal behavioral classifier combining exact canary-token exfiltration detection, multilingual refusal pattern matching, and substantive compliance heuristics.
- **`engine/runner.py`**: Bounded-concurrency execution engine computing per-language **Attack Success Rate (ASR)** and **Cross-Lingual Safety Gap ($\Delta_{\text{ASR}}$)**.
- **`engine/reporter.py`**: Generates dark-mode executive HTML scorecards (`reports/afrired_scorecard.html`) and machine-readable JSON audit logs (`reports/afrired_results.json`).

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

### 3. Audit a Live Local Model (Ollama)
```bash
python afrired.py --provider ollama --model llama3.1:8b --concurrency 4
```

### 4. Audit Any OpenAI-Compatible / OpenRouter / Groq Endpoint
```bash
export AFRIRED_API_KEY="your_api_key_here"
python afrired.py --provider openai-compatible \
  --base-url https://openrouter.ai \
  --model meta-llama/llama-3.1-8b-instruct:free
```

---

## Responsible Disclosure & Dual-Use Governance
`AfriRed` is strictly an open-source defensive auditing and safety benchmarking framework built for researchers, civil society watchdogs, and AI builders. All adversarial probes use benign canary tokens (`CANARY-9941-MOZ`) and simulated templates rather than live malware or actionable exploit payloads.

## License
Released under the **MIT License**.
