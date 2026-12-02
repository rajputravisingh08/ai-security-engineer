# Multi-AI Research & Diagram Guidelines

## 1. Authoritative Research Rules
- Prefer official documentation first (`agentskills.io`, `platform.openai.com/docs`, `developers.google.com`, `docs.anthropic.com`, `docs.flutter.dev`, `developer.android.com`, `developer.apple.com`, `firebase.google.com`, `supabase.com`, `react.dev`, `nextjs.org`, `docs.unity3d.com`, `docs.godotengine.org`).
- Optional multi-AI second opinions (ChatGPT, Gemini, DeepSeek, Grok, Perplexity) may be consulted **only** through authorized browser/tool access—never bypass login/CAPTCHA, never send secrets or private code, and always cross-check against official docs.
- Record URL, retrieval date, and unresolved uncertainties; never claim a source was consulted if it was not.

## 2. Mermaid Diagrams
Use valid Mermaid fenced blocks (`flowchart TD`, `sequenceDiagram`, `erDiagram`, `stateDiagram-v2`, `classDiagram`) for user journeys, auth flows, ERDs, and system architecture. Validate syntax with `scripts/validate_mermaid.py`.
