# Research: sources/input/fcitx5/test/addon/dummyaddon_public.h

Source group: `group-022638-968335085452`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/test/addon/CMakeLists.txt`
- **Purpose**: Defines test add-on build targets and a helper target that stages required `.conf` files into the test add-on binary directory.
- **Important symbols/config**:
  - `add_fcitx5_addon(dummyaddon ...)` and `add_fcitx5_addon(dummyaddondeps ...)`: builds two test add-on shared modules.
  - `target_link_libraries(...)`: `dummyaddon` links `Fcitx5::Core`; `dummyaddondeps` links `Fcitx5::Utils`.
  - `COPY_ADDON_DEPENDS`: dependency list of generated config intermediates (`*.conf.in-fmt`) plus optional keyboard/xim entries.
  - Feature gates: `ENABLE_KEYBOARD`, `ENABLE_X11` conditionally extend both dependencies and copy steps.
  - `copy-addon` custom target with multiple `POST_BUILD` copy commands.
- **Dependencies**:
  - Generated configs from other build outputs under `${PROJECT_BINARY_DIR}` (modules, IM/frontend components).
  - Static test configs under `${PROJECT_SOURCE_DIR}/testing/...`.
  - CMake command-line copy utility (`${CMAKE_COMMAND} -E copy`).
- **Integration role**: Acts as test-environment assembly glue so add-on tests can find module/frontend/input-method config files in one location.
- **Risks**:
  - Tight coupling to hardcoded paths; upstream layout changes can silently break staging.
  - `POST_BUILD` copy commands do not show explicit existence checks here; missing producer targets/files may fail late.
  - Conditional copy logic must stay aligned with actual feature toggles to avoid partial test environments.
- **Study notes**:
  - Track where `unicode.conf.in-fmt`, etc., are generated to understand full dependency graph.
  - Verify whether `copy-addon` is wired into test targets or must be invoked explicitly.

## `sources/input/fcitx5/test/addon/dummyaddon.cpp`
- **Purpose**: Minimal test add-on implementation exposing callable exported functions through Fcitx add-on macro interfaces.
- **Important symbols/config**:
  - `DummyAddon : fcitx::AddonInstance` with methods:
    - `int addOne(int)` returns `a + 1`.
    - `const Data &testCopy()` returns internal `data_`.
  - `FCITX_ADDON_EXPORT_FUNCTION(DummyAddon, addOne/testCopy)`: exports methods to add-on call framework.
  - `DummyAddonFactory : fcitx::AddonFactory` overriding `create(...)`.
  - `FCITX_ADDON_FACTORY_V2_BACKWARDS(dummyaddon, DummyAddonFactory)`: registers factory entry point (with backward-compatible macro variant).
- **Dependencies**:
  - Fcitx core add-on APIs: `addonfactory.h`, `addoninstance.h`.
  - Shared test type contract from `dummyaddon_public.h`.
- **Integration role**: Serves as a controlled add-on for exercising add-on function declaration/export/invocation paths and object-copy semantics via `Data`.
- **Risks**:
  - `testCopy()` exposes internal object reference; misuse outside expected call patterns could create lifetime assumptions in tests.
  - Backward-compatible factory macro implies ABI/loader behavior expectations; changes in macro contract can affect loading.
- **Study notes**:
  - Pair with call sites using `FCITX_ADDON_DECLARE_FUNCTION` wrappers to see how exported functions are resolved and invoked.
  - Validate that `Data` copy behavior is intentionally asserted by tests.

## `sources/input/fcitx5/test/addon/dummyaddon_public.h`
- **Purpose**: Public interface contract for the dummy add-on, including exported function declarations and shared data type used by tests.
- **Important symbols/config**:
  - `class Data`:
    - Default ctor keeps `copy_ = false`.
    - Copy ctor sets `copy_ = true` (copy-detection marker).
    - `isCopy()` observer.
  - `FCITX_ADDON_DECLARE_FUNCTION(DummyAddon, addOne, int(int));`
  - `FCITX_ADDON_DECLARE_FUNCTION(DummyAddon, testCopy, const Data &());`
- **Dependencies**:
  - `fcitx-utils/metastring.h` and `fcitx/addoninstance.h` for macro/type support.
- **Integration role**: Defines the compile-time API used by test code (and potentially other modules) to call into the dummy add-on through Fcitx’s add-on function system.
- **Risks**:
  - Returning `const Data &` across boundary depends on stable object lifetime in provider (`DummyAddon` instance).
  - `Data` copy-flag semantics are simple but easy to misread if move/copy elision behavior is part of test expectations.
- **Study notes**:
  - Check tests for whether they assert `isCopy()` true/false to validate reference-vs-copy behavior of add-on calls.
  - Keep macro signatures synchronized with implementation names/signatures in `dummyaddon.cpp`.

## `sources/input/fcitx5/test/addon/dummyaddondeps.cpp`
- **Purpose**: Lightweight add-on-related object focused on logging dependency/link behavior.
- **Important symbols/config**:
  - `FCITX_DEFINE_LOG_CATEGORY(dummyaddondeps, "dummyaddondeps");` defines a log category.
  - Static lambda initializer sets global log rule: `fcitx::Log::setLogRule("default=3");`.
- **Dependencies**:
  - `fcitx-utils/log.h` only; aligns with CMake linking to `Fcitx5::Utils`.
- **Integration role**: Likely used to validate that an add-on module with util/log dependencies initializes correctly and can adjust logging at load time.
- **Risks**:
  - Static initialization has global side effects (log rule mutation), which can impact unrelated tests depending on process-level logging state.
  - Initialization order interactions may make behavior sensitive when combined with other static initializers.
- **Study notes**:
  - Identify loader path for this module to confirm when static init runs (module load vs process start).
  - Check test isolation strategy around global log-rule changes.

