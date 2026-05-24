# Research: sources/input/fcitx5/test/addon/fcitx5/addon/testfrontend.conf

Source group: `group-022639-22dd197ffb5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/test/addon/fcitx5/addon/testfrontend.conf`

- **Purpose**
  - Defines a test addon named `testfrontend` for Fcitx5’s addon loader, categorized as a `Frontend`.
  - Appears intended for test harness/plugin-loading validation rather than production deployment.

- **Important symbols/configuration**
  - `[Addon]`:
    - `Name=testfrontend`
    - `Type=SharedLibrary` (expects runtime-loadable shared object)
    - `Library=libtestfrontend` (logical/actual library target name used by loader/build)
    - `Category=Frontend`
  - `[Addon/Dependencies]`:
    - `0=core:@PROJECT_VERSION@` (depends on `core` addon/component with build-time version substitution token)

- **Dependencies**
  - Explicit dependency on `core` at `@PROJECT_VERSION@` (likely replaced by CMake/configure step).
  - Implicit runtime dependency on presence/loadability of `libtestfrontend` shared library.

- **Integration role**
  - Participates in Fcitx5 addon metadata discovery for tests.
  - Ensures frontend-category plugin dependency graph includes `core` before this addon loads.

- **Risks / gotchas**
  - If `@PROJECT_VERSION@` is not substituted, dependency resolution may fail.
  - `Library` name mismatch vs produced `.so` can break loader tests.
  - Shared-library loading adds ABI/runtime-link risks in CI environments.

- **Study notes**
  - Compare with non-test frontend addon configs to confirm required key set.
  - Verify where `@PROJECT_VERSION@` substitution is performed in test build pipeline.

---

### `sources/input/fcitx5/test/addon/fcitx5/addon/testim.conf`

- **Purpose**
  - Defines a test input-method addon `testim` in Fcitx5 metadata.
  - Used to exercise addon registration/dependency behavior for `InputMethod` category.

- **Important symbols/configuration**
  - `[Addon]`:
    - `Name=testim`
    - `Type=StaticLibrary` (linked statically, not runtime-loaded as separate shared object)
    - `Category=InputMethod`
  - `[Addon/Dependencies]`:
    - `0=core:@PROJECT_VERSION@`

- **Dependencies**
  - Explicit dependency on `core` with version token substitution.
  - No `Library=` key here, consistent with static-library style metadata in this test context.

- **Integration role**
  - Provides test coverage for static addon path, contrasting with shared-library addon (`testfrontend`).
  - Validates dependency ordering and category handling for input method addons.

- **Risks / gotchas**
  - Missing/incorrect static linkage target could make metadata valid but functionality absent in tests.
  - Same substitution risk for `@PROJECT_VERSION@`.
  - Potential confusion if tooling assumes `Library` key is always present.

- **Study notes**
  - Check parser rules for when `Library` is optional (likely type-dependent).
  - Useful pairwise comparison with `testfrontend.conf` to understand static vs shared addon expectations.

