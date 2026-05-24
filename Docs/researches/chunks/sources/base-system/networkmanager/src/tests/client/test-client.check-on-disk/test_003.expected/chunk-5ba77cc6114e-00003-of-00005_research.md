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
