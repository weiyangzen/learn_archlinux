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
