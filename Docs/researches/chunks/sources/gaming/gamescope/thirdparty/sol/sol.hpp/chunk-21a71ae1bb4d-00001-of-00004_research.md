## `sources/gaming/gamescope/thirdparty/sol/sol.hpp` (chunk `00001/00004`, bytes `0-262144`)

### Purpose
This chunk is the front half of a generated single-header **sol2** distribution (`sol.hpp`), providing the compile-time/platform configuration layer plus core type traits, forward declarations, Lua compatibility shims, and foundational utility types used by the rest of the binding library.

### Important Symbols / Configuration
- Version and build identity:
  - `SOL_VERSION_*` macros report `3.2.3`.
  - Header comment says generated with sol `v3.3.1` (potential version-string mismatch worth validating).
- Global feature toggles follow the `*_I_` pattern with tri-state logic (`SOL_ON/OFF/DEFAULT_*`) and helpers like `SOL_IS_ON(...)`.
- Key toggles seen here:
  - Runtime/safety: `SOL_ALL_SAFETIES_ON`, `SOL_SAFE_*`, `SOL_NUMBER_PRECISION_CHECKS`, `SOL_PRINT_ERRORS`.
  - ABI/build: `SOL_DLL`, `SOL_HEADER_ONLY`, `SOL_BUILD`, `SOL_UNITY_BUILD`, linkage macros (`SOL_API_LINKAGE_I_`, `SOL_FUNC_DECL_I_`, etc.).
  - Language/runtime: `SOL_EXCEPTIONS`, `SOL_RTTI`, `SOL_USE_NOEXCEPT_FUNCTION_TYPE`, `SOL_STD_VARIANT`, `SOL_USE_BOOST`.
  - Lua integration: `SOL_USE_LUA_HPP`, `SOL_USING_CXX_LUA`, `SOL_USE_LUAJIT`, `SOL_LUA_VERSION_I_`, compatibility-layer control.
- Public/core types introduced:
  - Reference/table/function/object families (`reference`, `table`, `function`, `state`, etc.).
  - `basic_bytecode`/`bytecode` and dump writer.
  - `error` exception type.
  - `optional` implementation (custom fallback + `std::optional`/boost integration).
  - Wrapper/adaptor types (`as_table_t`, `nested`, `light`, `user`, `closure`, `policy_wrapper`, `new_table`, enums for Lua status/meta functions).

### Dependencies
- Lua C API headers: `lua.h`, `lauxlib.h`, `lualib.h`, optionally `lua.hpp`, and optionally `luajit.h`.
- Standard library heavy use: type traits, tuples, optional, variant, memory, string_view, containers, functionals.
- Optional boost path (`boost::optional`, `boost/version.hpp`).
- Embedded compatibility code (`compat-5.3.h` + inline `compat-5.3.c.h`) for older Lua APIs.

### Integration Role
This chunk establishes the **policy and ABI surface** that all later sol2 components depend on. It decides behavior at compile time (safety, exception propagation, Lua version compatibility, linkage/export rules) and provides the primitive types/meta-programming utilities that higher-level stack/table/function bindings in later chunks will build on.

### Risks / Maintenance Concerns
- **Macro configuration drift:** many user-definable flags can silently alter ABI/behavior across translation units.
- **Version ambiguity:** comment says generated with `v3.3.1`, macros say `3.2.3`; verify provenance before upgrading/patching.
- **Exception/LuaJIT edge behavior:** `SOL_PROPAGATE_EXCEPTIONS` and trampoline logic vary by LuaJIT/version/platform.
- **Header size and compile cost:** huge template/meta surface + embedded compat C source can increase build times and diagnostics complexity.
- **Potential ODR/build-mode hazards:** mixing `SOL_HEADER_ONLY`, `SOL_UNITY_BUILD`, `SOL_DLL`, or inconsistent define sets across targets can cause subtle link/runtime issues.

### Study Notes (for next chunks)
- Trace where `SOL_SAFE_*` and `default_safe_function_calls` are consumed in call paths.
- Follow `meta::bind_traits` and function wrapping into actual stack invocation code.
- Inspect later definitions of `state`, `table`, `function`, and error-handling boundaries.
- Confirm whether project build sets any `SOL_*` overrides (CMake/compile flags) to understand effective runtime behavior.
