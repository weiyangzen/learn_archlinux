# Research: sources/graphics/mesa/build-support/tsan-blacklist.txt

Source group: `group-020577-604fe686038e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/build-support/conftest.dyn`

**Purpose**
- Linker export control input for a configure-time/shared-object test.
- Declares `radeon_drm_winsys_create` as a symbol that must remain externally visible.

**Important symbols/configuration**
- `radeon_drm_winsys_create;` inside a `{ ... };` export list style block.

**Dependencies**
- Depends on the symbol existing in the built objects/libraries during the conftest.
- Depends on toolchain behavior for dynamic symbol export files (linker-specific handling).

**Integration role**
- Used by Mesa build-support conftests to validate/shape symbol visibility for a Radeon DRM winsys path.
- Likely paired with linker flags in build scripts to test compatibility or produce a minimal exported ABI in test artifacts.

**Risks**
- Toolchain portability risk: export-file syntax can differ by linker/platform.
- Rename/removal of `radeon_drm_winsys_create` will break this conftest unless updated.

**Study notes**
- Track where this file is passed to `ld`/compiler driver (Meson/autotools glue) to confirm exact linker mode.
- Verify whether it is test-only or mirrors production ABI policy.

---

## `sources/graphics/mesa/build-support/conftest.map`

**Purpose**
- Version script for a conftest shared object.

**Important symbols/configuration**
- Defines `VERSION_1`.
- `global: main;` exports only `main`.
- `local: *;` hides all other symbols.

**Dependencies**
- Requires linker support for GNU-style version scripts (`--version-script`).
- Assumes test object defines `main`.

**Integration role**
- Build-support probe to verify symbol version script behavior and visibility reduction.
- Helps ensure the build system can enforce narrow exported symbol surfaces.

**Risks**
- Non-GNU or platform linkers may reject/ignore this syntax.
- If conftest code changes and lacks `main`, probe fails.

**Study notes**
- Check associated conftest compile/link command to see whether failure is used as capability detection.
- Compare with any platform-specific fallbacks in build logic.

---

## `sources/graphics/mesa/build-support/tsan-blacklist.txt`

**Purpose**
- ThreadSanitizer suppression/ignore list for known intentional races in Mesa runtime paths.

**Important symbols/configuration**
- Suppressed functions:
  - `util_queue_fence_is_signalled`
  - `util_queue_fence_signal`
  - `lp_fence_signalled`
  - `lp_fence_signal`
  - `tc_batch_execute`
  - `tc_set_driver_thread`
  - `get_max_abs_timeout_ns`
- Comments document rationale: performance optimizations, benign stale reads, debug-only race, value-invariant race.

**Dependencies**
- Consumed by TSAN instrumentation flags (`-fsanitize=thread` + ignorelist/blacklist option) in build/test configuration.
- Coupled to exact function names; refactors can invalidate suppressions.

**Integration role**
- Reduces TSAN noise so CI/developers focus on actionable data races.
- Encodes project-level race acceptability decisions across Gallium/lavapipe/Vulkan runtime areas.

**Risks**
- Over-suppression can hide real regressions if race behavior changes from benign to harmful.
- Function-name suppression is brittle across renames/inlining/LTO effects.
- “Temporary/debug” suppressions can become permanent technical debt.

**Study notes**
- Periodically re-validate each suppression under current threading model and hardware/compiler behavior.
- Prefer narrowing suppressions (callsite/type-based where possible) if TSAN tooling allows.
- Audit nearby code paths for memory-ordering assumptions not captured by comments.

