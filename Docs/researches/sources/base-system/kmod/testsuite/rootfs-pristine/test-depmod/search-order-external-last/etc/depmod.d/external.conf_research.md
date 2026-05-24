# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-external-last/etc/depmod.d/external.conf

Source group: `group-003501-f9f3ce62152c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `external.conf` (`.../etc/depmod.d/external.conf`)
- **Purpose**: Declares an `external` module source for kernel versions matching `4\.4\..*`, mapping that match to `/lib/modules/external`.
- **Important symbols/configuration**:
  - `external`: depmod config directive for external module trees.
  - `4\.4\..*`: regex-like kernel-version selector (targets 4.4.x).
  - `/lib/modules/external`: external module directory to include.
- **Dependencies**:
  - Parsed by `depmod` via `depmod.d` config loading.
  - Depends on matching kernel release string and presence of the external directory content.
- **Integration role**:
  - Supplies the “external” source referenced by search ordering in `search.conf`.
  - In this test case (`search-order-external-last`), it enables validating behavior when external modules are available but ordered after built-ins/other groups.
- **Risks / edge cases**:
  - Regex mismatch (unexpected kernel release format) would silently skip this mapping.
  - Missing or empty `/lib/modules/external` can make ordering tests pass/fail for the wrong reason.
- **Study notes**:
  - Verify exact depmod regex semantics and whether escaping is mandatory in this parser.
  - Confirm whether multiple `external` rules merge or override by match precedence.

### `search.conf` (`.../etc/depmod.d/search.conf`)
- **Purpose**: Defines module lookup/search precedence: `foobar` → `foo` → `built-in` → `external`.
- **Important symbols/configuration**:
  - `search`: depmod directive controlling source lookup order.
  - Tokens: `foobar`, `foo`, `built-in`, `external` (ordered priority list).
- **Dependencies**:
  - Relies on those named sources being defined/recognized (`external` comes from `external.conf`; `built-in` is standard; `foo`/`foobar` likely provided by test fixture setup).
- **Integration role**:
  - Core test knob for this scenario: ensures `external` is consulted last, allowing test assertions about precedence against non-external and built-in sources.
- **Risks / edge cases**:
  - If `foo`/`foobar` are undefined in fixture data, effective order may collapse and weaken test coverage.
  - Parser/token handling differences across kmod versions could alter intended precedence.
- **Study notes**:
  - Cross-check with expected outputs in this test directory to see which source wins on symbol collisions.
  - Compare with sibling test variants (e.g., external-first) to confirm behavioral delta is only ordering.

