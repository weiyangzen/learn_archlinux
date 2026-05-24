# Research: sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_daemon_not_running.expected

Source group: `group-004157-40264b20d998`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `test_001.expected`
**Purpose**
- Golden-output fixture for `test-client.py:test_001()`, validating baseline `nmcli` behavior across success/error paths, locales (`C`, `pl_PL.UTF-8`), and output formatting modes.

**Important symbols/configuration**
- Commands: bare `$NMCLI`, invalid subcommand (`bogus`), missing device lookup (`d show wlan0`), and `general permissions`.
- Formatting matrix: `--mode {tabular,multiline}`, `--pretty`, `--terse`, `--color yes`, plus combinations.
- Exit codes asserted: `0` (success), `2` (usage/argument error), `10` (device not found).
- Permission keys under test: `org.freedesktop.NetworkManager.*` (e.g., `network-control`, `reload`, `wifi.scan`).
- Locale-sensitive value strings (`yes/no/unknown` vs `tak/nie/nieznane`) and ANSI color escapes for affirmative/negative values.

**Dependencies**
- `nmcli` CLI formatting/rendering layer.
- NetworkManager permission reporting API surface.
- i18n catalogs (Polish translations) and terminal colorization logic.

**Integration role**
- Acts as regression guard for human-readable and machine-oriented outputs, ensuring stable CLI contracts for scripts/users across locale and format combinations.

**Risks**
- Highly brittle to harmless UI/text tweaks (spacing, headers, punctuation, translation updates, ANSI changes).
- Locale-dependent expectations can fail if translation strings change upstream.
- Permissions list/order changes in daemon/policy can cascade many fixture diffs.

**Study notes**
- Distinguish which modes are intended for parsing (`--terse`) vs presentation (`--pretty`).
- Observe that terse output keeps canonical `yes/no/unknown` even in Polish locale for some forms, important for script compatibility assumptions.

---

## `test_002.expected`
**Purpose**
- Golden fixture for `test-client.py:test_002()`, covering device, Wi-Fi AP, and connection listing/detail output in `C` and `pl_PL.UTF-8`.

**Important symbols/configuration**
- Device listing commands: `d`, `-f all d`, bare `$NMCLI`.
- AP details via `d show wlan0` with `-f AP`, modes `multiline/tabular`, `-p` (pretty), `-t` (terse).
- Wi-Fi scan table: `-f ALL d wifi` includes SSID/SSID-HEX/BSSID/security flags/frequencies/DBus paths.
- Connection inspection: `c`, `c s con-1` with many `connection.*` properties and defaults.

**Dependencies**
- Mock/simulated NM device/AP inventory exposed by test harness.
- Output formatters, unit/localization rendering (`Mbit/s` vs localized `Mb/s`, translated state words).
- DBus-path formatting for devices/APs.

**Integration role**
- End-to-end CLI snapshot of common read operations (inventory + detailed introspection), protecting both tabular UX and script-facing terse forms.

**Risks**
- Includes dynamic-looking fields in real environments (MACs, AP ordering, signal levels), so fixture stability depends on deterministic test backend.
- Duplicate `wlan1` entries indicate edge-case device naming; downstream assumptions of unique names may break.
- Column-width/label translation changes can cause broad snapshot churn.

**Study notes**
- Compare `d show wlan0` vs `d wifi`: first is per-device AP-focused view, second is broader Wi-Fi listing with richer security metadata.
- `SSID-HEX` and escaped separators in terse output are key for parser correctness tests.

---

## `test_005.expected`
**Purpose**
- Fixture for `test-client.py:test_005()` validating connection creation success plus route/gateway reachability warning behavior.

**Important symbols/configuration**
- Command adds ethernet profile with manual IPv4, gateway, and static route:
  - `ipv4.method manual`
  - `ipv4.addresses 192.168.1.1/24`
  - `ipv4.gateway 192.168.2.1`
  - `ipv4.routes '192.168.4.4 192.168.4.1'`
- Expects `returncode: 0` with success message and warning on stderr.
- Warning text documents current auto-add of on-link routes and future behavior change.

**Dependencies**
- nmcli connection editor/validator and route reachability checks.
- Warning emission policy from NetworkManager/nmcli.

**Integration role**
- Guards UX contract where command succeeds but signals problematic topology, preventing silent misconfiguration.

**Risks**
- Warning wording is policy-sensitive and likely to change when the hinted future behavior lands.
- Tests asserting exact warning text are fragile across minor messaging edits.

**Study notes**
- This is a semantic warning test, not just syntax validation; keep an eye on future defaults around gateway/on-link handling.

---

## `test_daemon_not_running.expected`
**Purpose**
- Fixture for `test-client.py:test_daemon_not_running()` verifying client behavior when NetworkManager daemon is unavailable.

**Important symbols/configuration**
- Command: `$NMCLI c`
- Expected failure: `returncode: 8`, stderr `Error: NetworkManager is not running.`

**Dependencies**
- nmcli daemon-connection bootstrap path and standardized error code mapping.

**Integration role**
- Ensures clear, deterministic failure mode for service-down scenarios.

**Risks**
- Error-code or message normalization changes can break dependent automation that keys on this exact response.

**Study notes**
- Useful baseline for distinguishing “daemon absent” from generic DBus/transport failures in higher-level tooling.

---

## `test_offline.expected`
**Purpose**
- Fixture for `test-client.py:test_offline()` validating `--offline` behavior: what works, what is rejected, and how generated keyfile output looks.

**Important symbols/configuration**
- Online failure path: `$NMCLI g` returns parse-related NMClient creation error (`very:invalid` address element).
- Offline success: `--offline c add ...` emits keyfile-like profile blocks (`[connection]`, `[ipv4]`, `[ipv6]`, `[proxy]`).
- Offline unsupported commands (`c show`, `g`, bare `--offline`) return code `2` with `command doesn't support --offline mode`.
- 802.1x handling:
  - direct password included when provided.
  - `802-1x.password-flags agent-owned` maps to `password-flags=1`.
- Completion path: `--complete-args --offline conn modify ipv6.ad` suggests `ipv6.addresses`, `ipv6.addr-gen-mode`.

**Dependencies**
- Offline parser/serializer path in nmcli.
- Keyfile schema generation and secret-flag encoding.
- Argument completion subsystem aware of offline context.

**Integration role**
- Protects non-daemon workflows (profile generation/editing without running NM) and prevents unsupported command misuse.

**Risks**
- Serialized key ordering/default fields are snapshot-sensitive.
- Secret material display semantics may evolve (security hardening could change output).
- Exact error text for unsupported offline commands may churn.

**Study notes**
- Good reference for expected offline-capable command surface and for mapping CLI properties to keyfile representation.

---

## `test_version_warn.expected`
**Purpose**
- Fixture for `test-client.py:test_version_warn()` validating warning emission when `nmcli` and NetworkManager versions differ.

**Important symbols/configuration**
- Command: `$NMCLI c`
- Expected `returncode: 0`, empty stdout line, warning on stderr:
  - `nmcli (X.Y.Z) and NetworkManager (A.B.C) versions don't match...`
- Same warning text in both `C` and `pl_PL.UTF-8` entries.

**Dependencies**
- Version negotiation/check between client binary and daemon.
- Warning channel behavior (stderr, non-fatal).

**Integration role**
- Ensures operational visibility of mixed-version deployments without failing routine commands.

**Risks**
- Warning format/text changes can create brittle diffs.
- If localization is introduced later for this warning, current same-text locale assumption will break.

**Study notes**
- Confirms this condition is advisory only (exit code remains success), relevant for scripting behavior.

