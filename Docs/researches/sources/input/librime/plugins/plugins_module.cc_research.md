# Research: sources/input/librime/plugins/plugins_module.cc

Source group: `group-022699-df1be2d4d986`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/librime/plugins/CMakeLists.txt`

**Purpose**
- Defines how Librime plugins are discovered, built, and exposed, supporting both merged-plugin and per-plugin shared library modes.
- Handles external plugin loading scaffolding via a dedicated `plugins` module object target when `ENABLE_EXTERNAL_PLUGINS` is on.

**Important Symbols / Configuration**
- `ENABLE_EXTERNAL_PLUGINS`: builds `rime-plugins-objs` from `plugins_module.cc`, enables runtime plugin loading module.
- `BUILD_MERGED_PLUGINS`: merges all plugin objects/deps/modules into parent-scope aggregates instead of separate plugin libraries.
- `RIME_PLUGINS` env var: explicit plugin list override; sanitizes path/version-like suffixes and splits by spaces.
- `rime_plugin_boilerplate_src = plugin.cc`: workaround source required when creating plugin libs in some macOS/CMake setups.
- Parent exports: `rime_plugins_objs`, `rime_plugins_deps`, `rime_plugins_modules`.

**Dependencies**
- Depends on subdirectories for each plugin (`add_subdirectory(${plugin})`) to populate `plugin_name`, `plugin_objs`, `plugin_deps`, `plugin_modules`.
- Uses CMake platform/build flags (`BUILD_SHARED_LIBS`, `XCODE_VERSION`) and install/output directory vars (`RIME_PLUGINS_DIR`, `CMAKE_INSTALL_FULL_LIBDIR`).

**Integration Role**
- Central plugin build orchestrator for the repo.
- Bridges plugin-local definitions into global link-time/runtime plugin behavior.

**Risks**
- Plugin discovery via `file(GLOB "*")` may include unintended directories if tree hygiene is weak.
- Heavy reliance on subdirectory contracts (variables must be set correctly) can fail silently or late.
- Env var parsing is regex-based and potentially brittle for unusual plugin naming/layout.

**Study Notes**
- Trace one concrete plugin subdir to confirm required variable contract.
- Check where `rime_plugins_*` parent-scope vars are consumed to understand final link graph.

---

## FILE: `sources/input/librime/plugins/plugin.cc`

**Purpose**
- Empty compilation unit used solely to satisfy a CMake/macOS shared-library creation quirk.

**Important Symbols / Configuration**
- No symbols; comment documents CMake 3.13.3/macOS behavior.

**Dependencies**
- Indirect dependency on build logic in `plugins/CMakeLists.txt` where this file is added to plugin targets.

**Integration Role**
- Build-system compatibility shim; not runtime logic.

**Risks**
- Easy to remove as “dead file,” which may reintroduce platform-specific build failures.

**Study Notes**
- Confirm whether newer CMake versions still require this workaround before cleanup.

---

## FILE: `sources/input/librime/plugins/plugins_module.cc`

**Purpose**
- Implements runtime plugin discovery/loading and registers a `plugins` module that initializes dynamic plugin loading.

**Important Symbols / Configuration**
- `class PluginManager` with:
  - `LoadPlugins(path plugins_dir)`: scans directory, loads shared libs, then asks `ModuleManager` to load matching module.
  - `plugin_name_of(path)`: normalizes filename to module key by removing `librime-`/`rime-` and replacing `-` with `_`.
  - `plugin_libs_`: map of loaded `boost::dll::shared_library` handles keyed by normalized plugin name.
- `current_module_path()`:
  - Non-Windows: uses `dladdr` on `rime_require_module_plugins` symbol to locate current module path.
  - Windows: stubbed TODO returning empty path (DLL plugin loading not implemented).
- `rime_plugins_initialize()`: loads plugins from `<current module dir>/<RIME_PLUGINS_DIR>`.
- `RIME_REGISTER_MODULE(plugins)`: registers module with init/finalize hooks.

**Dependencies**
- STL/FS: `<algorithm>`, `<filesystem>`.
- Boost: `boost::algorithm::string` and `boost::dll`.
- Rime core: `build_config.h`, `common.h`, `component.h`, `module.h`, `registry.h`, `rime_api.h`.
- POSIX dynamic loader on non-Windows: `<dlfcn.h>`/`dladdr`.

**Integration Role**
- Runtime counterpart to CMake plugin packaging: after core starts module system, this module locates plugin binaries and loads them, then activates modules by normalized name through `ModuleManager`.

**Risks**
- Name normalization contract is strict; filename/module mismatch leads to warning and unloaded plugin.
- Windows path resolution is unimplemented, so plugin loading path likely nonfunctional there.
- Loading arbitrary shared objects from plugin dir increases operational/security risk if directory is writable by untrusted actors.
- Order of directory iteration is filesystem-dependent; side effects among plugins may be nondeterministic if ordering matters.

**Study Notes**
- Verify where `rime_require_module_plugins` is generated and how module init ordering is guaranteed.
- Inspect plugin module registration naming conventions to ensure compatibility with `plugin_name_of()` normalization.

