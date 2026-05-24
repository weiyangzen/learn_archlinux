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
