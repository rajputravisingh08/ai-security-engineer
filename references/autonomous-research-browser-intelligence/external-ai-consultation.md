# External AI Consultation & Token Optimization

## Automatic ChatGPT Planning Workflow

For **substantial new software projects**:
1. Inspect the existing project and identify its category.
2. Check if an authorized browser is available.
3. If available, open `https://chatgpt.com/` and submit a structured planning request (project description, target platform, requirements, tech stack, UI/UX & responsive constraints, security/performance needs) using [AI Consultation Request](../../templates/ai-consultation-request.md).
4. Evaluate the response, cross-check critical technical decisions, and feed validated findings into **Universal Product Architect (UPA)** and **Human-Centered UI Engineer (HCUI)**.
5. If the browser is unavailable, proceed with local planning capabilities and **do not claim ChatGPT was consulted**.
6. Do not repeatedly submit the same planning request when project context has not changed.

## AI Specialization Routing

| Platform | Best Routed For |
| :--- | :--- |
| **ChatGPT** | Product architecture, UI/UX planning, system design |
| **Gemini** | Google ecosystem, Firebase, Android, location/geo research |
| **DeepSeek** | Algorithms, coding approaches, technical debugging |
| **Claude** | Code review, long technical analysis, architecture critique |
| **Perplexity** | Source verification, current references, citations |
| **Grok** | Alternative technical perspectives |

Use **one** external AI when sufficient; consult multiple only for high-impact or uncertain decisions.

## Token & Cost Optimization

1. Inspect existing repository docs and skills first.
2. Search official documentation directly before consulting external AIs.
3. Ask focused questions; never send entire repositories, secrets, or personal data.
4. Summarize findings rather than copying long transcripts.
5. Cache verified research with source URLs and dates.
6. Remember that browser-based AI chats still consume user account quota.

## Autonomous Problem-Solving Loop

1. Identify the problem and inspect relevant source code.
2. Check existing project files, skills, and official documentation.
3. If uncertainty remains, route a focused, sanitized question to the best external AI.
4. Cross-check critical claims, implement the fix, run tests, and document references.
