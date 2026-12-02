# Form Validation, Authentication & OTP Protection

## 1. Multi-Layer Form Validation
- **Client-side:** Immediate UX feedback (Zod, Valibot, Yup, Pydantic, Joi, or native framework validators).
- **Server-side (Authoritative):** Validate all types, lengths, ranges, MIME/signatures, business rules, and ownership before accepting any request.
- **Database-level:** Enforce `NOT NULL`, `UNIQUE`, `CHECK`, and foreign-key constraints.

## 2. Authentication & Password Attack Protection (Configurable Policy)
- Example initial policy (configurable): max `5` failed attempts, `15`-minute temporary auto-expiring lockout, progressive delay, server-side attempt tracking.
- **Distributed Attacks:** Layer rate limits across account ID, IP/network risk, and global endpoint limits—never rely solely on IP blocking.
- **Passwords:** Use Argon2id, scrypt, or bcrypt; never store or log plaintext passwords; revoke sessions after password changes.

## 3. Server-Side OTP Protection (Configurable Policy)
- Example initial policy: `6`-digit CSPRNG OTP, `5`-minute validity, `30–60s` resend cooldown, `5` verification attempts.
- Store keyed hash (never plaintext), enforce one-time use, invalidate old OTPs on resend, and return privacy-preserving responses (no account/phone enumeration). Never trust frontend countdowns or `localStorage` for OTP enforcement.
