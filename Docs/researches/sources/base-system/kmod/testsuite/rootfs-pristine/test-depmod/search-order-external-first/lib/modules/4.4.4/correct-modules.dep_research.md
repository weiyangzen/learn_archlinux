# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-external-first/lib/modules/4.4.4/correct-modules.dep

Source group: `group-003500-b742ac5e2a1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-external-first/lib/modules/4.4.4/correct-modules.dep`

**Purpose**
- Golden/expected `modules.dep` fixture for a `depmod` test case (`search-order-external-first`).
- Encodes the expected dependency index line for one module when external module search path should win.

**Important symbols / configuration**
- Entry: `/lib/modules/external/mod-simple.ko:`
- Trailing colon with nothing after it means: module exists and has no recorded dependencies in this fixture.

**Dependencies**
- Directly depends on `depmod` output format semantics (`<module-path>:` followed by dependency list).
- Implicitly paired with test harness logic that compares generated `modules.dep` to this file.

**Integration role**
- Acts as assertion data in the kmod testsuite rootfs fixture.
- Confirms that the selected module path is under `external/`, not an in-tree alternative (inference from test name and path).

**Risks / fragility**
- Very format-sensitive: whitespace, path prefix, and colon placement can break exact-match tests.
- Kernel-version-scoped path (`4.4.4`) may cause brittleness if fixture reuse is attempted across versions/layouts.
- If `depmod` output ordering/normalization changes, this golden file may need synchronized updates.

**Study notes**
- This file is minimal by design: one module, zero dependencies, path-specific expectation.
- Best read together with sibling test inputs/expected outputs in `search-order-external-first` to understand precedence behavior end-to-end.

