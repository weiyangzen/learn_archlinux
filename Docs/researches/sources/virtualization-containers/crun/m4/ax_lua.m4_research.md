# Research: sources/virtualization-containers/crun/m4/ax_lua.m4

Source group: `group-029454-060af175fc58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/crun/m4/ax_lua.m4`

- **Purpose**: Autoconf-archive macro bundle (`#serial 42`) that detects a usable Lua toolchain for build configuration: interpreter, version, include flags, link flags, install dirs for Lua scripts/modules, and optional readline support.
- **Important symbols/configuration**:
  - `AX_PROG_LUA([min],[max],[if-found],[if-not-found])`: finds interpreter (`LUA`), validates version bounds, exports `LUA_VERSION`, `LUA_SHORT_VERSION`, `LUA_PLATFORM`, `LUA_PREFIX`, `LUA_EXEC_PREFIX`, `luadir`, `pkgluadir`, `luaexecdir`, `pkgluaexecdir`.
  - `AX_LUA_HEADERS(...)`: resolves `LUA_INCLUDE`, checks `lua.h`/`lualib.h`/`lauxlib.h`/`luaconf.h`, and enforces header-version == interpreter-version (except cross-compile shortcut).
  - `AX_LUA_LIBS(...)`: resolves `LUA_LIB` by searching for `lua_load` and appending needed extras (`-lm`, `-ldl`) when required.
  - `AX_LUA_READLINE(...)`: uses `AX_LIB_READLINE`; if headers are present, appends `-DLUA_USE_READLINE` to `LUA_LIBS_CFLAGS`.
  - Helper internals: `_AX_LUA_CHK_IS_INTRP` (factorial smoke test), `_AX_LUA_CHK_VER` (major/minor numeric compare), `_AX_LUA_FND_PRFX_PTH` (derive prefixed install path from `package.path`/`package.cpath`).
  - Deprecated compatibility shims: `AX_WITH_LUA` -> `AX_PROG_LUA`; `AX_LUA_HEADERS_VERSION` emits warning only.
- **Dependencies**:
  - Autoconf primitives: `AC_PROG_GREP`, `AC_PROG_SED`, `AC_PATH_PROG(S)`, `AC_CHECK_HEADERS`, `AC_SEARCH_LIBS`, `AC_COMPUTE_INT`, `AC_CACHE_CHECK`, `AC_SUBST`.
  - External macro dependency: `AX_LIB_READLINE` (from `ax_lib_readline.m4`).
  - Runtime dependency during configure: runnable Lua interpreter for probe scripts.
- **Integration role**: Build-system glue for Lua-enabled features in `crun`’s autotools flow. It standardizes how configure discovers Lua across distros and side-by-side Lua versions, and provides Automake-consumable vars for compile/link/install phases.
- **Risks / edge cases**:
  - Cross-compiling path in `AX_LUA_HEADERS` assumes header version match without verification.
  - Version comparison ignores patch level (`X.Y` only), so `5.4.x` granularity is not enforceable.
  - Prefix path match in `_AX_LUA_FND_PRFX_PTH` is substring-based (`string.find`), so non-anchored prefix collisions are possible.
  - Default include/lib path guesses may miss nonstandard or multiarch layouts unless user supplies `LUA_INCLUDE`/`LUA_LIB`.
  - Readline macro sets compile define but relies on external readline detection/link wiring behavior.
- **Study notes**:
  - This is vendored Autoconf Archive logic; upstream-style, reusable macro design with “precious” override vars (`LUA`, `LUA_INCLUDE`, `LUA_LIB`).
  - Designed explicitly for coexistence of multiple Lua ABIs (5.1/5.2/5.3/5.4 naming variants).

