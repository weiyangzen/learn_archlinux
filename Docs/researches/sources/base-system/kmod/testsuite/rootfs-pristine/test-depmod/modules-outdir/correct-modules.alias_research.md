# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-outdir/correct-modules.alias

Source group: `group-003497-2a6a4eb52c74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-outdir/correct-modules.alias`

- **Purpose**: Golden/expected `modules.alias` output for a `depmod` testsuite case (`modules-outdir`), used to verify alias extraction from module metadata.
- **Important symbols/configuration**:
  - Repeated `alias pci:... cciss` and `alias pci:... hpsa` lines.
  - PCI modalias format encodes vendor/device/subvendor/subdevice and class triplet (`bc*sc*i*` wildcards).
  - Includes both specific IDs and one broad matcher for `hpsa` (`v0000103Cd*sv*sd*bc01sc04i*`).
- **Dependencies reflected**: Indirectly ties hardware IDs to module names (`cciss`, `hpsa`), enabling module autoload via modalias matching.
- **Integration role**: Serves as a regression oracle for `depmod` output correctness (content and likely ordering/format), especially around HP/Compaq Smart Array controller aliases.
- **Risks**:
  - Test brittleness if alias ordering changes across tool/kernel versions.
  - Over-broad alias patterns can hide specificity issues if behavior differs from strict match expectations.
  - Legacy driver overlap (`cciss` vs `hpsa`) may create ambiguity in autoload expectations if test assumptions drift.
- **Study notes**:
  - Compare against module `MODULE_ALIAS`/device-table declarations in source when diagnosing failures.
  - Verify whether the test compares exact text vs set-equivalence; exact comparison makes sort/order stability critical.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/modules-outdir/correct-modules.dep`

- **Purpose**: Golden/expected `modules.dep` output for the same `depmod` testsuite scenario.
- **Important symbols/configuration**:
  - `kernel/drivers/block/cciss.ko:` has no listed dependency.
  - `kernel/drivers/scsi/scsi_mod.ko:` has no listed dependency.
  - `kernel/drivers/scsi/hpsa.ko: kernel/drivers/scsi/scsi_mod.ko` declares a single dependency on `scsi_mod`.
- **Dependencies reflected**: Explicit module load graph expectation: `hpsa -> scsi_mod`; `cciss` standalone in this fixture.
- **Integration role**: Validates `depmod` dependency resolution and output formatting for modules under an alternate output directory.
- **Risks**:
  - Any symbol/export change in fixture modules can legitimately alter deps and break this golden file.
  - Path normalization differences (`kernel/...`) across environments could cause false negatives in strict comparisons.
- **Study notes**:
  - If this test fails, inspect fixture module build options and unresolved symbol tables first.
  - Correlate with `modinfo`/`depmod -n` output to determine whether mismatch is semantic (real dep change) or textual (ordering/path formatting).

