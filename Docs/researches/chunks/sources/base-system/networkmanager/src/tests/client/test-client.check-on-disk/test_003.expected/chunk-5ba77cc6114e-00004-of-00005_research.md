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
