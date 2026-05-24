# Research: sources/gaming/wine/dlls/tdi.sys/tdi.sys.spec

Source group: `group-019508-96052e4d9630`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/tdi.sys/Makefile.in`

- **Purpose**: Build definition for Wine’s `tdi.sys` module (a native-subsystem DLL/driver-style binary).
- **Important symbols/configuration**:
  - `MODULE = tdi.sys`: output module name.
  - `EXTRADLLFLAGS = -Wl,--subsystem,native`: links as a Windows native subsystem binary (not Win32 GUI/console).
  - `SOURCES = main.c tdi.sys.spec`: implementation + export spec file.
- **Dependencies**:
  - Wine build system conventions for `Makefile.in`.
  - Linker support for subsystem flags.
- **Integration role**:
  - Registers `tdi.sys` in the Wine build graph and pairs C entrypoint code with ABI/export declarations in `.spec`.
- **Risks/limitations**:
  - No feature flags or conditional sources; behavior is effectively fixed to stub/minimal implementation.
  - Native subsystem choice implies kernel-adjacent expectations; mismatches can surface only at runtime.
- **Study notes**:
  - To understand runtime behavior, inspect how Wine loads `tdi.sys` and resolves `.spec` stubs.
  - Compare with fuller Wine driver modules to see expected initialization/dispatch wiring patterns.

---

### FILE: `sources/gaming/wine/dlls/tdi.sys/main.c`

- **Purpose**: Minimal driver entry implementation for `tdi.sys`; currently acts as a successful no-op initializer.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(tdi)`: enables trace logging under `tdi` channel.
  - `NTSTATUS WINAPI DriverEntry(DRIVER_OBJECT *driver, UNICODE_STRING *path)`: standard NT driver entrypoint.
  - Returns `STATUS_SUCCESS` unconditionally after `TRACE`.
- **Dependencies**:
  - NT/WDM headers: `ntstatus.h`, `winternl.h`, `ddk/wdm.h`.
  - Wine debug infra: `wine/debug.h`, `TRACE`, `debugstr_w`.
- **Integration role**:
  - Satisfies loader expectation for a valid `DriverEntry`.
  - Provides debug visibility when module is loaded, but no dispatch table, device objects, or TDI logic.
- **Risks/limitations**:
  - Silent success may let callers assume functionality exists when it does not.
  - No validation for `path`/`driver` usage beyond logging; no setup/teardown symmetry.
- **Study notes**:
  - Check whether any caller relies only on module presence vs actual TDI behavior.
  - Follow cross-references to see if missing exports are tolerated as stubs or cause fallback paths.

---

### FILE: `sources/gaming/wine/dlls/tdi.sys/tdi.sys.spec`

- **Purpose**: Export table definition for `tdi.sys`; all listed exports are declared as `stub`.
- **Important symbols/configuration**:
  - Stubs include:
    - `CTE*` routines (event/timer/block/string utility surface),
    - `Tdi*` APIs (address registration, notification handlers, copy helpers, provider registration, PnP/power hooks),
    - `DllInitialize`, `DllUnload`.
  - `@ stub <name>` means symbol is exported but not functionally implemented.
- **Dependencies**:
  - Wine spec-file mechanism for ABI/export mapping.
  - Consumers expecting legacy TDI/CTE symbol presence.
- **Integration role**:
  - Preserves binary compatibility surface so imports can resolve.
  - Likely intended as a compatibility scaffold for software probing `tdi.sys` exports.
- **Risks/limitations**:
  - Runtime calls into these APIs will hit stub behavior (typically unimplemented semantics).
  - Broad export surface with zero implementation can mask missing functionality until deep execution paths.
- **Study notes**:
  - Prioritize which `Tdi*` exports are actually used by target apps/drivers before implementing.
  - Map call frequency and failure impact; start with registration and data-copy paths often used in network stacks.

