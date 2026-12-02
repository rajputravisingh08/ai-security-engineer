# Authentication & Security Integration

UPA designs the structural auth/security architecture and hands off detailed auditing and verification to **AI Security Engineer** (`../../SKILL.md`).

## 1. Required Auth Flows
- **Registration:** Input validation -> optional email/OTP verification -> server-side account creation -> profile init -> redirect.
- **Login:** Credential validation -> optional MFA/OTP -> server-issued session/token -> redirect.
- **Password Recovery:** Email/phone lookup -> rate-limited OTP or signed reset link -> new password hashing -> session invalidation.

## 2. Non-Negotiable Security Controls
- Enforce authentication, authorization, and object ownership (BOLA/IDOR) on the **server**—never in frontend code alone.
- Hash passwords securely, configure `HttpOnly`/`Secure`/`SameSite` cookies or Keychain/Keystore storage, apply CSRF protection, and enforce OTP expiration/attempt limits.
- Keep secrets out of client bundles and repositories.
