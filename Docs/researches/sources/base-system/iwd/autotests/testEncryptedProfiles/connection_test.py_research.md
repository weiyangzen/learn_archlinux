# Research: sources/base-system/iwd/autotests/testEncryptedProfiles/connection_test.py

Source group: `group-003412-7db81a401bcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testEncryptedProfiles/connection_test.py`
- **Purpose**: End-to-end autotest suite verifying iwd profile encryption behavior for PSK networks across multiple lifecycle paths: plaintext import, agent-created profile, invalid profile rewrite, decryption failure handling, and runtime profile addition.
- **Important symbols/config**:
  - `Test.profile_is_encrypted(profile)`: heuristic check that `/tmp/iwd/<profile>` no longer contains `Passphrase`.
  - `validate(wd)`: shared connect/disconnect flow against `ssidCCMP`; asserts `NetworkType.psk`.
  - Test cases: `test_new_profile`, `test_agent_profile`, `test_invalid_profile_rewritten`, `test_decryption_failure`, `test_runtime_profile`.
  - Class setup sets `CREDENTIALS_DIRECTORY=/tmp`; teardown clears iwd storage.
- **Dependencies**:
  - Local test util module `iwd` (`IWD`, `PSKAgent`, exception types, wait helpers).
  - Runtime files under `/tmp/iwd`.
  - External AP config/network fixtures (`ssidCCMP.conf`, `ssidCCMP.psk`).
- **Integration role**: Behavioral guardrail for `SystemdEncrypt` + credential-based profile encryption/decryption in iwd, including DBus-driven connection state transitions.
- **Risks / issues**:
  - `test_runtime_profile`: `profile.replace(...)` result is not assigned/written back, so corruption step is effectively a no-op.
  - `os.system('echo "%s" > ...')` for file writes is shell-fragile; safer direct file I/O would reduce quoting risk.
  - Encryption check is string-based (`Passphrase` absent) and may miss malformed-but-unencrypted edge cases.
  - Timing sensitivity (`sleep(1)`, rapid start/stop comment) can cause flaky behavior across slower/faster environments.
- **Study notes**:
  - Conditions are passed as strings to `wait_for_object_condition`, implying evaluated expressions in helper layer.
  - The suite validates both migration (plaintext -> encrypted) and resilience (bad encrypted blobs excluded from known networks).

### `sources/base-system/iwd/autotests/testEncryptedProfiles/hw.conf`
- **Purpose**: Testbed topology/control for this autotest.
- **Important symbols/config**:
  - `num_radios=2`: requires two radios in harness.
  - `start_iwd=0`: test code is responsible for starting iwd instances.
  - `[HOSTAPD] rad0=ssidCCMP.conf`: AP on radio 0 uses WPA2-PSK CCMP fixture.
- **Dependencies**: Hostapd integration in test harness; availability of radio resources.
- **Integration role**: Defines deterministic RF environment and startup ownership so Python tests can control iwd lifecycle.
- **Risks**:
  - Hard requirement on two radios can limit portability in constrained CI.
- **Study notes**:
  - `start_iwd=0` aligns with explicit `IWD(True)` calls in tests.

### `sources/base-system/iwd/autotests/testEncryptedProfiles/iwd-secret`
- **Purpose**: Credential payload used by iwd encryption mechanism.
- **Important symbols/config**: File content is `secret123`.
- **Dependencies**: Referenced indirectly via `main.conf` (`SystemdEncrypt=iwd-secret`) and credential directory env.
- **Integration role**: Shared secret for encrypting/decrypting stored network profiles.
- **Risks**:
  - Static test secret is fine for fixtures but should never be reused beyond test scope.
- **Study notes**:
  - Works with `CREDENTIALS_DIRECTORY=/tmp`, implying expected lookup path like `/tmp/iwd-secret`.

### `sources/base-system/iwd/autotests/testEncryptedProfiles/main.conf`
- **Purpose**: iwd runtime configuration for encrypted profile support in this test.
- **Important symbols/config**:
  - `[General] SystemdEncrypt=iwd-secret`: enables credential-backed encryption using named secret.
- **Dependencies**: Presence of matching credential file and correct `CREDENTIALS_DIRECTORY`.
- **Integration role**: Switch that activates the behavior this suite is validating.
- **Risks**:
  - Misconfigured credential directory/name yields decryption failures and empty known-network lists.
- **Study notes**:
  - This is the key config link between iwd daemon behavior and the `iwd-secret` fixture.

### `sources/base-system/iwd/autotests/testEncryptedProfiles/ssidCCMP.conf`
- **Purpose**: Hostapd AP definition for target network under test.
- **Important symbols/config**:
  - `ssid=ssidCCMP`, `wpa=2`, `wpa_pairwise=CCMP`.
  - `wpa_passphrase=secret123`.
  - `ieee80211w=2`, `wpa_key_mgmt=WPA-PSK-SHA256` enforces PMF and SHA256 PSK key management.
- **Dependencies**: Hostapd compatibility with PMF-required WPA2-PSK-SHA256 settings.
- **Integration role**: Provides the real connection target used by `validate(wd)` for connection state assertions.
- **Risks**:
  - Strict PMF (`ieee80211w=2`) may expose device/driver compatibility issues in some environments.
- **Study notes**:
  - Security posture is stronger than minimal WPA2-PSK, useful for exercising modern association paths.

### `sources/base-system/iwd/autotests/testEncryptedProfiles/ssidCCMP.psk`
- **Purpose**: Initial plaintext network profile fixture for migration/encryption tests.
- **Important symbols/config**:
  - `[Security] Passphrase=secret123`.
  - `[General] AutoConnect=false`.
- **Dependencies**: Copied into iwd storage by tests (`IWD.copy_to_storage`).
- **Integration role**: Baseline input proving iwd rewrites plaintext credentials into encrypted form.
- **Risks**:
  - Plaintext passphrase on disk is intentional for test setup but security-sensitive by nature.
- **Study notes**:
  - `AutoConnect=false` helps keep connection attempts explicit and test-controlled.

