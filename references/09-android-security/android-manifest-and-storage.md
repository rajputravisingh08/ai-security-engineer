# Android Manifest, IPC & Local Storage

## Standards Mapping
- **OWASP MASVS / MASTG:** MASVS-STORAGE, MASVS-CRYPTO, MASVS-PLATFORM, MASVS-NETWORK
- **OWASP Web Security:** Not Applicable (mobile client platform)
- **OWASP API Security:** Not Applicable (mobile client platform; backend APIs covered in Domain 04)
- **OWASP ASVS:** Not Applicable (use OWASP MASVS/MASTG for mobile)
- **CWE:** CWE-922 (Insecure Storage of Sensitive Information), CWE-926 (Improper Export of Android Application Components), CWE-295 (Improper Certificate Validation)
- **NIST SSDF:** PW.4, PW.8
- **MITRE ATT&CK (Mobile):** T1409 (Access Stored Application Data — context)
- **Not Applicable:** AI application security standards.

## Authoritative Sources
- OWASP MASVS (`https://mas.owasp.org/MASVS/`) — Version/Date: `NOT TESTED` (live page not fetched)
- OWASP MASTG (`https://mas.owasp.org/MASTG/`) — Version/Date: `NOT TESTED` (live page not fetched)
- Android Developers — App Security Best Practices (`https://developer.android.com/topic/security/best-practices`) — Version/Date: `NOT TESTED` (live page not fetched)

---

## 1. Attack Techniques and Vulnerability Classes
- Exported activities, services, broadcast receivers, or content providers (`android:exported="true"`) without signature/permission checks.
- `android:debuggable="true"` or `android:allowBackup="true"` in release builds; `usesCleartextTraffic="true"` or permissive `network_security_config.xml`.
- Unvalidated deep links / `Intent` extras; `WebView` with `setJavaScriptEnabled(true)` + `addJavascriptInterface` on untrusted URLs.
- Sensitive tokens/PII in plaintext `SharedPreferences`, SQLite, external storage, or `Log.d`/`Log.v`.

## 2. How Vulnerabilities Occur
Components with `<intent-filter>` default to `exported="true"` (or are explicitly exported) without caller permission checks; developers store auth tokens in standard `SharedPreferences` instead of `EncryptedSharedPreferences` / Android Keystore, or enable cleartext HTTP for local testing and ship it.

## 3. Realistic Attacker Scenarios
A malicious app on the same device sends a crafted `Intent` to an exported internal activity or reads unencrypted tokens from `SharedPreferences` on a rooted/backed-up test device.

## 4. Affected Technologies and Components
- Native Android (Kotlin/Java), `AndroidManifest.xml`, `network_security_config.xml`, `SharedPreferences`, Room/SQLite, `WebView`, Flutter (`android/`), React Native (`android/`).

## 5. Safe, Authorized Testing Procedures
- **Scope:** Owned source code, Android Emulator, and authorized debug/test builds with synthetic accounts/data only.
- **Setup & Cleanup:** Inspect `AndroidManifest.xml`, `build.gradle`, and storage/network code; in a local emulator test build, verify exported components reject unauthorized intents. Never test production apps or real user data.

## 6. Expected Secure Behavior
Non-launcher components set `android:exported="false"` (or enforce signature permissions); `allowBackup="false"` and `debuggable="false"` in release; `usesCleartextTraffic="false"`; secrets use Android Keystore / `EncryptedSharedPreferences`; `WebView` restricts `file://` access and untrusted JS bridges.

## 7. Reliable Detection Methods
- Static inspection of `AndroidManifest.xml`, `network_security_config.xml`, `build.gradle`, and MobSF static scan (when available).

## 8. Finding Verification
- **Suspected Weakness vs. Evidence vs. Exploitation:** `android:allowBackup="true"` or `usesCleartextTraffic="true"` in `AndroidManifest.xml` is *verified evidence* of insecure manifest configuration.

## 9. Framework-Specific Remediation
- **Native Android:** Set `android:exported="false"`, `android:allowBackup="false"`, `usesCleartextTraffic="false"`, and use `EncryptedSharedPreferences` backed by Android Keystore.
- **Flutter / React Native:** Use `flutter_secure_storage` / `react-native-keychain` and harden `android/app/src/main/AndroidManifest.xml`.

## 10. Regression Tests
Add unit/instrumentation tests verifying `AndroidManifest.xml` release flags (`debuggable=false`, `allowBackup=false`) and encrypted storage usage.

## 11. Post-Fix Verification
Re-run manifest/static checks and instrumentation tests; confirm insecure flags and plaintext storage are removed.

## 12. False-Positive Possibilities
- Launcher `MainActivity` or intentional `VIEW` deep-link activity that properly validates incoming `Intent` URIs.

## 13. Limitations and Untested Scenarios
- Runtime hooking, device-specific Keystore hardware backing, and MobSF binary analysis are `NOT TESTED` without a built APK/AAB and emulator.
