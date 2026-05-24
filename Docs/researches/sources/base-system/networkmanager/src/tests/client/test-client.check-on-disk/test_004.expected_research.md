# Research: sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected`
Chunk count: 12

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00001-of-00012_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00002-of-00012_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00003-of-00012_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00004-of-00012_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00005-of-00012_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00006-of-00012_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00007-of-00012_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00008-of-00012_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00009-of-00012_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00010-of-00012_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00011-of-00012_research.md` |
| 12 | 2883584-3010977 | `Docs/researches/chunks/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected/chunk-143c14bccdb5-00012-of-00012_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-143c14bccdb5-00001-of-00012`

### `src/tests/client/test-client.check-on-disk/test_004.expected` (chunk `00001/00012`)

**Purpose**
- Golden-output fixture for `src/tests/client/test-client.py:test_004()`.
- Verifies `nmcli` CLI behavior end-to-end: profile creation/modification, activation, listing, filtering, localization, and field formatting.

**Important symbols/configuration observed**
- `$NMCLI` placeholder command prefix.
- Per-step metadata: `location`, `cmd`, `lang`, `returncode`, `stdout/stderr` sizes.
- Locale coverage: `C` and `pl_PL.UTF-8` for nearly every command.
- Deterministic placeholders: `UUID-...-REPLACED...` and stable D-Bus paths.
- Return-code semantics exercised:
  - `0` success (`con add`, `con up`, show/list commands).
  - `1` validation/runtime failure (e.g., gateway without addresses).
  - `2` parse/argument errors (ambiguous setting names like `ip`, `802`).
- Field-selection/order options under test:
  - `-f ALL`, `-f GENERAL`, `-f VPN`, `-f COMMON`, explicit field lists.
  - `connection show --order na:-active` and `--order active:-na`.
  - `device wifi list` with and without `bssid` filter.

**Dependencies and integration role**
- Depends on NetworkManager CLI output contract (`nmcli`) and D-Bus model (`/org/freedesktop/NetworkManager/...` paths).
- Depends on i18n catalogs (Polish translations for booleans/states/units).
- Depends on deterministic virtual test topology:
  - devices: `wlan0`, `eth0`, `eth1`, and two `wlan1` entries,
  - synthetic AP sets and DHCP/domain data.
- Serves as regression baseline in `check-on-disk` tests to catch CLI output drift.

**Behavioral coverage in this chunk**
- Wi-Fi profile `con-xx1` creation and property edits, including validation errors.
- VPN profile `con-vpn-1` (`openvpn`) creation with parsed `vpn.data`.
- Activation sequence: Wi-Fi then VPN; `GENERAL.STATE` evolves to activated; VPN state evolves from `0 - unknown` to `5 - VPN connected`.
- Device and AP introspection breadth:
  - `con s`, `dev s`, `dev show`, `-f all dev show`, `device wifi list`,
  - LLDP neighbor output for `eth0`,
  - multi-UUID `connection show` query.

**Risks / brittleness**
- High fragility to formatting changes (column spacing/order/units like `Mb/s` vs localized typography).
- Locale text changes can break expected snapshots even when behavior is correct.
- Fixture is sensitive to output-schema evolution (new/renamed fields, reordered sections).
- Duplicate interface names (`wlan1` twice) may expose parser assumptions in consumers.
- Very large snapshot size increases maintenance cost and review noise for minor CLI changes.

**Study notes**
- This is not implementation code; it is an interface contract snapshot.
- Most assertions are output-level, so failures should be triaged as:
  1. real behavior change,
  2. localization/catalog change,
  3. harmless presentation/format drift.
- The chunk ends mid-record (partial file view), so downstream steps may include additional assertions not visible here.

### Chunk 2: `chunk-143c14bccdb5-00002-of-00012`

## `src/tests/client/test-client.check-on-disk/test_004.expected` (chunk `143c14bccdb5-00002-of-00012`)

**Purpose**
- Golden-output fixture for `src/tests/client/test-client.py:test_004()`, validating `nmcli` text output across many command variants.
- This chunk focuses on VPN connection display, device status/show output, Wi‑Fi AP listing/filtering, LLDP listing, and locale behavior (`C` vs `pl_PL.UTF-8`).

**Important symbols / configuration covered**
- Connection/VPN keys: `connection.*`, `vpn.*`, `proxy.*`, `GENERAL.*`, `VPN.*`.
- Device/detail namespaces: `GENERAL.*`, `CAPABILITIES.*`, `INTERFACE-FLAGS.*`, `WIFI-PROPERTIES.*`, `WIRED-PROPERTIES.*`, `IP4.*`, `IP6.*`, `DHCP4.OPTION[*]`, `DHCP6.OPTION[*]`, `CONNECTIONS.*`.
- Wi‑Fi AP table fields: `NAME`, `SSID`, `SSID-HEX`, `BSSID`, `MODE`, `CHAN`, `FREQ`, `RATE`, `SIGNAL`, `BARS`, `SECURITY`, `WPA-FLAGS`, `RSN-FLAGS`, `DBUS-PATH`.
- Localization-sensitive tokens: `yes/no` vs `tak/nie`, `connected/disconnected/activated` vs `połączono/rozłączono/aktywowano`, `unknown` vs `nieznane`, `Infra` vs `Infrastruktura`.
- Formatting modes under test: plain, `--pretty`, `-f <fields>`, `-f all`, aliases (`dev s`, `device show`, `con s`), per-device filters (`wlan0`), and AP filter by `bssid`.

**Dependencies and assumptions visible in this chunk**
- Depends on deterministic mocked NetworkManager state: fixed DBus paths, placeholder UUIDs (`UUID-...-REPLACED...`), synthetic IP/DHCP/AP datasets.
- Depends on `nmcli` output renderer details: section separators, column widths, ordering, and ANSI color escape sequences when `--color yes`.
- Depends on locale catalogs for translated strings and units (including thin/non-breaking space in localized `Mb/s`, `MHz`).
- Depends on multi-device enumeration behavior including duplicate interface name entries (`wlan1` shown twice with distinct DBus paths).

**Integration role in test suite**
- Acts as an exact expected transcript for many `test_004()` invocations (roughly cases `/83`–`/144` in this chunk).
- Verifies consistency between:
  - profile view vs active connection view,
  - `device show` long/short/all-field forms,
  - `wifi list` common/all/custom field sets,
  - locale-specific wording while preserving structural correctness.
- Ensures regression detection for CLI UX contracts, not just semantic data.

**Risks / brittleness**
- High fragility to harmless UI changes: spacing, header titles, separator lines, field ordering, punctuation, translated wording.
- Locale updates can break snapshots without behavior regressions.
- ANSI color code changes and Unicode-space differences can cause false negatives.
- Repeated interface names (`wlan1`) may be misinterpreted by parsers or reviewers if not expecting multi-instance display.

**Study notes**
- Treat this file as a golden snapshot matrix: command variant × locale × field filter.
- When analyzing failures, first classify as data mismatch vs presentation mismatch (translation/formatting/color).
- Key invariants in this chunk: active VPN on `wlan0`, OpenVPN service type, stable DBus/UUID placeholders, consistent AP/security metadata across output forms.

### Chunk 3: `chunk-143c14bccdb5-00003-of-00012`

### CHUNK Notes: `src/tests/client/test-client.check-on-disk/test_004.expected` (bytes 524288–786432)

**Purpose**
- This chunk is a golden-output segment for `test-client.py:test_004()` (`location` markers ~145–197).
- It validates `nmcli --pretty` output for device, Wi-Fi, LLDP, and connection profile/active-connection views, in both `C` and `pl_PL.UTF-8` locales.

**Important symbols/configuration**
- Test metadata blocks: `<<< size / location / cmd / lang / returncode / stdout >>>`.
- Heavy use of field filters:
  - `-f all`, `-f COMMON`, `-f GENERAL,...`, `-f VPN`, `-f DEVICE,TYPE,DBUS-PATH`, etc.
- Command variants covered:
  - `dev show`, `device show`, `dev status`, `device wifi list`, `dev lldp list ifname eth0`, `con s/show`.
- Localization expectations:
  - English vs Polish strings (`connected`/`połączono`, `Infra`/`Infrastruktura`, etc.).
- Colorized output path:
  - `--color yes` includes ANSI escape sequences in expected text.
- Stable redaction placeholders:
  - `UUID-con-...-REPLACED-...`.
- Object identity checks:
  - D-Bus paths for devices (`/Devices/1..5`), active connection (`/ActiveConnection/2`), AP objects.

**Dependencies**
- `nmcli` client formatting behavior and field-selection logic.
- NetworkManager device/connection/AP/LLDP data exposure via D-Bus.
- Locale catalogs for `pl_PL.UTF-8`.
- VPN plugin presentation (`org.freedesktop.NetworkManager.openvpn`) and active VPN state details.

**Integration role**
- Acts as a strict snapshot used by check-on-disk comparison to detect regressions in:
  - field presence/ordering,
  - table layouts,
  - translated labels/values,
  - colorized rendering,
  - per-command consistency (`dev` vs `device` aliases).

**Risks**
- High brittleness to harmless output shifts:
  - spacing/units (`Mb/s`, narrow spaces), headers, punctuation.
- Ordering sensitivity:
  - AP list order, duplicated `wlan1` device entries (different D-Bus paths), DHCP option order.
- Locale churn risk:
  - translation string updates can break expectations.
- Color escape codes in golden files increase fragility across terminal/formatter changes.
- Chunk ends mid-output, so full-command closure is outside this view.

**Study notes**
- This segment is especially useful for mapping which output parts are locale-sensitive vs numeric/structural.
- Repeated command pairs (`C` then `pl_PL.UTF-8`) provide direct diff anchors for i18n regression checks.
- Includes both disconnected Ethernet/Wi-Fi devices and one connected VPN-over-Wi-Fi device, giving broad state coverage in a single test slice.

### Chunk 4: `chunk-143c14bccdb5-00004-of-00012`

## `sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected` (chunk `143c14bccdb5-00004-of-00012`)

### Purpose
This chunk is a golden-output segment for `test-client.py:test_004()`, validating `nmcli` textual output across many command/format/locale combinations, especially for `device`, `wifi list`, `dev show`, `con show`, and `lldp list`.

### Important symbols / configuration in this chunk
- Command axes under test:
  - `--pretty` vs `--terse`
  - `--color yes` vs plain output
  - `-f ALL`, `-f COMMON`, and explicit field lists
  - `dev` vs `device` command forms
  - `lang: C` vs `lang: pl_PL.UTF-8`
- Stable fixture identifiers:
  - Device paths: `/org/freedesktop/NetworkManager/Devices/{1..5}`
  - AP paths: `/org/freedesktop/NetworkManager/AccessPoint/{1..4}`
  - Active connection path: `/org/freedesktop/NetworkManager/ActiveConnection/2`
  - Placeholder UUIDs: `UUID-con-vpn-1-REPLACED...`, `UUID-con-xx1-REPLACED...`
- Data domains exercised:
  - Wi-Fi AP table fields (SSID, BSSID, band, freq, security, WPA/RSN flags)
  - IPv4/IPv6 addresses, routes, DNS/domains, DHCP options
  - VPN section (`openvpn`, `vpn.data`, hidden secrets)
  - LLDP neighbor records for `eth0`

### Dependencies
- `nmcli` output formatting logic (headers, separators, table layout, terse key/value serialization).
- NetworkManager state fixture with virtual devices/APs/connections.
- Locale translation catalogs (notably Polish strings like `Infrastruktura`, `nie`, localized headers).
- ANSI color escape behavior when `--color yes` is present.

### Integration role
- Acts as expected snapshot for on-disk regression checks in client tests.
- Verifies that field filtering, locale handling, and command aliases remain behaviorally identical across repeated invocations.
- Confirms deterministic ordering/serialization for multi-device and multi-AP output blocks.

### Risks / fragility
- High brittleness to harmless presentation changes (translations, spacing, Unicode thin spaces in `Mb/s`, header wording).
- ANSI color codes embedded in expected text can break with style/color-policy changes.
- Repetition magnifies maintenance cost and diff noise.
- Ordering sensitivity (duplicate `wlan1` devices, AP ordering) can fail if enumeration order changes.
- Large fixture with many random-looking route metrics is hard to audit manually.

### Study notes
- Treat this chunk as a matrix test: `command × fields × locale × pretty/terse × color`.
- Key invariant: `C` vs `pl_PL` changes labels/translated values, but structural keys in terse mode stay stable.
- `connection show con-vpn-1` validates both profile properties and active `GENERAL.*`/`VPN.*` runtime fields.
- BSSID-filtered wifi list cases confirm row filtering plus consistent field projection.
- Chunk appears to end mid-block, so full-case conclusions should be cross-checked against neighboring chunks.

### Chunk 5: `chunk-143c14bccdb5-00005-of-00012`

### Chunk Notes: `test_004.expected` (chunk `143c14bccdb5-00005-of-00012`)

- **Purpose**
  - This chunk is a golden-output fixture for `src/tests/client/test-client.py:test_004()`, capturing exact `nmcli` stdout for many command variants.
  - It validates output formatting, field selection, localization, and colorization behavior rather than business logic alone.

- **Important symbols / configuration in this chunk**
  - Repeated command matrix across:
    - `--terse` vs `--mode tabular`
    - `--color yes` and colorized ANSI sequences in output
    - locales `C` and `pl_PL.UTF-8`
    - field sets: `ALL`, `COMMON`, explicit column lists, and grouped sections (`GENERAL`, `VPN`, etc.)
  - Device/connection fixtures are deterministic placeholders:
    - `UUID-con-vpn-1-REPLACED-...`, `UUID-con-xx1-REPLACED-...`
    - DBus paths like `/org/freedesktop/NetworkManager/Devices/{1..5}` and AP paths.
  - Data domains covered:
    - Wi-Fi AP listing (2.4/5/6 GHz, WPA flags, RSN flags, signal bars)
    - Device show/status views
    - LLDP neighbor listing on `eth0`
    - Connection show (including VPN section with hidden secrets marker)
    - DHCPv4/v6 options, IPv4/IPv6 addresses/routes/domains.

- **Dependencies inferred from outputs**
  - `nmcli` CLI behavior and formatting engine.
  - NetworkManager object model (devices, APs, active connections, LLDP neighbors).
  - Locale catalogs for Polish translations (e.g., `connected`→`połączono`, `yes/no`→`tak/nie`, `Infra`→`Infrastruktura`).
  - Terminal color handling (embedded ANSI escapes), including colored rows/cells.

- **Integration role**
  - Acts as strict expected text for on-disk comparison in the client test suite.
  - Ensures CLI regressions are caught for:
    - schema/column order,
    - translated strings,
    - unit rendering (`MHz`, `Mb/s`, non-breaking spacing),
    - filtering behavior (`wifi list bssid ...`),
    - consistency across repeated invocations.

- **Risks / fragility**
  - Highly brittle to harmless presentation changes (spacing, headers, color codes, translated wording).
  - Locale-sensitive typography (narrow/non-breaking spaces) can fail under encoding or locale differences.
  - Ordering sensitivity: duplicate `wlan1` devices and AP ordering can cause flaky diffs if backend enumeration changes.
  - Placeholder/redacted IDs must stay aligned with generator logic; mismatch breaks fixture parity.

- **Study notes**
  - This chunk emphasizes **output contract testing** at CLI surface level.
  - Repetition appears intentional to verify deterministic output across locale toggles and repeated calls.
  - The fixture includes both semantic data checks and presentation-layer checks, so future updates should separate intentional content changes from formatting-only drift.

### Chunk 6: `chunk-143c14bccdb5-00006-of-00012`

## `test_004.expected` (chunk `143c14bccdb5-00006-of-00012`) — Research Notes

### Purpose
This chunk is a golden-output fixture for `src/tests/client/test-client.py:test_004()` covering many `nmcli` client display paths. It validates that `nmcli` emits stable, expected tabular/pretty output for device, Wi-Fi, LLDP, and connection views across locales (`C` and `pl_PL.UTF-8`) and formatting modes.

### Important Symbols / Configuration Observed
- Command variants:
  - `dev show`, `dev status`, `dev lldp list`, `device wifi list`, `connection show`, `con s`.
  - Field filters: `-f ALL`, `COMMON`, `GENERAL,...`, and explicit field lists.
  - Output styles: `--mode tabular`, `--pretty`, `--color yes`.
- Locale dimension:
  - Same logical data validated in English and Polish translations (e.g., `connected` vs `połączono`, `Infra` vs `Infrastruktura`).
- Test fixtures / placeholders:
  - Redacted identifiers like `UUID-con-vpn-1-REPLACED-...`, `UUID-con-xx1-REPLACED-...`.
- Network entities repeatedly asserted:
  - Devices: `wlan0`, `eth0`, `eth1`, two `wlan1` entries (distinct DBus paths).
  - Access points: `AP[1..3]` on `wlan0`, `AP[1]` on `wlan1`.
  - VPN profile: `con-vpn-1` (`org.freedesktop.NetworkManager.openvpn`).
- Rich section groups validated:
  - `GENERAL`, `CAPABILITIES`, `WIFI-PROPERTIES`, `AP`, `IP4/IP6`, `DHCP4/DHCP6`, `CONNECTIONS`.

### Dependencies
- Runtime behavior of `nmcli` output formatter (columns, headings, separators, grouping).
- NetworkManager D-Bus object model paths (`/org/freedesktop/NetworkManager/...`).
- i18n catalogs for Polish translations and localized units/spacing.
- Test harness providing deterministic virtual device/AP/DHCP/route datasets.

### Integration Role
- Acts as an on-disk expected transcript consumed by `test-client.py:test_004`.
- Ensures CLI regressions are caught in:
  - field selection and ordering,
  - pretty vs non-pretty layout,
  - colorized output behavior,
  - locale translation coverage,
  - filtering behavior (e.g., `wifi list bssid ...`).

### Risks / Fragility
- Highly brittle to intentional UX/text changes (headers, wording, spacing, Unicode thin spaces in localized units).
- Sensitive to column width/alignment logic and row ordering of APs/devices.
- Color escape sequences and locale-specific typography can cause false diffs.
- Duplicate logical names (`wlan1` appearing twice) require stable ordering assumptions.
- Any change in default field semantics or translation strings can break large fixture ranges.

### Study Notes
- This chunk heavily exercises matrix-style coverage: `{locale} x {pretty/tabular} x {field set} x {command}`.
- VPN inspection is validated at both profile and active-connection layers (`con s con-vpn-1`).
- Wi-Fi listing is checked in full, common, and explicit-column forms, including BSSID-filtered subsets.
- LLDP neighbor output is part of the same snapshot contract, indicating test_004 targets broad client display consistency, not only Wi-Fi.

### Chunk 7: `chunk-143c14bccdb5-00007-of-00012`

## `test_004.expected` (chunk `00007/00012`) — `src/tests/client/test-client.check-on-disk/`

**Purpose**
- Golden-output fixture for `test-client.py:test_004()` validating `nmcli` text output across many query modes.
- Focus here is VPN-connected state (`con-vpn-1` on `wlan0`), device/wifi inspection, and locale-sensitive rendering (`C` vs `pl_PL.UTF-8`).

**Important symbols/configuration in this chunk**
- Command dimensions under test:
  - Output style: `--mode tabular`, `--terse`, `--pretty`
  - Field filtering: `-f ALL`, `-f VPN`, `-f GENERAL`, `-f COMMON`, custom field lists
  - Domain commands: `con s`, `dev s/status/show`, `device wifi list`, `dev lldp list`, `connection show`
  - Optional `--color yes` and BSSID filter (`... wifi list bssid C0:E2:BE:E8:EF:B6`)
- Core entities asserted:
  - Active VPN profile: `con-vpn-1`, `org.freedesktop.NetworkManager.openvpn`
  - D-Bus paths for active connection, devices, AP objects
  - Multiple devices, including two `wlan1` entries with different D-Bus paths
- Sanitized placeholders: `UUID-...-REPLACED...` indicate deterministic redaction in expected output.

**Dependencies**
- `nmcli` output contract from NetworkManager core + OpenVPN plugin.
- Locale catalogs (`pl_PL.UTF-8`) and localized terms (e.g., `Infrastruktura`, `połączono`, `nie`).
- ANSI color escape behavior when `--color yes` is used.
- Test harness metadata blocks (`location`, `cmd`, `lang`, `returncode`, `stdout size`) from `test-client.py`.

**Integration role**
- Acts as byte/line-level oracle for client CLI regression tests in `check-on-disk`.
- Verifies consistency of:
  - human-readable tables,
  - terse colon-separated records,
  - field selection behavior,
  - localization + colorization interactions,
  - per-device/AP ordering and object-path exposure.

**Risks / brittleness**
- Highly sensitive to formatting drift: spacing, headers, translated strings, unit glyphs (`Mb/s` with locale-specific spacing), ANSI sequences.
- Ordering instability risk (AP ordering, duplicate-interface ordering) can cause false negatives.
- Parser-facing risk: `--terse --color yes` includes escape codes inside colon-delimited lines.
- Data-heavy fixtures are costly to maintain; small upstream wording changes can require large fixture updates.
- This is a partial chunk; tail is truncated mid-record, so full scenario closure is not visible here.

**Study notes**
- The same semantic state is validated repeatedly through multiple views (`tabular` vs `terse`, `ALL` vs subsets, global vs per-device).
- `pl_PL` affects many human-facing fields, but terse structural rows remain format-compatible.
- The fixture intentionally mixes connection-level (`con s`) and runtime device/AP-level (`dev show`, `wifi list`, `lldp`) assertions to catch cross-surface regressions.

### Chunk 8: `chunk-143c14bccdb5-00008-of-00012`

## `src/tests/client/test-client.check-on-disk/test_004.expected` (chunk `143c14bccdb5-00008-of-00012`)

- **Purpose**: Golden-output fixture for `test-client.py:test_004()`, capturing expected `nmcli` stdout for many command variants (`dev show`, `device wifi list`, `dev status`, `con show`, `dev lldp list`) across `C` and `pl_PL.UTF-8` locales, with tabular/terse/multiline modes and color enabled.
- **Important symbols/configuration**:
  - Device/property namespaces: `GENERAL.*`, `CAPABILITIES.*`, `INTERFACE-FLAGS.*`, `WIFI-PROPERTIES.*`, `IP4.*`, `IP6.*`, `DHCP4.OPTION[*]`, `DHCP6.OPTION[*]`, `CONNECTIONS.*`.
  - Wi-Fi AP records: `AP[n]` blocks with `SSID`, `BSSID`, `CHAN`, `BAND`, `SECURITY`, `WPA-FLAGS`, `RSN-FLAGS`, `DBUS-PATH`.
  - Connection records: VPN (`con-vpn-1`), ethernet (`con-1`), wifi (`con-xx1`), including UUID placeholders like `UUID-con-vpn-1-REPLACED-...`.
  - LLDP neighbor records on `eth0` (`NEIGHBOR[n].*`).
  - Locale-sensitive tokens (`yes/no` vs `tak/nie`, `activated` vs `aktywowano`, `Mb/s` formatting with narrow spaces).
- **Dependencies**:
  - Depends on deterministic NetworkManager test environment with synthetic devices (`wlan0`, `eth0`, `eth1`, two `wlan1` entries on different D-Bus paths).
  - Depends on locale data and exact `nmcli` formatting behavior, including ANSI color escape codes and field ordering.
  - Coupled to `test-client.py` invocation matrix (locations ~594–680 in this chunk).
- **Integration role**:
  - Acts as the baseline for on-disk comparison in client integration tests; validates rendering and filtering (`-f ...`, `bssid ...`, per-device queries) rather than business logic alone.
  - Confirms consistency between `dev show` and `device show`, and between terse/tabular/multiline presentations of the same underlying state.
- **Risks/fragility**:
  - Highly brittle to formatting changes: spacing, translated strings, Unicode thin spaces, ANSI sequences, and ordering.
  - Duplicate interface name (`wlan1` on `/Devices/4` and `/Devices/5`) can break assumptions in parsers/tests expecting unique `DEVICE`.
  - Placeholder/randomized network values and long snapshots make manual diff review noisy.
  - Chunk ends mid-record (truncated), so full command block continuity must be verified in adjacent chunks.
- **Study notes**:
  - Treat this file as an output contract for CLI UX stability.
  - When updating `nmcli` output formatting, expect broad fixture churn across locale + mode combinations.
  - Pay special attention to fields that intentionally repeat under different selectors (`COMMON`, `ALL`, custom `-f` lists) and to localization boundaries (keys mostly stable, many values localized).

### Chunk 9: `chunk-143c14bccdb5-00009-of-00012`

## CHUNK: `test_004.expected` (partial, bytes 2097152–2359296)

### Purpose
This chunk is a golden-output fixture for `src/tests/client/test-client.py:test_004()` covering many `nmcli` read/display commands. It validates formatting, field selection, localization, and active-state rendering for connection/device/wifi/LLDP views.

### Important symbols and configuration observed
- Command patterns:
  - `con s` / `connection show` (with `-f ALL`, `-f VPN`, `-f GENERAL`, and explicit field lists)
  - `dev s` / `dev status` / `dev show` / `device wifi list` / `dev lldp list`
  - `--mode multiline`, `--pretty`, `--color yes`
  - Locale split: `lang: C` and `lang: pl_PL.UTF-8`
- Stable test entities:
  - VPN profile: `con-vpn-1`, UUID placeholder `UUID-con-vpn-1-REPLACED-...`
  - VPN plugin key: `vpn.service-type = org.freedesktop.NetworkManager.openvpn`
  - Active device: `wlan0` connected to VPN; others disconnected (`eth0`, `eth1`, two `wlan1` entries)
- Localization-sensitive strings:
  - `yes/no` vs `tak/nie`
  - `connected/disconnected` vs `połączono/rozłączono`
  - Pretty headers/titles fully localized in Polish
- Output includes ANSI color escapes and unit formatting differences (`54 Mbit/s` vs `54 Mb/s`, `MHz` spacing differences).

### Dependencies
- `nmcli` client behavior and field taxonomy.
- NetworkManager test harness with seeded virtual devices, APs, routes, DHCP options, and LLDP neighbors.
- Locale catalogs (`pl_PL.UTF-8`) and Unicode typography behavior.
- OpenVPN plugin metadata exposure through NM.

### Integration role in the test suite
- Acts as authoritative expected stdout for many subcases (`location .../681` through at least `.../743` in this chunk).
- Verifies:
  - Field filtering correctness (`ALL`, `COMMON`, explicit field lists)
  - Per-command section layout (plain multiline vs pretty mode)
  - Device/AP ordering and repeated blocks
  - Connection/DBus path mapping consistency
  - Locale-specific translations without changing semantic values.

### Risks / brittleness
- Highly fragile to benign upstream changes:
  - Translation updates
  - Formatting tweaks (headers, spacing, unicode thin spaces)
  - ANSI colorization behavior
  - Device/AP ordering
- Contains many synthetic IP/MAC/route values; any generator/seed change will churn fixture.
- Partial chunk ends mid-record (`GENERAL.NM-TYPE: NMDeviceW`), so full-tail context is not visible here.

### Study notes
- Treat this as snapshot-based contract testing for CLI UX, not just data correctness.
- When investigating failures, first classify as:
  1. semantic regression (wrong value/field), or  
  2. presentation drift (locale/spacing/color/order).
- C and Polish outputs are intentionally paired; updates should keep both synchronized for each command variant.

### Chunk 10: `chunk-143c14bccdb5-00010-of-00012`

## `test_004.expected` (chunk `143c14bccdb5-00010-of-00012`)

### Purpose
- This chunk is an **expected-output fixture** for `src/tests/client/test-client.py:test_004()` (steps ~744–793 shown inline).
- It validates `nmcli` multiline/pretty output across:
  - Device inspection (`dev show`, `device show`, `dev status`)
  - Wi-Fi scan listing (`device wifi list`, filtered and unfiltered)
  - LLDP neighbors (`dev lldp list ifname eth0`)
  - Connection profile inspection (`connection show`, `con s con-vpn-1`)
- It explicitly tests both `lang: C` and `lang: pl_PL.UTF-8` outputs.

### Important symbols and configuration under test
- Field groups repeatedly asserted: `GENERAL.*`, `CAPABILITIES.*`, `INTERFACE-FLAGS.*`, `WIFI-PROPERTIES.*`, `AP[*].*`, `IP4.*`, `DHCP4.*`, `IP6.*`, `DHCP6.*`, `CONNECTIONS.*`.
- Device inventory includes:
  - `wlan0` connected to `con-vpn-1`
  - `eth0`, `eth1` disconnected
  - Two separate `wlan1` entries distinguished by different `GENERAL.DBUS-PATH` and `GENERAL.HWADDR`.
- CLI option coverage includes:
  - `-f ALL`, `-f COMMON`, explicit field lists, and mixed section lists
  - `device wifi list bssid <BSSID>` filtering
  - `--color yes` ANSI-colored output expectations
- Localization-sensitive values checked:
  - Header text (`Device details` vs `Informacje o urządzeniu`)
  - State/value strings (`connected`/`połączono`, `yes/no` vs `tak/nie`)
  - Unit formatting (`54 Mbit/s` vs `54 Mb/s`).

### Dependencies and assumptions visible in chunk
- Depends on NetworkManager test harness producing deterministic virtual devices and synthetic IP/DHCP/AP/LLDP data.
- Depends on locale catalogs for Polish translations.
- Depends on stable ordering of:
  - Devices
  - AP lists
  - DHCP options, routes, and domains
  - Connection sections and DBus paths.

### Integration role
- Serves as a golden file for regression detection in nmcli client formatting/parsing behavior.
- Verifies consistency between command aliases (`dev show` vs `device show`) and output section selection logic.
- Verifies how profile vs active-connection blocks are emitted for `con s con-vpn-1` under different `-f` selections.

### Risks / brittleness
- High fragility to superficial formatting changes:
  - Translation wording updates
  - Whitespace and Unicode thin-space differences
  - ANSI color escape sequence changes
  - Section separators/order tweaks
- Duplicate interface name (`wlan1` twice) could cause ambiguity if future code assumes unique device names.
- Expected output is large and repetitive, making manual review difficult and regressions noisy.

### Study notes
- `con s con-vpn-1` (without field restriction) includes both profile and active connection details; `-f ALL` here appears to limit to profile properties only.
- Wi-Fi `IN-USE` is blank in these fixtures even for strong-signal APs; test focuses on listing fidelity, not association state.
- Chunk is a partial slice (starts/ends mid-file), so broader fixture setup and teardown behavior must be read from adjacent chunks.

### Chunk 11: `chunk-143c14bccdb5-00011-of-00012`

## `test_004.expected` (chunk `143c14bccdb5-00011-of-00012`)

### Purpose
This chunk is a golden-output fixture for `nmcli` client tests (`test-client.py:test_004`, steps ~794–872). It validates exact CLI output across:
- command variants (`dev show`, `device show`, `dev status`, `device wifi list`, `con s`, `connection show`, `dev lldp list`)
- output styles (`--pretty` vs `--terse`)
- field filters (`-f ALL`, `COMMON`, explicit field lists)
- locales (`C` and `pl_PL.UTF-8`)

### Important symbols / configuration under test
- `GENERAL.*`, `CAPABILITIES.*`, `INTERFACE-FLAGS.*`, `WIFI-PROPERTIES.*`, `AP[*].*`, `IP4.*`, `DHCP4.*`, `IP6.*`, `DHCP6.*`, `CONNECTIONS.*`
- VPN/connection profile keys: `connection.*`, `vpn.*`, `GENERAL.VPN`, `VPN.CFG[*]`
- LLDP neighbor keys: `NEIGHBOR[*].*`
- Device identity/path keys: `DBUS-PATH`, `CON-PATH`, `AVAILABLE-CONNECTION-PATHS`
- Sanitized placeholders: `UUID-...-REPLACED...`, `vpn.secrets:<hidden>`

### Dependencies
- `nmcli` formatting/parsing paths in NetworkManager client
- i18n catalogs (notably Polish translations like `Infrastruktura`, `połączono`, `nie`)
- ANSI color rendering in pretty mode (`--color yes`)
- Test fixture state providing deterministic devices/APs/routes/DHCP options (including duplicate `wlan1` devices with different DBus paths)

### Integration role
Acts as byte-level regression oracle for `check-on-disk` tests: it ensures output stability for formatting, localization, field filtering, device/AP ordering, and profile/introspection commands.

### Risks / brittleness
- High fragility to harmless formatting shifts (spacing, unit glyphs, color escapes, header text).
- Locale-specific typography differences (`Mb/s` with narrow spaces) can break comparisons.
- Ordering sensitivity (devices/APs, duplicated `wlan1` sections) may fail if backend enumeration changes.
- Secret/UUID redaction format changes can invalidate many lines.
- Chunk ends mid-line (`CONNECTIONS.AVAILABLE-CONNECTIONS[1]: UUID-con...`), so this is a partial view.

### Study notes
- `dev show` and `device show` are both exercised as compatibility aliases.
- Terse mode keeps key names stable but still reflects locale in some values/units.
- Test intentionally repeats equivalent commands in both locales to confirm deterministic output and translation coverage.
- `wifi list bssid ...` verifies filtering down to a single AP while preserving selected field subsets.

### Chunk 12: `chunk-143c14bccdb5-00012-of-00012`

### CHUNK Notes: `chunk-143c14bccdb5-00012-of-00012`
Source file: [test_004.expected](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected)

**Purpose**
- This chunk is the tail of `test_004` golden-output expectations for `nmcli`.
- It validates output correctness across many `nmcli` subcommands in both `C` and `pl_PL.UTF-8` locales.
- It covers read paths (`device/connection/lldp/wifi list/show`) and write paths (`connection add`, `connection up`) including one expected validation failure.

**Important Symbols / Configuration**
- Locale matrix: repeated command pairs in `lang: C` and `lang: pl_PL.UTF-8`.
- Output mode: mostly `--mode multiline --terse`; many checks also force `--color yes` (ANSI escapes expected in golden output).
- Field projection coverage: `-f ALL`, `-f COMMON`, targeted field lists, and mixed section selectors (`GENERAL,CAPABILITIES,...`).
- Placeholder/redaction patterns: `UUID-...-REPLACED...` keep deterministic snapshots.
- Key entities visible in this chunk:
  - Connections: `con-vpn-1`, `con-xx1`, new `con-xx2`, `con-1`.
  - Devices: `wlan0`, `eth0`, `eth1`, two separate `wlan1` devices.
  - D-Bus paths for devices, active connections, settings objects.
  - VPN block (`org.freedesktop.NetworkManager.openvpn`) and LLDP neighbor records.

**Dependencies**
- `nmcli` CLI behavior and formatting rules.
- NetworkManager runtime/device model (device inventory, AP scan data, LLDP cache, active-connection state).
- Test harness orchestration from `src/tests/client/test-client.py:test_004()` (command ordering/state setup implied by `location` entries).
- Locale catalogs impacting translated tokens (`Infra` vs `Infrastruktura`, `no` vs `nie`, units formatting).

**Integration Role**
- Serves as canonical expected output for on-disk check tests in the client suite.
- Confirms:
  - Localization-sensitive fields are translated where expected.
  - Non-localized keys remain stable (`GENERAL.*`, `IP4.*`, `VPN.*`, etc.).
  - Command aliases/equivalents behave consistently (`dev show` vs `device show`).
  - State transitions after write actions are reflected (`con-xx2` activation, status tables, connection list updates).
  - Input validation path: adding bridge port with IP config must fail (`returncode: 2`).

**Risks / Fragility**
- High brittleness to harmless formatting changes: ANSI colors, spacing, unit glyphs (`Mb/s` with narrow no-break space), locale wording.
- Ordering sensitivity: AP ordering, repeated `wlan1` entries, and duplicate active rows for `con-xx1` can change with backend logic.
- Snapshot churn risk if any default field set, section composition, or label text changes in `nmcli`.
- Write-path assertions depend on exact simulated topology and prior command side effects from earlier chunk sections.

**Study Notes**
- Good reference for `nmcli` field-selection semantics:
  - full object (`-f ALL`), reduced object (`-f COMMON`), and custom projections.
- Demonstrates that same data model is rendered differently by locale without changing key names.
- Shows port-type constraints during `connection add`:
  - bridge/port connection cannot carry IP settings (expected error case).
  - OVS/VRF related port-type/controller combinations accepted in this test setup.
- LLDP output assertions include capability bitmask + decoded labels, useful for checking parser/display regressions.
