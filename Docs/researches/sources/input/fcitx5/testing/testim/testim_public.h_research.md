# Research: sources/input/fcitx5/testing/testim/testim_public.h

Source group: `group-022645-9b3071b5e22f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/testing/testim/CMakeLists.txt`
- **Purpose**: Builds and installs a testing input method addon `testim`, then exports its module interface for other components/tests.
- **Important symbols/config**:
  - `add_fcitx5_addon(testim testim.cpp)` defines addon target.
  - `target_link_libraries(testim Fcitx5::Core)` binds to core runtime APIs.
  - `install(TARGETS...)` installs shared object into `FCITX_INSTALL_ADDONDIR`.
  - `install(FILES testim.conf...)` installs addon metadata into testing addon data dir.
  - `fcitx5_export_module(TestIM ... HEADERS testim_public.h INSTALL)` exposes callable addon API metadata/header.
- **Dependencies**: Fcitx5 CMake macros + `Fcitx5::Core`.
- **Integration role**: Connects source, runtime loading metadata, and exported function declarations so test infrastructure can load and call `TestIM`.
- **Risks**: Install dir/config mismatch can make addon undiscoverable; export/header mismatch can break cross-addon calls.
- **Study notes**: `fcitx5_export_module` is key to understanding how `FCITX_ADDON_DECLARE_FUNCTION` consumers find `setHandler`.

### `sources/input/fcitx5/testing/testim/testim.conf`
- **Purpose**: Runtime addon manifest for Fcitx addon loader.
- **Important symbols/config**:
  - `[Addon]` declares `Name=testim`, `Type=SharedLibrary`, `Library=libtestim`, `Category=InputMethod`.
  - `[Addon/Dependencies]` requires `core:@PROJECT_VERSION@`.
- **Dependencies**: Core addon at matching project version.
- **Integration role**: Loader uses this file to classify and load `libtestim` as an input method addon.
- **Risks**: Wrong library basename or dependency version token prevents loading.
- **Study notes**: `Library=libtestim` must align with produced target naming conventions at install/runtime.

### `sources/input/fcitx5/testing/testim/testim.cpp`
- **Purpose**: Implements `TestIM` behavior and registers addon factory.
- **Important symbols/config**:
  - `TestIM::keyEvent(...)` logs key events and forwards to optional handler callback.
  - `TestIMFactory : AddonFactory` creates `TestIM(manager->instance())`.
  - `FCITX_ADDON_FACTORY_V2(testim, fcitx::TestIMFactory)` registers factory entrypoint.
- **Dependencies**: `testim.h`, `fcitx/addonfactory.h`, `fcitx/addonmanager.h`, logging macro `FCITX_INFO`.
- **Integration role**: Runtime path from addon loading -> factory creation -> engine key event interception for tests.
- **Risks**: Callback can mutate `KeyEvent` unexpectedly in tests; no guard/log-level control may create noisy output.
- **Study notes**: Key design is “pass-through with hook”: default behavior is observation, optional injected handler adds controllable test behavior.

### `sources/input/fcitx5/testing/testim/testim.h`
- **Purpose**: Defines `TestIM` input method engine class and private handler export.
- **Important symbols/config**:
  - Inherits `InputMethodEngine`.
  - `listInputMethods()` returns 3 synthetic entries: `keyboard-us`, `testim`, `testim2`.
  - `keyEvent(...)` override declared.
  - `setHandler(...)` stores `std::function` callback.
  - `FCITX_ADDON_EXPORT_FUNCTION(TestIM, setHandler)` exports callable function from addon instance.
- **Dependencies**: `fcitx/inputmethodengine.h`, `fcitx/instance.h`, `testim_public.h`, STL functional/vector.
- **Integration role**: Defines test IM identities and the hook point that external test code can set via addon function export.
- **Risks**: Raw `Instance *` lifetime assumptions; callback state is mutable and not visibly synchronized.
- **Study notes**: `setHandler` is intentionally private but exported, indicating API is for addon-call interface rather than normal class consumers.

### `sources/input/fcitx5/testing/testim/testim_public.h`
- **Purpose**: Public declaration header for calling exported `TestIM::setHandler` across addon boundaries.
- **Important symbols/config**:
  - `FCITX_ADDON_DECLARE_FUNCTION(TestIM, setHandler, void(std::function<void(const InputMethodEntry &, KeyEvent &)>));`
- **Dependencies**: `fcitx/addoninstance.h`, `fcitx/inputcontext.h`, `fcitx/inputmethodentry.h`, `<string>`.
- **Integration role**: Consumer-side declaration that pairs with `FCITX_ADDON_EXPORT_FUNCTION` in `testim.h` and module export in CMake.
- **Risks**: Signature drift between declare/export definitions would cause compile/runtime incompatibility.
- **Study notes**: This file is the stable boundary for tests/tools invoking `setHandler`; keep it minimal and strictly synchronized with implementation signature.

