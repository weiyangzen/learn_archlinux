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
