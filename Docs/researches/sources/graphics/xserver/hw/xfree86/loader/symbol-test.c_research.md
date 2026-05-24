# Research: sources/graphics/xserver/hw/xfree86/loader/symbol-test.c

Source group: `group-022391-a9250e20c0e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/loader/loader.c`

- **Purpose:** Low-level dynamic loader shim around `dlopen`/`dlsym`/`dlclose`, plus ABI/version logging and loader option flags.
- **Important symbols/config:**
  - `LoaderInit()` logs module ABI classes from `LoaderVersionInfo`.
  - `LoaderOpen()` loads module with `RTLD_LAZY | RTLD_GLOBAL`; maps failure to `LDR_NOLOAD`.
  - `LoaderSymbol()` resolves from `RTLD_DEFAULT`, then fallback `dlopen(NULL, ...)` global scope.
  - `LoaderSymbolFromModule()` expects `handle` as `ModuleDescPtr` and resolves via `mod->handle`.
  - `LoaderOptions`, `LoaderSetOptions()`, `LoaderShouldIgnoreABI()` control ABI mismatch policy (`LDR_OPT_ABI_MISMATCH_NONFATAL`).
  - `LoaderGetABIVersion()` maps ABI class strings to compiled server ABI versions.
- **Dependencies:** `os.h` logging APIs, `loader.h` (`LoaderVersionInfo`), `loaderProcs.h` (`ModuleDescPtr`), system `dlfcn`.
- **Integration role:** Runtime glue used by higher-level module manager (`loadmod.c`) to open modules and fetch exported module entry data.
- **Risks:** Type contract is implicit (`void *handle` but cast to `ModuleDescPtr`), global mutable `LoaderOptions`, and no thread-safety guarantees.
- **Study notes:** This file does not implement policy-heavy checks; it provides primitives consumed by `LoadModule()`.

---

## `sources/graphics/xserver/hw/xfree86/loader/loader.h`

- **Purpose:** Public/internal loader header for core version metadata and minimal API surface.
- **Important symbols/config:**
  - `ModuleVersions` struct defines server-side compiled ABI/version set.
  - `extern const ModuleVersions LoaderVersionInfo;` is the canonical version source.
  - `extern unsigned long LoaderOptions;` exposes loader behavior flags.
  - Declares `LoaderOpen(const char *, int *)`.
- **Dependencies:** X11 portability headers (`Xosdefs.h`, `Xfuncproto.h`, `Xmd.h`), optional `xorg-config.h`.
- **Integration role:** Shared contract between loader implementation and module management logic.
- **Risks:** Narrow declaration surface here; most loader API is in `loaderProcs.h`, so callers need both headers and correct separation.
- **Study notes:** Treat this as version/option definition header more than full loader API.

---

## `sources/graphics/xserver/hw/xfree86/loader/loaderProcs.h`

- **Purpose:** Main loader procedure/interface header and module descriptor type definition.
- **Important symbols/config:**
  - `ModuleDesc` tree structure: `child/sib/parent`, `handle`, setup/teardown callbacks, `VersionInfo`.
  - Core APIs: `LoadModule`, `LoadSubModule` (declared in C file), `DuplicateModule`, unload functions, path/options helpers.
  - Option flag: `LDR_OPT_ABI_MISMATCH_NONFATAL`.
- **Dependencies:** `xf86Module.h` for `XF86ModuleVersionInfo`, callback types, requirement structs.
- **Integration role:** Connects DDX/server components to loader lifecycle (discover, load, validate, wire parent-child, unload).
- **Risks:** API uses raw pointers and sentinel return semantics (e.g., built-in module handling in C file), requiring disciplined caller behavior.
- **Study notes:** `ModuleDesc` ownership/lifetime is central; child/sibling graph cleanup correctness depends on unload path.

---

## `sources/graphics/xserver/hw/xfree86/loader/loadmod.c`

- **Purpose:** High-level module lifecycle manager: search paths, canonical naming, regex matching, ABI/version validation, setup/teardown, unload, and directory listing.
- **Important symbols/config:**
  - `LoaderVersionInfo` definition binds server ABI constants (`ABI_*_VERSION`).
  - Path handling: `defaultPathList`, `LoaderSetPath()`, `InitPathList()` (absolute paths only, comma-separated).
  - Discovery: `stdSubdirs` (`"", input/, drivers/, extensions/`), recursive `FindModuleInSubdir()`, `FindModule()`.
  - Name/pattern logic: `stdPatterns` (`lib*.so`, `*_drv.so`, `*.so`; cygwin variants), `LoaderGetCanonicalName()`, `InitPatterns()`.
  - Validation: `CheckVersion()` enforces module/server ABI compatibility and caller `XF86ModReqInfo`.
  - Loading pipeline: `LoadModule()` finds module, `LoaderOpen()`, resolves `<name>ModuleData`, runs setup callback, stores teardown/version info.
  - Built-in bypass: `compiled_in_modules` returns sentinel `(ModuleDescPtr)1`.
  - Unload path: `UnloadModule()`, `UnloadSubModule()`, `RemoveChild()`, `LoaderErrorMsg()`.
- **Dependencies:** `dix.h`, `os.h`, loader headers, `xf86Module.h`, POSIX (`dirent`, `regex`, `stat`, `limits.h`), dynamic loader APIs.
- **Integration role:** Core runtime plugin framework for Xorg DDX modules; mediates filesystem/module naming conventions with ABI-safe activation.
- **Risks:**
  - Sentinel pointer `1` for built-ins is fragile and non-type-safe.
  - Recursive directory/module traversal could be expensive on large trees.
  - Uses global mutable state (`defaultPathList`, `LoaderOptions`) and non-reentrant tokenization (`strtok` in path init).
  - ABI minor-version acceptance logic is strict in one direction and marked with an in-code ambiguity comment.
- **Study notes:** Read `LoadModule()` + `CheckVersion()` together; that pair defines most functional and compatibility behavior.

---

## `sources/graphics/xserver/hw/xfree86/loader/meson.build`

- **Purpose:** Build wiring for loader library and a symbol-resolution test utility.
- **Important symbols/config:**
  - `srcs_xorg_loader = ['loader.c', 'loadmod.c']`.
  - `static_library('xorg_loader', ...)` with `common_dep` and `dl_dep`.
  - `executable('xorg_symbol_test', 'symbol-test.c', dependencies: dl_dep)`.
- **Dependencies:** Meson targets rely on include dirs `inc`, `xorg_inc`, compile args `xorg_c_args`, and dynamic linker dep `dl_dep`.
- **Integration role:** Produces reusable static loader component and standalone diagnostics tool for module symbol resolution.
- **Risks:** Static library means symbol visibility/ordering issues are deferred to final link stage of server binaries.
- **Study notes:** `xorg_symbol_test` is intentionally independent from loader internals; it tests plain linker/runtime behavior.

---

## `sources/graphics/xserver/hw/xfree86/loader/symbol-test.c`

- **Purpose:** Minimal CLI diagnostic that `dlopen`s provided module paths in order with eager symbol resolution.
- **Important symbols/config:**
  - `dlopen(argv[i], RTLD_GLOBAL | RTLD_NOW)` forces immediate dependency resolution and exports symbols globally for subsequent modules.
  - Exits on first failure and prints `dlerror()`.
- **Dependencies:** libc stdio/stdlib and `dlfcn`.
- **Integration role:** Quick external check for inter-module symbol dependency ordering problems outside full X server startup.
- **Risks:** No unload/cleanup, no ABI/version checks, no path discovery; it validates loader/linker behavior only.
- **Study notes:** Useful for reproducing unresolved symbol failures deterministically by controlling module load sequence.

