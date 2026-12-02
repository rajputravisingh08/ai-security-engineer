# Interaction State Machine & Double-Click Protection

## 1. Universal 12-State Interaction Model
Select only the states needed for the operation (never implement unused states):
`idle`, `validating`, `loading`, `submitting`, `uploading`, `processing`, `success`, `error`, `disabled`, `retrying`, `cancelled`, `timed_out`.
- Prevent invalid transitions; isolate each operation's state so one action never overwrites another.
- Always restore state on completion, error, cancellation, or timeout—never leave a button permanently disabled.

## 2. Double-Click & Multiple-Click Protection
- **Frontend:** Check if action is already running -> set action-specific loading synchronously -> disable only the triggering button -> show inline spinner -> preserve valid input on failure -> restore state. Never globally disable all buttons for one action.
- **Backend (Mandatory):** Never rely on disabled buttons alone. Enforce **idempotency keys**, unique DB constraints, atomic transactions, and server-side locking for payments, orders, withdrawals, registrations, subscriptions, and jobs.

## 3. Operation-Specific Behavior
- **Submit / Delete:** Block concurrent execution; require confirmation for destructive deletes.
- **Upload:** Prevent duplicate upload jobs.
- **Search:** Debounce and cancel obsolete requests.
- **Payment:** Server-generated operation IDs + idempotency + reconciliation before retry.
