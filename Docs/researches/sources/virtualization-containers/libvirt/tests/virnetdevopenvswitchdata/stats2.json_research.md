# Research: sources/virtualization-containers/libvirt/tests/virnetdevopenvswitchdata/stats2.json

Source group: `group-032223-8fa9c864a8d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virnetdevopenvswitchdata/stats1.json`

- **Purpose**: Test fixture representing a non-zero Open vSwitch interface statistics payload in OVSDB JSON form.
- **Important symbols/configuration**:
  - Encoded as OVSDB-style map: `["map", [[key, value], ...]]`.
  - Keys cover common NIC counters: `rx_*`, `tx_*`, `collisions`.
  - Values are small non-zero integers (`1..12`), useful for deterministic parse/field-mapping validation.
- **Dependencies**:
  - Consumed by libvirt test code under `virnetdevopenvswitch*` paths that parse OVSDB JSON replies.
  - Implicitly depends on parser support for OVSDB typed JSON (`"map"` wrapper), not plain object JSON.
- **Integration role**:
  - Baseline “populated stats” case to verify successful extraction of all expected counters and numeric conversion.
- **Risks / edge cases**:
  - Synthetic sequential values may hide semantic bugs (e.g., swapped fields can still look plausible).
  - No large values, negatives, missing keys, or type mismatches are exercised.
- **Study notes**:
  - Useful for checking key coverage and parser wiring; pair with malformed/partial fixtures for stronger robustness testing.

---

### `sources/virtualization-containers/libvirt/tests/virnetdevopenvswitchdata/stats2.json`

- **Purpose**: Test fixture for a mostly idle/zeroed statistics state with selective TX activity.
- **Important symbols/configuration**:
  - Same OVSDB map encoding: `["map", ...]`.
  - All RX/error/collision fields are `0`.
  - TX activity present: `tx_bytes=12406`, `tx_packets=173`, with `tx_errors=0`, `tx_dropped=0`.
- **Dependencies**:
  - Same parser and test harness dependencies as `stats1.json`.
  - Relies on logic that handles sparse-realistic traffic patterns (one direction active).
- **Integration role**:
  - Complements `stats1.json` by validating zero-handling and non-uniform counter distributions.
  - Supports assertions that counters are read independently (not inferred from each other).
- **Risks / edge cases**:
  - Still lacks missing-key/null/type-error scenarios.
  - Counter width/overflow behavior not covered (values are modest).
- **Study notes**:
  - Good fixture for “quiet link” behavior; combine with high-value counters and absent fields to test resilience and backward compatibility.

