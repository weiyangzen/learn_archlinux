# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-order-compressed/lib/modules/4.4.4/correct-modules.alias

Source group: `group-003496-d8c5b46a8923`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-order-compressed/lib/modules/4.4.4/correct-modules.alias`

- **Purpose**: Golden/expected alias map for a `depmod` testsuite case (`test-depmod/modules-order-compressed`), used to validate generated `modules.alias` content and ordering behavior against known-good output.
- **Important symbols/configuration**:
  - `alias pci:... cciss` entries map specific HP/Compaq Smart Array PCI IDs to the legacy `cciss` driver.
  - `alias pci:... hpsa` entries map broader/newer Smart Array IDs to `hpsa`, including one wildcard-style line: `v0000103Cd*...bc01sc04i*`.
  - Alias format is standard `modprobe`/`depmod` PCI modalias syntax (`v`, `d`, `sv`, `sd`, `bc`, `sc`, `i`).
- **Dependencies**:
  - Logically tied to kernel modules named in aliases (`cciss`, `hpsa`) and to `depmod` parsing/generation rules.
  - Indirect dependency on consistent modalias extraction from module metadata.
- **Integration role**:
  - Acts as fixture oracle in tests: if generated alias output deviates (missing lines, wrong target module, order drift), test should fail.
  - Cross-checks with `modules.order` where both `cciss.ko` and `hpsa.ko` are present.
- **Risks**:
  - High brittleness to kernel/module metadata updates; even valid upstream ID changes can break fixture-based tests.
  - Mixed legacy/new driver coverage may expose ambiguity/regression in alias resolution precedence.
- **Study notes**:
  - Focus on whether test asserts exact line equality vs set membership; exact-match tests are sensitive to ordering/format normalization.
  - Compare wildcard alias handling (`d*`, class codes) versus fully enumerated aliases when tracing resolution behavior.

## FILE: `sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-order-compressed/lib/modules/4.4.4/modules.builtin`

- **Purpose**: In this fixture, effectively indicates no built-in modules are declared for this test root.
- **Important symbols/configuration**:
  - File is empty.
- **Dependencies**:
  - `depmod` logic that reads `modules.builtin` for excluding/biasing built-in module handling.
- **Integration role**:
  - Simplifies scenario so module processing is driven by `.ko` artifacts and ordering files, not built-in entries.
- **Risks**:
  - If test expectations assume non-empty built-ins in other environments, behavior may diverge.
- **Study notes**:
  - Confirm whether emptiness is intentional fixture design or placeholder artifact; this affects interpretation of missing built-in suppression paths.

## FILE: `sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-order-compressed/lib/modules/4.4.4/modules.order`

- **Purpose**: Defines explicit module link/load order used by `depmod` and related tools in this fixture.
- **Important symbols/configuration**:
  - Ordered entries:
    1. `kernel/drivers/block/cciss.ko`
    2. `kernel/drivers/scsi/scsi_mod.ko`
    3. `kernel/drivers/scsi/hpsa.ko`
  - `#336`, `#2094`, `#2137` appear as inline markers/comments (likely provenance/line references) and not module paths.
- **Dependencies**:
  - Depends on presence of corresponding `.ko` files under the staged `lib/modules/4.4.4` tree.
  - Interacts with alias generation/aggregation (especially for `cciss` and `hpsa`).
- **Integration role**:
  - Provides deterministic ordering input for `modules-order-compressed` test path; likely verifies that compressed-module handling preserves intended order semantics.
- **Risks**:
  - Non-standard comment markers (`#...`) could expose parser edge cases if tooling incorrectly treats them as data.
  - Ordering between `cciss` and `hpsa` may influence conflict/precedence behavior in downstream expectation files.
- **Study notes**:
  - Check how test harness consumes comment lines and whether order is asserted strictly.
  - Correlate with `correct-modules.alias` to confirm that module-order effects do not unexpectedly reorder alias output.

