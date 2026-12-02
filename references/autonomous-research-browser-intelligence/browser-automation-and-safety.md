# Browser Automation & Safety

## Capability Detection

Before attempting browser actions, inspect what browser tools are available in the active agent environment:
- Built-in browser subagent / Chrome DevTools Protocol (CDP)
- Playwright or authorized browser skills
- Existing browser extensions

Do not install new browser automation frameworks automatically if the agent already has an adequate browser tool.

## Supported Browser Actions

When an authorized browser is available:
- Open official websites and navigate pages
- Search and read public content
- Click, scroll, and inspect UI references
- Take screenshots and test the user's application across Desktop, Tablet, and Mobile viewports

## Strict Safety & Integrity Rules

1. **Never bypass gates**: Never bypass login, CAPTCHA, paywalls, private content restrictions, or anti-bot protections.
2. **No unauthorized actions**: Never submit payments, purchase subscriptions, send messages, or upload private/confidential source code or credentials to external websites without explicit user authorization.
3. **Truthful reporting**: If browser automation is unavailable or blocked, clearly report the limitation and use available documentation/search tools. **Never claim a website was opened or consulted if it was not.**
