# Research: sources/desktop/plasma-desktop/runners/CMakeLists.txt

Source group: `group-012390-6df160003e1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/runners/CMakeLists.txt`

**Purpose**
- Defines build setup for the `runners` subtree and delegates actual runner builds to child directories.

**Important symbols / configuration**
- `add_definitions(-DKRUNNER_DISABLE_DEPRECATED_BEFORE_AND_AT=0x055b00)`
  - Adds a global preprocessor define for this directory scope (and subdirs).
  - Sets a deprecation cutoff for KRunner APIs at hex version `0x055b00`.
- `add_subdirectory(plasma-desktop)`
- `add_subdirectory(keys)`
- `add_subdirectory(kwin)`
  - Registers three runner-related components for compilation/configuration.

**Dependencies**
- Implicitly depends on CMake project structure and the existence of subdirectories:
  - `runners/plasma-desktop`
  - `runners/keys`
  - `runners/kwin`
- Deprecation macro implies dependency on KRunner/KF headers honoring `KRUNNER_DISABLE_DEPRECATED_BEFORE_AND_AT`.

**Integration role**
- Acts as an aggregator node in the build graph: central place where runner modules are enabled and where deprecation policy is applied consistently across them.

**Risks**
- Directory-wide `add_definitions` is broad; can unintentionally affect all targets in subdirs.
- Hardcoded deprecation threshold may break builds when APIs are removed/renamed across Frameworks upgrades.
- Missing/renamed subdirectories will fail CMake configure early.

**Study notes**
- Trace this macro usage in runner source files to confirm which APIs are gated.
- Check child `CMakeLists.txt` files for target-level overrides or additional compile definitions.
- If modernizing, compare with target-scoped `target_compile_definitions` to reduce global side effects.

