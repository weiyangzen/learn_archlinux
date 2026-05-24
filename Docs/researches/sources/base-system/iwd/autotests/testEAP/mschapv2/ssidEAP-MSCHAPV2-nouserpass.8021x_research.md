# Research: sources/base-system/iwd/autotests/testEAP/mschapv2/ssidEAP-MSCHAPV2-nouserpass.8021x

Source group: `group-003406-39e129a925a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/autotests/testEAP/mschapv2/ssidEAP-MSCHAPV2-hash.8021x`
- **Purpose**: Test fixture for MSCHAPv2 EAP auth using a precomputed password hash instead of cleartext password.
- **Important symbols/config**:
  - `[Security]`
  - `EAP-Method=MSCHAPV2`
  - `EAP-Identity=mschapv2@example.com`
  - `EAP-Password-Hash=a4f49c406510bdcab6824ee7c30fd852`
  - `[Settings] AutoConnect=false`
- **Dependencies**: iwd `.8021x` profile parser, EAP-MSCHAPv2 implementation, autotest harness that loads this profile.
- **Integration role**: Covers credential path where hash-based secret is provided; complements cleartext and missing-credential cases.
- **Risks**:
  - Hardcoded credential material in test data (acceptable for fixtures, but still sensitive pattern).
  - If hash format expectations change, this fixture can silently become invalid.
- **Study notes**: Useful for verifying precedence/acceptance of `EAP-Password-Hash` vs `EAP-Password`.

### FILE: `sources/base-system/iwd/autotests/testEAP/mschapv2/ssidEAP-MSCHAPV2-nopass.8021x`
- **Purpose**: Negative/edge fixture for MSCHAPv2 with identity present but no password/hash.
- **Important symbols/config**:
  - `EAP-Method=MSCHAPV2`
  - `EAP-Identity=mschapv2@example.com`
  - No `EAP-Password` / no `EAP-Password-Hash`
  - `AutoConnect=false`
- **Dependencies**: Same parser/auth stack; test logic must assert expected failure or prompt behavior.
- **Integration role**: Validates handling of incomplete credentials when username exists.
- **Risks**:
  - Ambiguity if runtime supports external secret agents; test must pin expected behavior clearly.
- **Study notes**: Pair with full-credential profile to isolate missing-secret validation path.

### FILE: `sources/base-system/iwd/autotests/testEAP/mschapv2/ssidEAP-MSCHAPV2-nouserpass.8021x`
- **Purpose**: Minimal negative fixture: MSCHAPv2 method set, but neither identity nor secret provided.
- **Important symbols/config**:
  - `EAP-Method=MSCHAPV2`
  - Missing `EAP-Identity`
  - Missing `EAP-Password` / `EAP-Password-Hash`
  - `AutoConnect=false`
- **Dependencies**: Config validation and EAP setup checks in iwd/autotest flow.
- **Integration role**: Tests earliest validation boundary for mandatory MSCHAPv2 credential fields.
- **Risks**:
  - If validation is deferred too late, failure mode may vary and make tests flaky.
- **Study notes**: Distinct from `nopass` by removing identity too, so it targets stricter “missing principal + secret” behavior.

### FILE: `sources/base-system/iwd/autotests/testEAP/mschapv2/ssidEAP-MSCHAPV2.8021x`
- **Purpose**: Baseline positive fixture for MSCHAPv2 using cleartext password.
- **Important symbols/config**:
  - `EAP-Method=MSCHAPV2`
  - `EAP-Identity=mschapv2@example.com`
  - `EAP-Password=Password`
  - `AutoConnect=false`
- **Dependencies**: iwd MSCHAPv2 auth path, parser, and test AP/RADIUS setup expected by autotests.
- **Integration role**: Canonical “valid credentials” control case; reference for expected successful auth behavior.
- **Risks**:
  - Cleartext password in repo fixture (common in tests, but should stay isolated to non-production data).
- **Study notes**: Serves as baseline when comparing with hash-based and missing-credential variants to confirm error classification and config parsing behavior.

