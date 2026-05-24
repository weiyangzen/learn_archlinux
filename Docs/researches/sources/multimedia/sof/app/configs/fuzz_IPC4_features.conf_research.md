# Research: sources/multimedia/sof/app/configs/fuzz_IPC4_features.conf

Source group: `group-025678-55527a87a423`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/app/configs/fuzz_IPC3_features.conf`

- **Purpose**: IPC3-specific fuzz feature fragment placeholder.
- **Important symbols/configuration**: No `CONFIG_*` entries; only comment `# See main file fuzz_features.conf`.
- **Dependencies**: Depends entirely on shared base fragment `fuzz_features.conf` and on build tooling that merges config fragments.
- **Integration role**: Keeps IPC3 fuzz config path explicit while reusing common feature set.
- **Risks**: Easy to assume IPC3 has overrides when it currently has none; potential silent drift if IPC3 later needs explicit deltas but file is left empty.
- **Study notes**: Verify in build logs/final `.config` that IPC3 actually receives the intended base settings.

---

## `sources/multimedia/sof/app/configs/fuzz_IPC4_features.conf`

- **Purpose**: IPC4 fuzz feature fragment with IPC4-targeted component/pipeline enables.
- **Important symbols/configuration**:
  - `CONFIG_COMP_UP_DOWN_MIXER=y`
  - `CONFIG_COMP_ARIA=y`
  - `CONFIG_PIPELINE_2_0=y`
  - plus comment pointing to shared `fuzz_features.conf`.
- **Dependencies**: Requires component/pipeline Kconfig entries to exist and be compatible with IPC4 build profile.
- **Integration role**: Adds IPC4-only (or IPC4-relevant) feature coverage on top of shared fuzz baseline.
- **Risks**: Kconfig warnings are non-fatal (per shared notes), so invalid/ignored settings may go unnoticed without log inspection.
- **Study notes**: Compare resulting IPC4 fuzz `.config` against production IPC4 `.config` to confirm these toggles reduce behavioral gap.

---

## `sources/multimedia/sof/app/configs/fuzz_asan.conf`

- **Purpose**: Enable AddressSanitizer for fuzz builds.
- **Important symbols/configuration**: `CONFIG_ASAN=y`.
- **Dependencies**: Toolchain/runtime support for ASAN; build flags and platform support must align.
- **Integration role**: Memory-safety bug detection layer during fuzz execution.
- **Risks**: Runtime overhead and potential behavioral/timing changes versus non-sanitized builds.
- **Study notes**: Check sanitizer reports and confirm ASAN instrumentation is present in produced binaries.

---

## `sources/multimedia/sof/app/configs/fuzz_coverage.conf`

- **Purpose**: Enable coverage instrumentation/collection for fuzzing.
- **Important symbols/configuration**:
  - `CONFIG_COVERAGE=y`
  - `CONFIG_COVERAGE_NATIVE_SOURCE=y`
- **Dependencies**: Coverage-capable toolchain/output pipeline; host-side collection/report tooling.
- **Integration role**: Provides feedback loop for corpus evolution and code-reach measurement.
- **Risks**: Instrumentation overhead can affect fuzz throughput; source-path/native-source mapping issues can reduce report quality.
- **Study notes**: Validate that coverage artifacts are generated and mapped back to expected source files.

---

## `sources/multimedia/sof/app/configs/fuzz_features.conf`

- **Purpose**: Shared fuzz feature baseline to increase exercised code and reduce config gap between fuzz and production-like builds.
- **Important symbols/configuration**:
  - Meta-guidance: Kconfig warnings are non-fatal; inspect build logs; avoid blindly enabling everything.
  - Enabled feature set includes:
    - Core/infra: `CONFIG_COUNTER`, `CONFIG_PROBE`, `CONFIG_CRYPTO`, `CONFIG_LOG_TIMESTAMP_64BIT`, `CONFIG_MM_DRV`, `CONFIG_DMA`, `CONFIG_DAI`, `CONFIG_PM_DEVICE`, `CONFIG_POWER_DOMAIN`
    - Components: `CONFIG_COMP_SRC_IPC4_FULL_MATRIX`, `CONFIG_COMP_CROSSOVER`, `CONFIG_COMP_DRC`, `CONFIG_COMP_KPB`
    - Math libs: `CONFIG_MATH_LUT_SINE_FIXED`, `CONFIG_MATH_EXP`, `CONFIG_MATH_IIR_DF2T`
- **Dependencies**: Broad dependency surface across DSP/audio components, math kernels, DMA/DAI/power subsystems, and Kconfig symbol availability.
- **Integration role**: Central fragment reused by IPC-specific fuzz configs; acts as convergence point for fuzz-vs-production config alignment.
- **Risks**:
  - Some enables may indirectly disable alternate paths.
  - High chance of silent Kconfig mismatch/ignored symbols without log auditing.
  - Fragment duplication/drift problem is acknowledged in comments.
- **Study notes**:
  - Track this file as the primary fuzz feature baseline.
  - Follow linked issue process for configuration-framework evolution.
  - Periodically diff fuzz `.config` vs target production `.config`.

---

## `sources/multimedia/sof/app/configs/fuzz_ubsan.conf`

- **Purpose**: Enable UndefinedBehaviorSanitizer for fuzz builds.
- **Important symbols/configuration**: `CONFIG_UBSAN=y`.
- **Dependencies**: Toolchain and runtime support for UBSAN.
- **Integration role**: Detects undefined behavior classes not necessarily caught by ASAN.
- **Risks**: Extra runtime overhead; potential false positives/noise depending on code patterns/toolchain behavior.
- **Study notes**: Confirm UBSAN diagnostics are emitted in CI/fuzz runs and triage policy exists for findings.

---

## `sources/multimedia/sof/app/configs/repro-build.conf`

- **Purpose**: Reproducibility-oriented build fragment controlling disassembly/module behavior.
- **Important symbols/configuration**:
  - `CONFIG_OUTPUT_DISASSEMBLY=y`
  - `CONFIG_OUTPUT_DISASSEMBLY_WITH_SOURCE=n`
  - `CONFIG_MODULES=n`
- **Dependencies**: Build system support for disassembly outputs and module toggling.
- **Integration role**: Likely stabilizes build artifacts for reproducible comparisons and analysis outputs.
- **Risks**: Disabling modules may reduce parity with modular runtime scenarios; disassembly settings can change artifact set/size.
- **Study notes**: Verify which artifacts are consumed by downstream reproducibility checks and whether this fragment is used in fuzz pipelines or separate reproducible-build jobs.

