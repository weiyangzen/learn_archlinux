# Research: sources/gaming/wine/dlls/msvcm80/msvcm80.spec

Source group: `group-019133-6a8c2ca90eb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcm80/Makefile.in`

**Purpose**
Build definition for Wine’s `msvcm80.dll` shim/stub module.

**Important symbols/configuration**
- `MODULE = msvcm80.dll`: names the produced DLL.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: loader hint to prefer native (Windows) DLL when available.
- `SOURCES = msvcm_main.c`: only one C source file is compiled into this module.

**Dependencies**
- Wine build system (`Makefile.in` conventions, `Wb` linker/backend flags).
- Runtime behavior depends on Wine DLL resolution policy plus presence of native `msvcm80.dll`.

**Integration role**
- Minimal integration point: exposes an ABI surface via `.spec` while implementing only a tiny subset in `msvcm_main.c`.
- Designed as fallback/placeholder rather than full STL runtime implementation.

**Risks**
- Very thin implementation means many imports resolve to stubs only.
- `--prefer-native` can create behavior differences between systems with/without native VC++ runtime installed.

**Study notes**
- This file signals intent: compatibility-first export presence, not functional parity.
- Validate with runtime tests both with and without native override to understand fallback paths.

---

## `sources/gaming/wine/dlls/msvcm80/msvcm80.spec`

**Purpose**
Defines exported symbols and calling conventions for `msvcm80.dll` (ABI contract), mostly as stubs.

**Important symbols/configuration**
- Large set of mangled C++ exports for stdlib/locale/iostream/math/thread/runtime helper APIs.
- Architecture-qualified exports (`-arch=win32` / `-arch=win64`) preserve ABI-specific decorated names.
- Only a few entries map to implemented C functions:
  - `CrtImplementationDetails_DoDllLanguageSupportValidation`
  - `CrtImplementationDetails_RegisterModuleUninitializer`
  - `CrtImplementationDetails_ThrowModuleLoadException`
  - `CrtImplementationDetails_ThrowModuleLoadException_inner`
  - `CrtImplementationDetails_ThrowNestedModuleLoadException`
  - `__setusermatherr_m`
- Most others are explicit `@ stub`, including common C++ runtime/locale helpers and thread helpers.

**Dependencies**
- Wine spec loader/export generator.
- Consumers are binaries linked against VC8 C++ runtime (`msvcm80` symbol set).

**Integration role**
- Primary compatibility layer: lets binaries load by satisfying import table symbol names.
- Works with `msvcm_main.c` for limited callable exports; remaining API surface is non-functional placeholders.

**Risks**
- Import resolution may succeed while functionality silently fails (stub paths).
- High regression risk for apps that actually execute exported STL/locale/thread routines.
- ABI correctness is name-level mostly; semantic behavior is largely absent.

**Study notes**
- Prioritize mapping which exports are hit in target games/apps (relay logs, import tracing).
- Compare against native export list to identify high-value missing implementations.
- Stub density suggests this DLL is primarily a load-enabler, not a runtime-complete replacement.

---

## `sources/gaming/wine/dlls/msvcm80/msvcm_main.c`

**Purpose**
Implements the small subset of `msvcm80` exports that are not pure spec stubs.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(msvcm)`: debug channel for logging.
- Implemented functions (all currently stubbed with `FIXME` logs):
  - `CrtImplementationDetails_DoDllLanguageSupportValidation`
  - `CrtImplementationDetails_RegisterModuleUninitializer(void *handler)`
  - `__setusermatherr_m(void *handler)`
  - `CrtImplementationDetails_ThrowModuleLoadException(void *message)`
  - `CrtImplementationDetails_ThrowModuleLoadException_inner(void *message, void *inner)`
  - `CrtImplementationDetails_ThrowNestedModuleLoadException(void *inner, void *nested)`

**Dependencies**
- Headers: `windef.h`, `winbase.h`, `wine/debug.h`, plus standard `stdarg.h`.
- Logging infrastructure via Wine debug macros (`FIXME`).

**Integration role**
- Concrete backing for the non-`@ stub` entries in `msvcm80.spec`.
- Current behavior is no-op + diagnostic logging, useful for tracing missing runtime behavior.

**Risks**
- Exception-related helpers are stubbed, so managed/native module-load error flows are not modeled.
- `__setusermatherr_m` ignores handler registration, possibly breaking numeric error customization.
- Stubbed validation/uninitializer hooks may hide lifecycle bugs in mixed-mode modules.

**Study notes**
- Function comments indicate uncertain signature semantics (`__setusermatherr_m`), a likely research gap.
- Next implementation candidates should be driven by observed call frequency in real workloads.
- Keep logs enabled during app startup to identify which of these stubs are exercised.

