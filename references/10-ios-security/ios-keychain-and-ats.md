# iOS Keychain, ATS & IPC Security

## Standards Mapping
- **OWASP MASVS / MASTG:** MASVS-STORAGE, MASVS-CRYPTO, MASVS-NETWORK, MASVS-PLATFORM
- **OWASP Web Security:** Not Applicable (mobile client platform)
- **OWASP API Security:** Not Applicable (mobile client platform; backend APIs covered in Domain 04)
- **OWASP ASVS:** Not Applicable (use OWASP MASVS/MASTG for mobile)
- **CWE:** CWE-922 (Insecure Storage of Sensitive Information), CWE-295 (Improper Certificate Validation), CWE-939 (Improper Authorization in Handler for Custom URL Scheme)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK (Mobile):** T1409 (Access Stored Application Data — context)
- **Not Applicable:** AI application security standards.

## Authoritative Sources
- OWASP MASVS (`https://mas.owasp.org/MASVS/`) — Version/Date: `NOT TESTED` (live page not fetched)
- Apple Developer — Keychain Services (`https://developer.apple.com/documentation/security/keychain_services`) — Version/Date: `NOT TESTED` (live page not fetched)
- Apple Developer — NSAppTransportSecurity (`https://developer.apple.com/documentation/bundleresources/information_property_list/nsapptransportsecurity`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Storing tokens/secrets in `UserDefaults`, `.plist`, or unencrypted SQLite/CoreData instead of Keychain.
- Overly permissive Keychain accessibility (`kSecAttrAccessibleAlways`) or shared Keychain access groups.
- Disabling App Transport Security (`NSAllowsArbitraryLoads = true`) or bypassing TLS validation in `URLSessionDelegate`.
- Unvalidated custom URL schemes (`myapp://`) or `WKWebView` JavaScript bridges; sensitive data in pasteboard or background app-switcher screenshots.

## 2. How Vulnerabilities Occur
Developers store JWTs in `UserDefaults.standard` for convenience, set `NSAllowsArbitraryLoads` to `YES` during local HTTP testing, or trust any `URL` in `application(_:open:options:)`.

## 3. Realistic Attacker Scenarios
A synthetic test build writes a session token to `UserDefaults` or allows cleartext HTTP via `NSAllowsArbitraryLoads = true`, exposing the token in device backups or local network traffic.

## 4. Affected Technologies and Components
- Native iOS (Swift/Objective-C), `Info.plist`, Keychain Services, Secure Enclave, `URLSession`, `WKWebView`, `UserDefaults`, Flutter (`ios/`), React Native (`ios/`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Owned source code, iOS Simulator, or authorized test devices/builds with synthetic data only.
- **Setup & Cleanup:** Inspect `Info.plist`, entitlements, and Swift/Obj-C storage/network code. Never test production apps or real user data.

## 6. Expected Secure Behavior
Secrets are stored in Keychain with `kSecAttrAccessibleWhenUnlockedThisDeviceOnly` (or `AfterFirstUnlockThisDeviceOnly` where background access is required); ATS is enabled (`NSAllowsArbitraryLoads` not `true`); `URLSession` performs strict TLS validation; custom URL schemes validate parameters; sensitive views mask content on backgrounding.

## 7. Reliable Detection Methods
- Static inspection of `Info.plist` (`NSAppTransportSecurity`), `*.entitlements`, `UserDefaults.standard`, `kSecAttrAccessible`, and `URLSessionDelegate`.

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `NSAllowsArbitraryLoads = true` in `Info.plist` or `UserDefaults.standard.set(token, ...)` in source code is *verified evidence* of insecure configuration/storage.

## 9. Framework-Specific Remediation
- **Native iOS:** Store secrets in Keychain with `kSecAttrAccessibleWhenUnlockedThisDeviceOnly`; remove `NSAllowsArbitraryLoads = true` (use scoped `NSExceptionDomains` only if strictly required); use Universal Links instead of custom URL schemes where possible.
- **Flutter / React Native:** Use `flutter_secure_storage` / `react-native-keychain` and harden `ios/Runner/Info.plist`.

## 10. Regression Tests
Add XCTest / static config checks asserting `NSAllowsArbitraryLoads` is absent/false and tokens are not written to `UserDefaults`.

## 11. Post-Fix Verification
Re-run static config checks and XCTest suite; confirm Keychain usage and ATS enforcement.

## 12. False-Positive Possibilities
- `NSAllowsLocalNetworking = true` used strictly for local development debugging.

## 13. Limitations and Untested Scenarios
- Runtime simulator/device Keychain inspection, Secure Enclave hardware checks, and IPA binary analysis are `NOT TESTED` without a macOS/Xcode build environment.
