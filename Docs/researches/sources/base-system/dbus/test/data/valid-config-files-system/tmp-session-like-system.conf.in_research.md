# Research: sources/base-system/dbus/test/data/valid-config-files-system/tmp-session-like-system.conf.in

Source group: `group-001452-a14841e9aaeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `.gitignore` — `sources/base-system/dbus/test/data/valid-config-files-system/.gitignore`
- **Purpose**: Keeps generated test config outputs out of version control.
- **Important symbols/config**: Ignores:
  - `/debug-allow-all-fail.conf`
  - `/debug-allow-all-pass.conf`
  - `/tmp-session-like-system.conf`
- **Dependencies**: Implies build/test-time template expansion from matching `.conf.in` files.
- **Integration role**: Supports clean test-data workflow where templates are committed, generated concrete configs are ephemeral.
- **Risks**: If generation paths/names change, stale generated files could leak into git status.
- **Study notes**: Map each ignored file to its `.in` source to understand test fixture lifecycle.

### `debug-allow-all-fail.conf.in` — `sources/base-system/dbus/test/data/valid-config-files-system/debug-allow-all-fail.conf.in`
- **Purpose**: System-bus test config with intentionally permissive policy, but pointing to **invalid service files** to exercise failure paths.
- **Important symbols/config**:
  - `<listen>debug-pipe:name=test-server</listen>` plus `@TEST_LISTEN@`
  - `<type>system</type>`
  - `<servicehelper>@TEST_LAUNCH_HELPER_BINARY@</servicehelper>`
  - `<servicedir>@DBUS_TEST_DATA@/invalid-service-files-system</servicedir>`
  - Default policy allows all send/receive/own/user.
- **Dependencies**: Template variables (`@TEST_LISTEN@`, `@TEST_LAUNCH_HELPER_BINARY@`, `@DBUS_TEST_DATA@`), D-Bus config DTD, test fixture dir `invalid-service-files-system`.
- **Integration role**: Negative control paired with `debug-allow-all-pass.conf.in`; isolates service-file validity from policy restrictions.
- **Risks**: Extremely open policy is unsafe outside test scope; behavior depends heavily on correct substitution of placeholders.
- **Study notes**: Compare directly against “pass” variant; only service directory changes, which is key for targeted failure testing.

### `debug-allow-all-pass.conf.in` — `sources/base-system/dbus/test/data/valid-config-files-system/debug-allow-all-pass.conf.in`
- **Purpose**: System-bus test config mirroring the fail variant but using **valid service files** to validate success path.
- **Important symbols/config**:
  - Same debug/system listen + helper setup as fail variant.
  - `<servicedir>@DBUS_TEST_DATA@/valid-service-files-system</servicedir>`
  - Fully permissive default policy.
- **Dependencies**: Same placeholder substitution pipeline; depends on `valid-service-files-system` fixtures.
- **Integration role**: Positive control for parser/runtime behavior under no policy restrictions.
- **Risks**: Same test-only permissive-policy risk; false negatives/positives possible if service dirs are mispopulated.
- **Study notes**: Treat pass/fail pair as A/B fixture focused on service activation metadata validity.

### `many-rules.conf` — `sources/base-system/dbus/test/data/valid-config-files-system/many-rules.conf`
- **Purpose**: Broad coverage fixture containing many valid D-Bus config constructs (policies, limits, includes, AppArmor tag).
- **Important symbols/config**:
  - Multi-listen (`unix:path`, `tcp:port`), `<includedir>`, `<include ignore_missing="yes">`
  - Service discovery directives: `<standard_session_servicedirs />`, `<servicedir>/usr/share/foo</servicedir>`
  - Rich policy rules in both `context="default"` and `context="mandatory"` with allow/deny combinations on interface/member/path/own/user/group/type/destination/sender.
  - Additional policy selectors: `group="tty"`, `at_console="true|false"`.
  - Limits: incoming/outgoing/message size/timeouts/connection-count/name-count/match-rule-count.
  - `<apparmor mode="enabled"/>`.
- **Dependencies**: D-Bus daemon parser features, optional AppArmor-related handling, include dir `basic.d`, external file paths.
- **Integration role**: Likely parser/validation regression fixture ensuring many legal syntax/attribute combinations remain accepted.
- **Risks**: Some directives are environment-dependent (`/usr/share/foo`, `basic.d`, AppArmor support), so execution semantics may vary even if parsing succeeds.
- **Study notes**: Useful as a checklist of supported rule attributes and limit names for system-bus style configs.

### `tmp-session-like-system.conf.in` — `sources/base-system/dbus/test/data/valid-config-files-system/tmp-session-like-system.conf.in`
- **Purpose**: Session-bus config intentionally shaped like stricter system-bus policy, with explicit test-suite carve-outs.
- **Important symbols/config**:
  - `<type>session</type>`, `<keep_umask/>`, `<listen>unix:tmpdir=/tmp</listen>`
  - `<servicedir>@DBUS_TEST_DATA@/valid-service-files</servicedir>`
  - Default policy denies `own="*"` and method calls by default, then allows replies/signals/receives and bus access with a targeted deny for `UpdateActivationEnvironment`.
  - Explicit allowances for `org.freedesktop.DBus.TestSuiteEchoService` ownership and method usage.
  - Second `context="default"` policy repeats test-suite allowances.
  - High “effectively infinite” limits plus reply-related limits (`max_replies_per_connection`, `reply_timeout`).
- **Dependencies**: Template substitution for `@DBUS_TEST_DATA@`; relies on echo service fixture semantics in tests.
- **Integration role**: Hybrid fixture to test policy behavior resembling system bus while running as session bus; also stress-tests limit parsing.
- **Risks**: Duplicate default-policy blocks can obscure rule provenance when debugging; high limits are unsafe for production-like hardening assumptions.
- **Study notes**: Track ordering/merge semantics of multiple same-context policy blocks and how explicit deny/allow interactions are resolved by daemon logic.

