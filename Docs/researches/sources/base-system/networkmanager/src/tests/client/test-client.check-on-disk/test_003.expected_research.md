# Research: sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_003.expected

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_003.expected`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_003.expected/chunk-5ba77cc6114e-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_003.expected/chunk-5ba77cc6114e-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_003.expected/chunk-5ba77cc6114e-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_003.expected/chunk-5ba77cc6114e-00004-of-00005_research.md` |
| 5 | 1048576-1188789 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_003.expected/chunk-5ba77cc6114e-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5ba77cc6114e-00001-of-00005`

### `src/tests/client/test-client.check-on-disk/test_003.expected` (chunk `00001/00005`)

**Purpose**
- Golden-output fixture for `src/tests/client/test-client.py:test_003()`.
- Captures exact `nmcli` CLI behavior (`stdout`/`stderr`/`returncode`) across many command forms, including localized output (`C` and `pl_PL.UTF-8`).

**Important symbols/configuration observed**
- Command driver token: `$NMCLI`.
- Test record schema repeats: `size`, `location`, `cmd`, `lang`, `returncode`, `stdout|stderr`.
- Stable placeholder tokens for nondeterministic values: `UUID-...-REPLACED...`.
- Key profiles created/queried: `con-1`, `con-xx1`, `con-gsm1`, `con-gsm2`, `con-gsm3`, `ethernet`.
- Key devices: `eth0`, `eth1`, `wlan0`, `wlan1` (including duplicate `wlan1` rows in device status output).
- Key flags/forms under test:
  - Listing/filtering: `con`, `con s`, `-f ALL`, `-f UUID,TYPE`, `--active`, `-a`, `-act`
  - Machine-friendly output: `-g all`, `-t`
  - UX/output modes: `--color yes`, `--pretty`
  - Completion: `--complete-args`
  - Device views: `dev status`, `dev show <ifname>`
- Error-path validation: `nmcli -f ALL dev s eth0` returns code `2` with localized invalid-argument error text.

**Dependencies and assumptions**
- Depends on NetworkManager CLI semantics and formatting (`nmcli`).
- Depends on i18n catalogs for Polish translations (`tak/nie`, `aktywowano`, `nieznane`, etc.).
- Depends on deterministic simulated network/device state from the test harness.
- Depends on D-Bus object paths being stable in pattern (e.g. `/org/freedesktop/NetworkManager/ActiveConnection/N`).

**Integration role**
- Acts as regression oracle for parser/formatter behavior in `nmcli`:
  - column/table output,
  - detailed key-value output,
  - terse output stability across locale,
  - active-connection multi-row behavior (same profile active on `eth0` and `eth1`).

**Notable behavioral coverage in this chunk**
- Connection creation and listing, including GSM APN edge values:
  - `xyz.con-gsm1` -> quoted value
  - empty APN (`''`) -> shown as `--` in full output
  - single-space APN (`' '`) -> shown as `""`/space-sensitive in terse output
- Activation on two interfaces with same profile UUID, including transitional state (`deactivating`) and colorized rows.
- Lookup by active-connection D-Bus path (`nmcli c s /org/.../ActiveConnection/1`).
- Locale-sensitive vs locale-insensitive surfaces:
  - human-readable fields translated,
  - `-g all`/terse field content largely language-neutral.

**Risks / brittleness**
- High fragility to formatting drift (column widths, headers, section titles, pretty separators).
- Locale-string changes can break expectations without functional regressions.
- Ordering/race sensitivity around activation/deactivation state snapshots.
- ANSI color escape expectations are terminal/implementation sensitive.
- Duplicate device names (`wlan1`) and multi-active same profile may be environment-specific.

**Study notes**
- This is only chunk `1/5`; end of chunk cuts off mid-record (`--pretty con s ethernet`), so later assertions/teardown context are not visible here.
- For maintenance, separate “semantic expectations” (state/fields) from presentation-heavy expectations where possible to reduce churn.

### Chunk 2: `chunk-5ba77cc6114e-00002-of-00005`

### `test_003.expected` (chunk `00002/00005`, bytes `262144-524288`)

**Purpose**
- This chunk is a golden-output fixture for `src/tests/client/test-client.py:test_003()`, capturing expected `nmcli` output across many command/format/locale combinations.
- It validates presentation-layer behavior, not just data: headings, tables, field order, localized labels, and ANSI color escapes.

**Important symbols / configuration observed**
- Per-command metadata blocks:
  - `location: ...test_003()/105..171`
  - `cmd: $NMCLI ...`
  - `lang: C` and `lang: pl_PL.UTF-8`
  - `returncode: 0`, `stdout: ... bytes`
- Command variants covered:
  - `con s ethernet`, `c s /org/.../ActiveConnection/1`, `dev show eth0`
  - modes: `--pretty`, `--terse`, `--mode tabular`
  - field filters: `-f ALL`, `-f UUID,TYPE`, `-f all`
  - color toggles: `--color yes`
- Core data groups repeatedly asserted:
  - `connection.*`, `802-3-ethernet.*`, `ipv4.*`, `ipv6.*`, `proxy.*`
  - active sections: `GENERAL.*` with DBus paths
  - device sections: `CAPABILITIES.*`, `INTERFACE-FLAGS.*`, `WIRED-PROPERTIES.*`, `IP4/IP6`, `DHCP6`
- Sanitized placeholders appear (`UUID-...-REPLACED...`) while many other values are concrete (IPs/routes).

**Dependencies / coupling**
- Depends on `nmcli` output contracts from NetworkManager client.
- Depends on locale catalogs (`C` vs `pl_PL.UTF-8`) and translation strings.
- Depends on ANSI color code behavior (`\x1b[31m`, `\x1b[32m`).
- Coupled to D-Bus object path formatting and connection/device state strings.

**Integration role**
- Acts as expected output for a matrix of CLI invocations in one scenario (`test_003`), likely regression coverage for:
  - localization boundaries,
  - formatting modes,
  - active connection rendering when one profile maps to two active entries (`eth1 activated`, `eth0 deactivating`),
  - structured vs terse output stability.

**Risks**
- Highly brittle to harmless upstream changes:
  - column width/alignment, wording tweaks, translation updates, ANSI handling.
- Runtime-state sensitivity:
  - transitional state `deactivating` can race in real systems.
- Fixture maintenance burden:
  - many near-duplicate blocks increase churn and review difficulty.
- Chunk is partial (starts/ends mid-content), so full scenario continuity must be checked in adjacent chunks.

**Study notes**
- `--terse` output appears largely locale-invariant (canonical tokens like `yes/no`), while `--pretty`/tabular headings and state words are localized.
- Same profile UUID appears twice in active list, confirming test coverage for multi-active representation during handover/deactivation.
- Device snapshot intentionally includes rich IP/DHCP/CLAT fields to ensure wide-field formatting survives across all output modes.

### Chunk 3: `chunk-5ba77cc6114e-00003-of-00005`

## `test_003.expected` (chunk `00003/00005`) — `src/tests/client/test-client.check-on-disk`

### Purpose
This chunk is a golden-output fixture for `src/tests/client/test-client.py:test_003()`, validating `nmcli` output formatting and content across:
- output modes: `tabular`, `multiline`
- style flags: `--terse`, `--pretty`, `--color yes`
- field sets: `-f ALL`, `-f UUID,TYPE`
- locales: `C` and `pl_PL.UTF-8`
- objects: connection list, connection details (`con s ethernet`), active connection by D-Bus path, and device details (`dev show eth0`)

### Important symbols and configuration observed
- Connection/profile IDs and UUID placeholders:
  - `ethernet` / `UUID-ethernet-REPLACED-...`
  - `con-1`, `con-gsm1/2/3`, `con-xx1`
- D-Bus object paths:
  - Settings: `/org/freedesktop/NetworkManager/Settings/Connection/{1..6}`
  - Active: `/org/freedesktop/NetworkManager/ActiveConnection/{1,2}`
  - Device: `/org/freedesktop/NetworkManager/Devices/1`
- On-disk profile files:
  - `/etc/NetworkManager/system-connections/*`
- Active-state nuance:
  - Same profile appears active on two devices (`eth1=activated`, `eth0=deactivating`)
- Locale-sensitive tokens in non-terse output:
  - `yes/no/never/activated/deactivating` vs Polish `tak/nie/nigdy/aktywowano/dezaktywowanie`
- ANSI color expectations:
  - Escape-coded colored rows/fields for active entries in `--color yes` output
- Structured field defaults repeatedly asserted:
  - `-1 (default)`, `0 (default)`, `0 (unspec)`, `0x0 (none/default)`, etc.

### Dependencies
- `nmcli` rendering logic (field printers, mode formatters, colorizer)
- NetworkManager D-Bus state model (profiles, active connections, devices)
- i18n catalogs for Polish locale
- Test harness command matrix in `test-client.py:test_003()`

### Integration role
This fixture acts as a regression oracle for client CLI behavior, ensuring:
- stable field order/content across modes
- correct localization boundaries
- proper ANSI coloring behavior
- consistent serialization of active/deactivating connection state and device data

### Risks
- High brittleness to cosmetic output changes (spacing, headings, separators, translated strings).
- Flakiness risk around transient state ordering (`activated` vs `deactivating`) and duplicate profile rows for multi-activation scenarios.
- Locale/catalog updates can break expected text without semantic regressions.
- ANSI color escape expectations can fail if color policy or terminal-detection logic changes.

### Study notes
- `--terse` outputs are effectively locale-stable/machine-oriented here, while `--pretty`/human-readable outputs are localized.
- `con s ethernet` includes both profile settings and active-connection `GENERAL.*` blocks; duplicated `GENERAL` sections represent multiple active instances.
- `dev show eth0` asserts rich IP/DHCP/route/DNS/WINS/CLAT content plus available connection mapping, indicating this test also guards deep field serialization, not just headers.

### Chunk 4: `chunk-5ba77cc6114e-00004-of-00005`

## CHUNK Notes: `src/tests/client/test-client.check-on-disk/test_003.expected` (chunk `00004/00005`)

### Purpose
This chunk is a golden-output snapshot for `test-client.py:test_003()`, validating `nmcli` output formatting and content across many command variants. It checks that the same underlying NetworkManager state is rendered correctly under different `--mode`, `--pretty`, `--terse`, `--color`, `-f`, and locale settings.

### Important symbols / configuration captured
- Command matrix under test:
  - `con` / `c s` (connection/profile and active-connection views)
  - `dev show eth0`
  - Modes: `multiline`, `tabular`, implicit default
  - Output styles: `--pretty`, `--terse`, `--color yes`, combinations
  - Field filters: `-f ALL`, `-f UUID,TYPE`, `-f all`
  - Locales: `lang: C` and `lang: pl_PL.UTF-8`
- Stable placeholder tokens: `UUID-...-REPLACED...`, fixed DBus paths, fixed interface names (`eth0`, `eth1`), and deterministic IP/DNS/route payloads.
- Behavioral assertions visible in output:
  - One profile name (`ethernet`) appears as two active rows (eth0 deactivating, eth1 activated).
  - `con s ethernet` fails with return code `10` (“no such connection profile”), while querying active connection by DBus path succeeds.
  - Colorized output adds ANSI sequences only where expected.
  - Localization affects labels/messages (`yes/no` vs `tak/nie`, English vs Polish headers/errors), while terse machine-like payloads remain largely language-agnostic.

### Dependencies
- NetworkManager + `nmcli` CLI behavior and formatting contracts.
- Test harness around `src/tests/client/test-client.py` that records command, locale, return code, and stdout/stderr blocks.
- Locale availability (`pl_PL.UTF-8`) and terminal color handling.
- Deterministic mock/state provisioning for device and IP data.

### Integration role
This expected file is the regression oracle for client-facing CLI rendering. It protects compatibility of:
- human-readable output (headers, translated text, spacing),
- machine-parsable output (terse/tabular delimiters/escaping),
- error semantics and exit codes,
- active-connection/profile resolution behavior.

### Risks and brittleness
- Highly snapshot-sensitive: spacing, wording, translation updates, ANSI styling changes, or field order shifts can break tests without semantic regressions.
- Locale-dependent assertions are fragile to gettext/catalog updates.
- Repeated near-duplicate blocks increase maintenance overhead and make real regressions harder to spot.
- Multi-active same-profile behavior (`ethernet` on two devices) may be timing/state sensitive if fixture setup drifts.
- Special marker `<invisible>` / `<niewidoczne>` indicates edge-case rendering that can regress silently if normalization changes.

### Study notes
- Treat this as a formatting/contract test, not a networking correctness test.
- When updating `nmcli` output logic, diff by command family (`con`, `c s`, `dev show`) and by mode/locale separately.
- Pay attention to exit code `10` paths and to DBus-path-based queries; both are explicitly exercised here.
- Validate ANSI escape handling and terse escaping (`\:` in IPv6/tabular terse) before touching parser-facing output logic.

### Chunk 5: `chunk-5ba77cc6114e-00005-of-00005`

### `src/tests/client/test-client.check-on-disk/test_003.expected` (chunk `00005/00005`)

**Purpose**
- Golden-output tail for `test-client.py:test_003()` validating `nmcli` rendering across output modes, locales, color, and field selections.
- Confirms both success paths (`returncode: 0`) and expected failure path (`returncode: 10` for nonexistent profile `ethernet` in `con s ethernet`).

**Important symbols / configuration exercised**
- Command variants:
  - `--mode tabular|multiline`
  - `--pretty`, `--terse`, `--color yes`
  - `-f ALL`, `-f UUID,TYPE`, `dev show eth0`, `c s <ActiveConnection path>`, `con`
- Locale matrix: `lang: C` and `lang: pl_PL.UTF-8`.
- Key fixture identities:
  - Connection/profile paths: `/org/freedesktop/NetworkManager/Settings/Connection/{1..6}`
  - Active paths: `/org/freedesktop/NetworkManager/ActiveConnection/{1,2}`
  - Profiles: `ethernet`, `con-1`, `con-gsm{1,2,3}`, `con-xx1`.
- Colorized ANSI segments (`\x1b[31m`, `\x1b[32m`) expected in colored output.

**Dependencies**
- `nmcli` output contract (formatting, field names, type strings, separators).
- NetworkManager D-Bus object model (device/connection/active-connection paths).
- Locale catalog coverage for Polish strings (e.g., `tak/nie`, localized headers/status text).
- Deterministic test fixture data for interface/IP/route/DHCP payloads and profile set.

**Integration role**
- Acts as strict expected transcript for snapshot-style assertions in `src/tests/client/test-client.py` around steps `372..439`.
- Verifies consistency between mode/format combinations and locale behavior, including where terse output remains effectively locale-neutral.
- Ensures CLI behavior around active-connection introspection and nonexistent-profile errors remains stable.

**Risks / brittleness**
- Highly brittle to cosmetic changes: spacing, headers, separators, ANSI coloring, translated wording, and type naming (`ethernet` vs `802-3-ethernet` in terse sections).
- Sensitive to ordering of routes/DNS/options and ordering of connection entries.
- Depends on exact D-Bus object numbering and fixture state (`eth0` deactivating, `eth1` activated), which can break if setup logic shifts.

**Study notes**
- This chunk emphasizes **formatting matrix coverage** more than business logic.
- A notable invariant: `con s ethernet` fails even though `NAME: ethernet` appears in list output, implying command resolution semantics differ from displayed active entries.
- If touching nmcli formatter/localization/type-label code, expect broad expected-file updates in this region.
