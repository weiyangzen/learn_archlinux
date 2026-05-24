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
