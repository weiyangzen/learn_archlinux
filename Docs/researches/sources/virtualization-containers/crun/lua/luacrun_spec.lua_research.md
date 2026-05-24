# Research: sources/virtualization-containers/crun/lua/luacrun_spec.lua

Source group: `group-029453-c124eea8cca4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/crun/lua/README.md`
- **Purpose:** User-facing guide for Lua bindings around `libcrun`; explains build modes, usage, test setup, and runtime caveats.
- **Important config/options:** `--with-lua-bindings`, `--enable/disable-lua-path-guessing`, and for regular module-only build: `--disable-libcrun --disable-crun --enable-shared`.
- **Dependencies:** libcrun build deps, Lua 5.4 dev files, LuaRocks 3.x; tests add `busted`, `dkjson`, `luaposix`; tooling includes `sed/git/zip`.
- **Integration role:** Defines expected packaging flow (`make dist-luarock`, then optional binary rock via `luarocks build ... --pack-binary-rock`) and runtime loading expectations.
- **Risks/quirks:** First `require "luacrun"` may restart interpreter once due anti-attack protection tied to CVE-2019-5736 mitigation; REPL first load can reset state.
- **Study notes:** Recommended practice is loading `luacrun` at process entry (Lua `require` early or C `luaL_requiref`) to hide restart side effect.

### `sources/virtualization-containers/crun/lua/lua_crun.c`
- **Purpose:** Core C binding exposing a low-level Lua interface to `libcrun` (context/container lifecycle, status, iteration, update/exec, verbosity).
- **Important symbols/configuration:**
  - Metatable tags: `crun-ctx`, `crun-container`, `crun-containers-iterator`.
  - Export entrypoint: `luaopen_luacrun`.
  - Main APIs: `new_ctx`, `container_spec`, `new_container_from_{string,file}`, ctx methods (`run/create/delete/kill/start/status/iter_names/update`), verbosity getters/setters.
  - Error helpers: `luacrun_error`, `luacrun_set_error`, macro `luacrun_SoftErrIf`.
  - Context field/userdata retention via uservalues (string lifetime management for `libcrun_context_t` pointers).
- **Dependencies:** Lua C API (`lua.h`, `lauxlib.h`) + libcrun headers (`container.h`, `status.h`, `utils.h`, `error.h`) + parser/schema helpers used for `update`.
- **Integration role:** Acts as thin translation layer from Lua values to `libcrun` calls, including data marshaling, GC finalizers, and Lua-style `(result|nil, err)` returns.
- **Risks/defects visible in file:**
  - `container_spec` uses fixed 4096 buffer; large specs risk truncation/incorrect length handling.
  - `ctx_setup` args handling appears fragile: index usage and C array indexing (`argv[i]`) are suspicious for off-by-one/out-of-bounds.
  - `status` annotations table population appears inconsistent (writes keyed values to status table index, then sets `annotations` field).
  - Inconsistent error semantics in some branches (`false` without detailed error when `crun_err == NULL`).
- **Study notes:** The code intentionally manages Lua object lifetimes via userdata/uservalues to keep C pointers stable; review stack discipline and table index paths carefully when auditing behavior.

### `sources/virtualization-containers/crun/lua/luacrun.d.tl`
- **Purpose:** Teal type declaration/spec for the Lua binding API surface.
- **Important symbols:** `luacrun` record, `Ctx`/`Container` userdata records, `ContainerStat`, `ContainerRunFlags`, `CtxOpts`, and method/function signatures.
- **Dependencies:** Teal typing ecosystem (declaration consumed by typed Lua tooling); maps directly to runtime module `luacrun`.
- **Integration role:** Documents intended API contracts and return conventions (`value|nil, err|nil`) for users and editors.
- **Risks/mismatches vs C file:**
  - Declares `VERBOSITY_ERROR`/`WARNING` but not `VERBOSITY_DEBUG` though C exports it.
  - Top-level iterator name differs (`iter_containers_names` vs C `iter_container_names`).
  - `new_ctx` typed as requiring `opts`, while C accepts nil/none.
  - `CtxOpts.args` typed required table, but C path allows nil.
- **Study notes:** Treat this as “intent + hints,” not fully authoritative ABI; validate names/signatures against `lua_crun.c` during integration.

### `sources/virtualization-containers/crun/lua/luacrun.rockspec`
- **Purpose:** LuaRocks package recipe for `luacrun`.
- **Important configuration:**
  - `rockspec_format = "3.0"`, `supported_platforms = {'linux'}`, `dependencies = {"lua >= 5.4"}`.
  - Build via `type = "command"` and `./configure ... --disable-lua-path-guessing --disable-crun --disable-libcrun --enable-shared --with-lua-bindings`.
  - Version/source placeholders: `@CLEANVERSION`, `@RELEASEVERSION`.
- **Dependencies:** Requires release tarball containing proper build assets; relies on autotools + make path variables from LuaRocks.
- **Integration role:** Distribution bridge from crun release artifacts to LuaRocks install flow.
- **Risks:** Header warning says not to use this file directly for source-rock creation; generated rock may miss required files unless produced via `make dist-luarock`.
- **Study notes:** This rockspec is template-driven and release-pipeline dependent, not a standalone development build script.

### `sources/virtualization-containers/crun/lua/luacrun_spec.lua`
- **Purpose:** Busted test suite covering API basics and end-to-end container lifecycle behavior.
- **Important symbols/tests:**
  - Helpers: `mktestenv`, `makedirs`, `cp`.
  - Validates `container_spec` JSON shape, `new_ctx`, container creation from JSON, method aliasing (`ctx.create == luacrun.create_container`), lifecycle (`create/start/status/delete`), iterator empty/non-empty behavior, accessor setters/getters.
- **Dependencies:** `busted`, `dkjson`, `luaposix` modules; `INIT` env var pointing to compiled test init binary.
- **Integration role:** Regression coverage for bindings + runtime interactions with crun state directories and rootfs scaffolding.
- **Risks/limitations:**
  - Strong environment coupling (Linux/container runtime features, `INIT`, filesystem layout).
  - Busy-wait loop for exit status can spin or hang if container state never transitions.
  - Temp test dirs are created but not visibly cleaned in this file.
- **Study notes:** Good reference for practical API usage patterns (`ctx:iter_names()`, `ctx:status()`, rootless/root config shaping).

