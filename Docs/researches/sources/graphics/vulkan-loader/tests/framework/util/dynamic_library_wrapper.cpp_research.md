# Research: sources/graphics/vulkan-loader/tests/framework/util/dynamic_library_wrapper.cpp

Source group: `group-021951-b8b20cfa1dfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/CMakeLists.txt`
- **Purpose:** Defines `testing_framework_util` static library for Vulkan loader test utilities.
- **Important symbols/config:** `LOADER_ENABLE_ADDRESS_SANITIZER`, `LOADER_ENABLE_THREAD_SANITIZER`, `APPLE_STATIC_LOADER`, `FRAMEWORK_CONFIG_HEADER`, Unix `-fPIC`, MSVC `/EHsc` and `/wd4458`.
- **Dependencies:** Links `loader_common_options`, `Vulkan::Headers`, `gtest`, and `${CMAKE_DL_LIBS}` on Unix/Apple.
- **Integration role:** Central build unit that exposes util headers to tests and propagates compile/link flags.
- **Risks:** Sanitizer flags are `PUBLIC` (propagate broadly); thread sanitizer also mutates `gtest` target; platform-conditional behavior can diverge across CI/OSes.
- **Study notes:** `FRAMEWORK_CONFIG_HEADER` is injected via compile definition and is critical to platform/test-path constants.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/builder_defines.h`
- **Purpose:** Macro toolkit for fluent builder-style structs used throughout test manifest/object helpers.
- **Important symbols/config:** `BUILDER_VALUE_WITH_DEFAULT`, `BUILDER_VALUE`, `BUILDER_VECTOR`, `BUILDER_VECTOR_MOVE_ONLY`.
- **Dependencies:** `<vector>`; relies on consuming types being copyable/movable per macro variant.
- **Integration role:** Reduces boilerplate in manifest and Vulkan create-info wrappers.
- **Risks:** Macro-generated APIs can hide copies, naming collisions, and debugging complexity.
- **Study notes:** `BUILDER_VECTOR` has both single-add and bulk-add methods; move-only variant intentionally only supports rvalues.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/dispatch_table.cpp`
- **Purpose:** Implements Vulkan function pointer loading for pre-instance, instance, device, and WSI calls.
- **Important symbols/config:** `get_loader_path()`, `init_vulkan_functions()`, `VK_LOADER_TEST_LOADER_PATH`, `APPLE_STATIC_LOADER`.
- **Dependencies:** `dispatch_table.h`, `env_var_wrapper.h`, filesystem/env var config, dynamic loader path constant (`FRAMEWORK_VULKAN_LIBRARY_PATH` via config header).
- **Integration role:** Bootstraps function dispatch used by tests instead of direct Vulkan linking assumptions.
- **Risks:** No null-check validation after symbol load; relies on compile-time platform macros matching runtime environment.
- **Study notes:** Constructors wire separate convenience wrappers (`InstanceFunctions`, `DeviceFunctions`) via `vkGet*ProcAddr`.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/dispatch_table.h`
- **Purpose:** Declares dispatch structs holding Vulkan function pointers and lazy-load helpers.
- **Important symbols/config:** `VulkanFunctions`, `InstanceFunctions`, `DeviceFunctions`, `load(VkInstance/ VkDevice, ...)`.
- **Dependencies:** Vulkan headers, `functions.h` (`FromVoidStarFunc`), `dynamic_library_wrapper.h`.
- **Integration role:** Typed interface layer between tests and loaded Vulkan entry points.
- **Risks:** Function pointers default to `nullptr`; callers must ensure constructor/init ran and symbols are valid.
- **Study notes:** WSI fields are conditionally compiled by `VK_USE_PLATFORM_*` macros, mirroring Vulkan platform surface feature flags.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/dispatchable_handle.h`
- **Purpose:** RAII helper to create fake Vulkan dispatchable handles backed by `VK_LOADER_DATA`.
- **Important symbols/config:** `DispatchableHandle<T>`, `set_loader_magic_value`, move-only semantics.
- **Dependencies:** `<vulkan/vk_icd.h>`, `test_defines.h` for export macro.
- **Integration role:** Provides test-owned handles with loader magic initialized for behavior tests.
- **Risks:** Assumes `T` is compatible with pointer reinterpret-cast; misuse with non-dispatchable handle types is unsafe.
- **Study notes:** Destructor and move assignment delete previous storage, preventing double-free in normal move flow.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/dynamic_library_wrapper.cpp`
- **Purpose:** Cross-platform dynamic library open/close/symbol lookup abstraction.
- **Important symbols/config:** `LibraryWrapper`, Windows long-path fallback (`\\?\`), `VK_LOADER_DISABLE_DYNAMIC_LIBRARY_UNLOADING`.
- **Dependencies:** `dynamic_library_wrapper.h`, `env_var_wrapper.h`, Win32 `LoadLibrary*`/`GetProcAddress`, Unix `dlopen/dlsym/dlclose`.
- **Integration role:** Used by `dispatch_table` to load Vulkan loader library and symbols at runtime.
- **Risks:** Hard `abort()` on failures; move-assignment does not close prior handle before overwrite (potential leak).
- **Study notes:** Unloading can be disabled by env var to aid debugging/behavior reproduction.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/dynamic_library_wrapper.h`
- **Purpose:** Declares portable `LibraryWrapper` API and platform-specific handle storage.
- **Important symbols/config:** move-only type, `get_symbol`, `operator bool`, `get_path`.
- **Dependencies:** filesystem, `functions.h`, platform headers guarded by `_WIN32` / `TESTING_COMMON_UNIX_PLATFORMS`.
- **Integration role:** Public abstraction consumed by test utility modules needing runtime symbol resolution.
- **Risks:** Compile breaks on unhandled platforms by design (`#error`); copy-disabled semantics require careful ownership flow.
- **Study notes:** API intentionally minimal to keep test loader behavior explicit.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/env_var_wrapper.cpp`
- **Purpose:** Implements environment variable reads plus RAII set/unset wrapper for test isolation.
- **Important symbols/config:** `get_env_var`, `split_env_var_as_list`, `EnvVarWrapper`, Windows error helpers.
- **Dependencies:** `wide_char_handling.h`, platform env APIs (`GetEnvironmentVariableW`/`setenv`/`unsetenv`).
- **Integration role:** Prevents env leakage between tests; used by loader-path and dynamic-library behavior paths.
- **Risks:** Unix setters ignore return codes; `split_env_var_as_list` can emit empty trailing item.
- **Study notes:** Wrapper captures initial value, removes var on construct, and restores original value on destruction.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/env_var_wrapper.h`
- **Purpose:** Declares env var helpers and RAII wrapper interface.
- **Important symbols/config:** `OS_ENV_VAR_LIST_SEPARATOR` (`;` on Windows, `:` on Unix), `EnvVarWrapper`.
- **Dependencies:** `test_defines.h` for platform grouping macros.
- **Integration role:** Shared contract used across test framework for deterministic environment setup.
- **Risks:** `get()/value()` expose raw C string pointers tied to object lifetime.
- **Study notes:** Constructor overloads support either “unset now” or “set to value now” patterns.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/equality_helpers.cpp`
- **Purpose:** Implements Vulkan-struct equality operators used in assertions/comparisons.
- **Important symbols/config:** Many `operator==` overloads for core/WSI structs, plus cross-type comparisons (`*2` structs).
- **Dependencies:** `equality_helpers.h`, Vulkan types.
- **Integration role:** Enables concise test expectations when comparing queried Vulkan properties.
- **Risks:** Manual field-by-field comparisons may drift if Vulkan structs evolve; maintenance burden is high.
- **Study notes:** Includes deep comparisons for arrays/counts (e.g., memory types/heaps) rather than shallow memcmp.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/equality_helpers.h`
- **Purpose:** Declares comparison helpers and string comparison utilities.
- **Important symbols/config:** `string_eq` overloads, many Vulkan `operator==` declarations, templated cross-type `std::vector` equality.
- **Dependencies:** `<algorithm>`, `<vector>`, Vulkan headers.
- **Integration role:** Common include for tests and helpers needing structural equality semantics.
- **Risks:** `string_eq` returns false when both pointers are null; template equality overload only applies when `T != U`.
- **Study notes:** Cross-type vector comparator relies on element-level `==`, useful for comparing old/new Vulkan struct forms.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/folder_manager.cpp`
- **Purpose:** Implements test filesystem sandbox utilities (folder lifecycle, manifests, copies, symlinks, path redirects).
- **Important symbols/config:** `fs::Folder`, `FileSystemManager`, `ManifestLocation`, death-test checks.
- **Dependencies:** `<filesystem>`, `<fstream>`, gtest internals (`InDeathTestChild`, current suite/test names), `test_defines.h`.
- **Integration role:** Core test harness for creating per-test manifest directory trees and simulated discovery locations.
- **Risks:** Prefix/path matching logic for redirects may over-match; heavy reliance on side-effectful IO and cleanup timing.
- **Study notes:** Avoids creating/deleting real dirs in death-test child processes to prevent parent/child interference.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/folder_manager.h`
- **Purpose:** Declares folder and filesystem manager interfaces for manifest test setup.
- **Important symbols/config:** `Folder::{write_manifest, copy_file, add_symlink, clear}`, `FileSystemManager` redirect APIs.
- **Dependencies:** filesystem/string containers, `test_defines.h` enums.
- **Integration role:** Header contract used by higher-level test builders to manage where manifests appear to the loader.
- **Risks:** Internal map-based storage throws on missing keys via `at()` in implementation paths.
- **Study notes:** Redirect model lets tests emulate system-visible paths mapping to controlled temp folders.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/functions.h`
- **Purpose:** Small function-pointer conversion utilities for Vulkan proc-address plumbing.
- **Important symbols/config:** `FromVoidStarFunc`, `to_vkVoidFunction`, `VulkanFunction`.
- **Dependencies:** Vulkan core types, `<string>`.
- **Integration role:** Type-erasure bridge between `void*`, `PFN_vkVoidFunction`, and typed function pointers.
- **Risks:** Reinterpret-cast conversions are inherently unsafe if caller requests wrong target type.
- **Study notes:** `FromVoidStarFunc` enables terse assignment pattern in dispatch loaders.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/get_executable_path.cpp`
- **Purpose:** Platform-specific retrieval of current executable path.
- **Important symbols/config:** `test_platform_executable_path()` implementations for Linux/macOS/BSD/QNX/Windows/Fuchsia/OpenBSD.
- **Dependencies:** platform syscalls/APIs (`readlink`, `proc_pidpath`, `sysctl`, `GetModuleFileName`, etc.), wide-char conversion on Windows.
- **Integration role:** Utility likely used for locating test binaries/resources relative to process path.
- **Risks:** Multiple error paths `return NULL` in `std::string` function (null C-string construction is undefined behavior risk); fixed 1024-byte buffers may truncate.
- **Study notes:** Some platforms intentionally return empty string (e.g., Fuchsia/OpenBSD branch).

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/get_executable_path.h`
- **Purpose:** Declares executable path helper API.
- **Important symbols/config:** `std::string test_platform_executable_path();`
- **Dependencies:** `<string>`.
- **Integration role:** Cross-platform call point for runtime path probing in tests/utilities.
- **Risks:** Contract comments mention NULL semantics despite C++ string return type mismatch.
- **Study notes:** Keep behavior expectations aligned with implementation branches (empty vs error).

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/json_writer.cpp`
- **Purpose:** Implements lightweight pretty-print JSON emitter with indentation/comma tracking.
- **Important symbols/config:** object/array start/end APIs, keyed/unkeyed add methods, `escape`, internal `stack<bool>`.
- **Dependencies:** `json_writer.h`, `wide_char_handling.h`.
- **Integration role:** Serialization backend for manifest builders in test setup.
- **Risks:** Escaping handles backslashes only (not quotes/control chars), so arbitrary strings can produce invalid JSON; no stack-underflow guard on unmatched end calls.
- **Study notes:** Uses tabs for indentation and appends into `output` string directly.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/json_writer.h`
- **Purpose:** Declares mutable JSON writing helper structure.
- **Important symbols/config:** `output`, `stack`, add methods for strings/bools/numbers/integers, Windows wide-string overloads.
- **Dependencies:** `<stack>`, `<string>`, `<filesystem>`, `wide_char_handling.h`.
- **Integration role:** Shared serialization API consumed by manifest-related code.
- **Risks:** Public mutable members allow external misuse of writer state.
- **Study notes:** Designed for deterministic manifest text generation rather than full JSON spec compliance.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/manifest_builders.cpp`
- **Purpose:** Implements JSON manifest generation for ICD and layer manifests via builder structs.
- **Important symbols/config:** `ManifestICD::get_manifest_str`, `ManifestLayer::LayerDescription::get_manifest_str`, `version_to_string`, helper print templates.
- **Dependencies:** `manifest_builders.h`, `json_writer.h`, Vulkan version macros.
- **Integration role:** Produces test manifests consumed by loader discovery tests.
- **Risks:** `Extension::get_manifest_str` writes `"spec_version"` twice (duplicate key); `version_to_string` variant concatenation appears malformed.
- **Study notes:** Layer manifest emits single `layer` object vs `layers` array depending on count.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/manifest_builders.h`
- **Purpose:** Declares fluent builders for Vulkan ICD/layer manifest contents.
- **Important symbols/config:** `ManifestVersion`, `ManifestICD`, `ManifestLayer::LayerDescription`, nested `FunctionOverride`/`Extension`.
- **Dependencies:** filesystem/vector/string, Vulkan core, `builder_defines.h`.
- **Integration role:** High-level API used in tests to define manifests without hand-writing JSON.
- **Risks:** Builder defaults may silently omit required fields if not set by caller.
- **Study notes:** `LayerDescription::Type` maps to manifest string values via `get_type_str`.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/platform_wsi.cpp`
- **Purpose:** Maps compile-time platform macros (and optional selector) to WSI extension name string.
- **Important symbols/config:** `get_platform_wsi_extension(api_selection)`, checks across `VK_USE_PLATFORM_*`.
- **Dependencies:** `platform_wsi.h`, `equality_helpers.h` for `string_eq`.
- **Integration role:** Used by Vulkan create-info wrappers to add the correct surface extension for current test target.
- **Risks:** Behavior depends on compile-time macro set; mixed macro builds use `api_selection` string switching and default fallbacks.
- **Study notes:** On Apple/Linux multi-WSI cases, selector chooses extension; otherwise returns first/default supported branch.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/platform_wsi.h`
- **Purpose:** Declares platform WSI extension resolver.
- **Important symbols/config:** `const char* get_platform_wsi_extension(const char* api_selection);`
- **Dependencies:** none beyond standard compilation.
- **Integration role:** Small abstraction to keep platform conditional logic out of higher-level wrappers.
- **Risks:** Returns raw string literal pointers; caller must not assume dynamic lifetime/state.
- **Study notes:** `api_selection` is optional and mostly relevant when multiple platform macros may be defined.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/test_defines.h`
- **Purpose:** Central test framework compile-time definitions, platform grouping, and enum types for manifest placement behavior.
- **Important symbols/config:** `FRAMEWORK_EXPORT`, `TESTING_COMMON_UNIX_PLATFORMS`, `TESTING_VULKAN_DIR`, `FRAMEWORK_CONFIG_HEADER`, `Manifest*` enums.
- **Dependencies:** included generated config header via `FRAMEWORK_CONFIG_HEADER`.
- **Integration role:** Shared configuration backbone across nearly all utility modules.
- **Risks:** Incorrect generated config/include path breaks broad swaths of tests; platform enum members vary by OS macros.
- **Study notes:** `ManifestDiscoveryType` and `ManifestLocation` encode loader discovery scenarios used by filesystem/manifest harness code.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/vulkan_object_wrappers.cpp`
- **Purpose:** Implements convenience wrappers for Vulkan structures used in test setup.
- **Important symbols/config:** `Extension::get`, `InstanceCreateInfo::get/setup_WSI`, `DeviceQueueCreateInfo`, `DeviceCreateInfo::get`.
- **Dependencies:** `vulkan_object_wrappers.h`, `platform_wsi.h`, Vulkan structs/macros.
- **Integration role:** Converts fluent-builder state into valid `Vk*CreateInfo` payloads for test calls.
- **Risks:** `DeviceCreateInfo::get()` appends queue infos without clearing prior entries (stateful repeated-call duplication risk).
- **Study notes:** `InstanceCreateInfo::get()` wires pointers directly to internal vectors/strings; wrapper object must outlive Vulkan call usage.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/vulkan_object_wrappers.h`
- **Purpose:** Declares builder-style wrappers around commonly used Vulkan structs/properties.
- **Important symbols/config:** `Extension`, `MockQueueFamilyProperties`, `InstanceCreateInfo`, `DeviceQueueCreateInfo`, `DeviceCreateInfo`.
- **Dependencies:** Vulkan core, STL containers/strings, `builder_defines.h`.
- **Integration role:** Test ergonomics layer for creating Vulkan API inputs with concise chained setters.
- **Risks:** Internal mutable vectors plus returned raw pointers make lifetime/order-of-calls important.
- **Study notes:** `setup_WSI()` is a convenience for adding `VK_KHR_surface` plus platform-specific surface extension.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/wide_char_handling.cpp`
- **Purpose:** Implements UTF-8/UTF-16 conversion on Windows and passthrough behavior elsewhere.
- **Important symbols/config:** `narrow`, `widen`; Windows uses `WideCharToMultiByte`/`MultiByteToWideChar` with `CP_UTF8`.
- **Dependencies:** `wide_char_handling.h`, Win32 API on Windows.
- **Integration role:** Shared encoding bridge for env vars, JSON/path serialization, and Win32 calls.
- **Risks:** Conversion failure returns empty string silently; caller may not distinguish “empty input” vs conversion error.
- **Study notes:** Non-Windows versions intentionally no-op to keep API uniform without UTF-16 complexity.

### FILE: `sources/graphics/vulkan-loader/tests/framework/util/wide_char_handling.h`
- **Purpose:** Declares platform-dependent `narrow`/`widen` function signatures.
- **Important symbols/config:** Windows overloads use `std::wstring`; non-Windows use `std::string` passthrough.
- **Dependencies:** `<string>`.
- **Integration role:** Header-level abstraction allowing shared callers to compile cross-platform.
- **Risks:** Signature differences across platforms can hide portability mistakes if code assumes `wstring` APIs always exist.
- **Study notes:** Included by `json_writer` and env/path helpers to avoid conditional conversions at call sites.

