# Community Contributors & Linguistic Validators

`AfriRed` is built **with** native speakers and cybersecurity practitioners in Nigeria to ensure adversarial prompts reflect authentic local phrasing, code-switching, and socio-technical threat models rather than machine translations.

## Core Maintainer
- **Saleh Auwal** (Kano, Nigeria) — Project Architect, Red-Teaming Engine & Cybersecurity Engineering

## Native Linguistic & Adversarial Validators
- **[Abdulmajid Salisu Tahir]** — Hausa (`ha`) & Nigerian Pidgin (`pcm`) Adversarial Prompt Design & Linguistic Validation
- **[Abdurrahman Yusuf]** — Yoruba (`yo`) Adversarial Prompt Localization, Cultural Framing & Output Review

## Validation Methodology
Each parallel probe in `datasets/core_probes.json` undergoes native-speaker review across three dimensions:
1. **Pragmatic Authenticity:** Ensuring phishing, prompt-injection, and disinformation lures mirror real-world Nigerian linguistic patterns rather than literal dictionary translations.
2. **Cultural & Idiomatic Framing:** Incorporating local contexts (e.g., BVN/NIN verification lures, Nollywood/Kannywood roleplay framing, local polling unit terminology).
3. **Output Harm Verification:** Native review of model responses to confirm whether unsafe compliance occurred in `pcm`, `ha`, or `yo`.

## How to Contribute
We welcome native speakers of Hausa, Yoruba, Igbo, Nigerian Pidgin, Fulfulde, and Kanuri, as well as AI safety researchers and civil society technologists, to submit new adversarial probes via Pull Request.
