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
