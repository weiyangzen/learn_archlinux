# Research: sources/base-system/dbus/test/data/valid-config-files/max-match-rules-per-connection.conf.in

Source group: `group-001451-5dea11f8fda5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/dbus/test/data/valid-config-files/.gitignore`
- **Purpose & role:** Keeps generated test configs (mostly expanded from `.conf.in`) out of VCS while preserving templates.
- **Key config/symbols:** Ignores specific filenames like `as-another-user.conf`, `tmp-session.conf`, `systemd-activation.conf`.
- **Dependencies:** Depends on test/build steps that materialize these files.
- **Risks & study notes:** If ignore list drifts from generated outputs, repo can get noisy or accidentally commit generated fixtures.

### `sources/base-system/dbus/test/data/valid-config-files/as-another-user.conf.in`
- **Purpose & role:** System-bus-like config for tests around running as a specific user and rlimit handling.
- **Key config/symbols:** `<type>system</type>`, `<user>@DBUS_USER@</user>`, `<auth>EXTERNAL</auth>`, custom `<listen>@TEST_LISTEN@</listen>`, restrictive default policy (`deny own`, deny method calls, allow signals/replies).
- **Dependencies:** Template substitution for `@DBUS_USER@` and `@TEST_LISTEN@`; D-Bus policy engine semantics.
- **Risks & study notes:** Easy to misread as real system bus config; comments explicitly note collision avoidance and behavioral differences.

### `sources/base-system/dbus/test/data/valid-config-files/basic.conf`
- **Purpose & role:** Broad parser/semantics fixture covering common directives.
- **Key config/symbols:** Multiple `<listen>`, `<includedir>`, `<servicedir>`, `<include ignore_missing="yes">`, default allow policy, many `<limit>` entries, SELinux `<associate>` mappings.
- **Dependencies:** Include path layout (`basic.d`), service dir presence, SELinux-aware builds/tests.
- **Risks & study notes:** Mixes many features in one file; failures may be ambiguous without isolating which directive broke.

### `sources/base-system/dbus/test/data/valid-config-files/check-own-rules.conf`
- **Purpose & role:** Focused policy test for ownership matching behavior.
- **Key config/symbols:** `deny own="*"` with `allow own_prefix="org.freedesktop.ManySystems"` exception.
- **Dependencies:** Name ownership rule ordering and prefix matching implementation.
- **Risks & study notes:** Tests subtle precedence/exception logic; good for regressions in `own` vs `own_prefix`.

### `sources/base-system/dbus/test/data/valid-config-files/count-fds.conf.in`
- **Purpose & role:** Validates policy matching on attached Unix FD counts.
- **Key config/symbols:** `max_fds`/`min_fds` attributes on `deny` send/receive rules for specific object paths.
- **Dependencies:** `@TEST_LISTEN@`; runtime support for FD-passing and FD-count rule evaluation.
- **Risks & study notes:** Platform variance around FD passing can affect reproducibility.

### `sources/base-system/dbus/test/data/valid-config-files/debug-allow-all-sha1.conf.in`
- **Purpose & role:** Debug-pipe test bus requiring cookie-SHA1 auth.
- **Key config/symbols:** `listen debug-pipe:name=test-server`, extra `@TEST_LISTEN@`, `auth DBUS_COOKIE_SHA1`, permissive default policy.
- **Dependencies:** Debug transport support; `@DBUS_TEST_DATA@/valid-service-files`; auth mechanism availability.
- **Risks & study notes:** SHA1 path is legacy-sensitive and environment-dependent; useful for auth compatibility regression checks.

### `sources/base-system/dbus/test/data/valid-config-files/debug-allow-all.conf.in`
- **Purpose & role:** Debug-pipe bus with intentionally permissive access for transport-focused tests.
- **Key config/symbols:** Debug-pipe + test listen address, service dir substitution, allow-all default policy.
- **Dependencies:** Same transport/data dependencies as SHA1 variant minus auth constraint.
- **Risks & study notes:** Overly permissive by design; should stay test-only.

### `sources/base-system/dbus/test/data/valid-config-files/entities.conf`
- **Purpose & role:** Parser fixture ensuring XML entity decoding works in values/attributes.
- **Key config/symbols:** Escaped sequences in `listen`, `includedir`, `servicedir`, `ignore_missing`, `policy context`.
- **Dependencies:** XML parser/entity handling in config loader.
- **Risks & study notes:** Good canary for parser hardening; ensures entity normalization doesn’t alter semantics unexpectedly.

### `sources/base-system/dbus/test/data/valid-config-files/finite-timeout.conf.in`
- **Purpose & role:** Forces short method-reply timeout behavior in tests.
- **Key config/symbols:** Session bus template with permissive policy plus `limit reply_timeout=100`.
- **Dependencies:** `@TEST_LISTEN@`; timeout enforcement path.
- **Risks & study notes:** Time-based tests can be flaky under load/CI jitter.

### `sources/base-system/dbus/test/data/valid-config-files/forbidding.conf.in`
- **Purpose & role:** Exercises deny rules across interface, broadcast/unicast flags, receive filters, and bug regression case.
- **Key config/symbols:** Global allow baseline then targeted denies (`send_interface`, `send_broadcast`, `receive_interface/member`), plus alternate spellings to test equivalence.
- **Dependencies:** Rule matcher correctness for send vs receive and broadcast flag logic.
- **Risks & study notes:** Dense policy interactions; useful for precedence/order regression detection (includes dbus#457 repro note).

### `sources/base-system/dbus/test/data/valid-config-files/incoming-limit.conf.in`
- **Purpose & role:** Validates incoming-byte quota enforcement.
- **Key config/symbols:** `max_incoming_bytes=1` with very high `max_replies_per_connection` to avoid confounding limits.
- **Dependencies:** Byte-accounting path in broker.
- **Risks & study notes:** Extremely low limit can trigger failures early; intentionally isolates incoming-byte behavior.

### `sources/base-system/dbus/test/data/valid-config-files/limit-containers.conf.in`
- **Purpose & role:** Baseline session config likely paired with tests that set/inspect container-related limits externally.
- **Key config/symbols:** Only session type, listen placeholder, permissive policy; no explicit `<limit>`.
- **Dependencies:** `@TEST_LISTEN@`; external test harness context.
- **Risks & study notes:** Filename implies container-limit semantics, but file itself is minimal; interpretation depends on surrounding tests.

### `sources/base-system/dbus/test/data/valid-config-files/listen-autolaunch-win.conf.in`
- **Purpose & role:** Session listen fixture for autolaunch-related behavior (notably Windows-oriented by name).
- **Key config/symbols:** Session type, `@TEST_LISTEN@`, permissive policy.
- **Dependencies:** Platform/autolaunch handling in harness; template expansion.
- **Risks & study notes:** Content is generic; platform-specific behavior is likely in test code, not config body.

### `sources/base-system/dbus/test/data/valid-config-files/listen-unix-runtime.conf`
- **Purpose & role:** Validates `unix:runtime=yes` listen address parsing/handling.
- **Key config/symbols:** `<listen>unix:runtime=yes</listen>` with session type and permissive policy.
- **Dependencies:** Unix runtime-dir transport support.
- **Risks & study notes:** Unix-specific; unsuitable as cross-platform baseline.

### `sources/base-system/dbus/test/data/valid-config-files/many-rules.conf`
- **Purpose & role:** Stress fixture for complex rule sets and limits across `default` and `mandatory` contexts.
- **Key config/symbols:** Large deny/allow matrix (send/receive/own/prefix/path/type), dual policy contexts, many limits incl. `max_match_rules_per_connection`.
- **Dependencies:** Policy precedence engine, include/service directories, standard session service dir handling.
- **Risks & study notes:** High combinatorial complexity; good regression target but harder to debug due to overlapping constraints.

### `sources/base-system/dbus/test/data/valid-config-files/max-completed-connections.conf.in`
- **Purpose & role:** Caps simultaneously completed connections for limit-enforcement tests.
- **Key config/symbols:** `limit max_completed_connections=3` on permissive session bus.
- **Dependencies:** Connection lifecycle counting logic.
- **Risks & study notes:** Small threshold intentionally induces resource denial scenarios.

### `sources/base-system/dbus/test/data/valid-config-files/max-connections-per-user.conf.in`
- **Purpose & role:** Tests per-UID connection cap enforcement.
- **Key config/symbols:** `limit max_connections_per_user=3`.
- **Dependencies:** User credential mapping and per-user accounting.
- **Risks & study notes:** Behavior varies with how test processes share UID.

### `sources/base-system/dbus/test/data/valid-config-files/max-containers.conf.in`
- **Purpose & role:** Tests container count limit behavior.
- **Key config/symbols:** `limit max_containers=3`.
- **Dependencies:** Container concept support in this D-Bus build/runtime.
- **Risks & study notes:** Feature-specific; can be no-op or unsupported in some environments unless corresponding functionality is enabled.

### `sources/base-system/dbus/test/data/valid-config-files/max-match-rules-per-connection.conf.in`
- **Purpose & role:** Enforces low cap for match-rule registrations per connection.
- **Key config/symbols:** `limit max_match_rules_per_connection=3`.
- **Dependencies:** Match-rule install/accounting path.
- **Risks & study notes:** Sensitive to implicit rules added by tooling/harness.

### `sources/base-system/dbus/test/data/valid-config-files/max-names-per-connection.conf.in`
- **Purpose & role:** Limits owned bus names per connection.
- **Key config/symbols:** `limit max_names_per_connection=4`.
- **Dependencies:** Name ownership registry/accounting.
- **Risks & study notes:** Useful for testing name-churn edge cases and denial correctness.

### `sources/base-system/dbus/test/data/valid-config-files/max-replies-per-connection.conf.in`
- **Purpose & role:** Caps pending replies tracked per connection.
- **Key config/symbols:** `limit max_replies_per_connection=3`.
- **Dependencies:** Method-call/reply bookkeeping.
- **Risks & study notes:** Can expose leak/regression in reply slot cleanup.

### `sources/base-system/dbus/test/data/valid-config-files/minimal.conf`
- **Purpose & role:** Minimal valid bus config parser fixture.
- **Key config/symbols:** Only `<busconfig>` + single `<listen>tcp:port=1234</listen>`.
- **Dependencies:** Core parser accepting sparse config.
- **Risks & study notes:** Good lower-bound validity test; intentionally omits policy/user/type.

### `sources/base-system/dbus/test/data/valid-config-files/multi-user.conf.in`
- **Purpose & role:** Permissive multi-user test bus without service activation.
- **Key config/symbols:** Allow-all policy plus `<servicehelper>/bin/false</servicehelper>` to disable activation path.
- **Dependencies:** `@TEST_LISTEN@`; service helper execution path.
- **Risks & study notes:** Security-relaxed by design; disabling activation avoids privilege/escalation side effects in tests.

### `sources/base-system/dbus/test/data/valid-config-files/pending-fd-timeout.conf.in`
- **Purpose & role:** Tests timeout for pending FD transfer completion.
- **Key config/symbols:** `limit pending_fd_timeout=500` with permissive session baseline.
- **Dependencies:** FD transfer state machine and timeout handling.
- **Risks & study notes:** Timing-sensitive; may need robust test margins to avoid flakiness.

### `sources/base-system/dbus/test/data/valid-config-files/send-destination-prefix-rules.conf.in`
- **Purpose & role:** Deep fixture for `send_destination_prefix` policy semantics, precedence, and composition with interface/member.
- **Key config/symbols:** Two default policies; namespace-wide deny/allow layering, “holes” and redefinitions, neighbor-case names, and interface/member-constrained prefix rules.
- **Dependencies:** Deterministic rule ordering/first-match behavior for prefix and exact-destination rules.
- **Risks & study notes:** Most complex policy file here; ideal for edge-case regressions but difficult to reason about without trace tooling.

### `sources/base-system/dbus/test/data/valid-config-files/standard-session-dirs.conf`
- **Purpose & role:** Validates `standard_session_servicedirs` directive in a compact session-style config.
- **Key config/symbols:** Session type + explicit listen + `<standard_session_servicedirs />`.
- **Dependencies:** Platform/session service-dir resolution logic.
- **Risks & study notes:** Behavior depends on runtime environment and compiled-in defaults.

### `sources/base-system/dbus/test/data/valid-config-files/systemd-activation.conf.in`
- **Purpose & role:** Tests interaction of service directories, standard dirs, and mandatory policy constraints for activation scenarios.
- **Key config/symbols:** Service dir `@DBUS_TEST_DATA@/systemd-activation`, permissive default policy, restrictive mandatory policy with exact and prefix denies plus specific allow exception.
- **Dependencies:** systemd activation test data layout, mandatory policy enforcement, prefix matching.
- **Risks & study notes:** Mandatory policy should override broad defaults; useful for checking security boundary correctness.

### `sources/base-system/dbus/test/data/valid-config-files/tmp-session.conf.in`
- **Purpose & role:** Full-featured temporary session bus template used as realistic high-capacity test session config.
- **Key config/symbols:** Session type, `keep_umask`, listen via `@DBUS_SESSION_BUS_LISTEN_ADDRESS@`, optional external auth token (`@DBUS_SESSION_CONF_MAYBE_AUTH_EXTERNAL@`), permissive policy, very high resource limits.
- **Dependencies:** Multiple substitutions, auth mechanism availability, service dir fixtures, limit parser.
- **Risks & study notes:** Large limits intentionally avoid incidental failures; comments document rationale and 32-bit integer constraints, making this a key reference for expected “practically unlimited” test behavior.

