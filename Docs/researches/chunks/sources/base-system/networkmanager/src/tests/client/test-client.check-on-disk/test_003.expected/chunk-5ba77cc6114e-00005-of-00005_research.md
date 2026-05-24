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
