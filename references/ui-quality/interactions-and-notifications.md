# Interactions & Notifications

1. **Toasts & Notifications:** Use a shared notification component/service. Keep messages concise and actionable, use consistent severity styles and suitable duration, prevent duplicates/conflicts, and never expose stack traces. Never announce success before an operation succeeds; make important errors accessible or persistent.
2. **Interaction Reliability:** Review forms, buttons, navigation, dropdowns, dialogs, and async states for:
   - Duplicate/repeated submissions (prevent where appropriate without globally disabling legitimate repeated actions)
   - Loading, disabled, and pending states
   - No-op controls, missing feedback, unhandled promise rejections
   - Keyboard failures, duplicate handlers, race conditions, and dialogs that cannot close
