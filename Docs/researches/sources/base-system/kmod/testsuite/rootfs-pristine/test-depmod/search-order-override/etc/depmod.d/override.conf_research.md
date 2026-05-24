# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-override/etc/depmod.d/override.conf

Source group: `group-003503-d5826fe88de8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-override/etc/depmod.d/override.conf`

- **Purpose**: Defines a depmod override rule used by the `test-depmod/search-order-override` fixture to force module resolution behavior for a specific module.
- **Important symbols/configuration**:
  - `override mod-simple 4.4.4 override`
  - Interpretable as: for module `mod-simple` and kernel version `4.4.4`, prefer an `override` search location/class.
- **Dependencies**:
  - Parsed by `depmod` config reader (`depmod.d` semantics).
  - Depends on the test rootfs layout containing matching module paths/names so the override can actually affect lookup.
- **Integration role**:
  - Works with `search.conf` in the same fixture to test precedence/interaction between generic search order and targeted override rules.
  - Likely validates that module-specific override takes priority where applicable.
- **Risks / edge cases**:
  - Highly version-specific (`4.4.4`); test may silently stop covering intended behavior if fixture kernel version changes.
  - If `mod-simple` is renamed/removed in test assets, rule becomes inert and may reduce test value without obvious failure.
- **Study notes**:
  - Review `depmod.d(5)` rule precedence for `override` vs `search`.
  - Trace expected output in the corresponding test assertions to confirm intended precedence.

### FILE: `sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-override/etc/depmod.d/search.conf`

- **Purpose**: Sets baseline depmod module search order for the fixture.
- **Important symbols/configuration**:
  - `search foo built-in`
  - Declares search priority including a custom location/class `foo` and `built-in`.
- **Dependencies**:
  - Consumed by `depmod` config parsing.
  - Depends on fixture having corresponding module metadata/paths for `foo` and built-in modules to make ordering observable.
- **Integration role**:
  - Provides global search order context that `override.conf` can supersede for specific module/version combinations.
  - Central to this test scenario: “search-order-override” behavior.
- **Risks / edge cases**:
  - `foo` is nonstandard in many environments; if fixture data for it is missing, behavior may collapse to built-in fallback.
  - Ambiguity can arise if multiple `search` directives exist elsewhere in fixture; ordering across files then matters.
- **Study notes**:
  - Compare this directive with final generated dependency/index outputs in the test to confirm actual resolution order.
  - Check how depmod merges multiple `depmod.d` files in this fixture (lexical filename order, last-wins, or additive semantics).

