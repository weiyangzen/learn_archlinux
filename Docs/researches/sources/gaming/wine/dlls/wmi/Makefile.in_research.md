# Research: sources/gaming/wine/dlls/wmi/Makefile.in

Source group: `group-019817-53f31d1d8e76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wmi/Makefile.in`

**Purpose**
- Defines Wine build metadata for `wmi.dll` in this directory.
- Configures the module as a thin, data-only DLL with no C source implementation in this unit.

**Important symbols/config**
- `MODULE = wmi.dll`: output DLL name.
- `SOURCES = wmi.spec`: exports are driven entirely by spec file.
- `IMPORTS = advapi32`: runtime dependency for forwarded APIs.
- `EXTRADLLFLAGS = -Wb,--data-only`: indicates a data-only-style binary (fits forwarding/stub DLL pattern).
- `EXTRADEFS = -D_WMI_SOURCE_`: compile-time define for this module context (mostly conventional here given no `.c` sources shown).

**Dependencies**
- Direct Wine internal build dependency on spec processing.
- Runtime API dependency concentrated in `advapi32` (all visible exports forward there).

**Integration role**
- Acts as a compatibility shim layer: provides `wmi.dll` export surface expected by Windows software while delegating behavior to `advapi32`.

**Risks**
- ABI/export drift risk if spec signatures stop matching expected Windows prototypes/calling conventions.
- If target apps expect non-forwarded `wmi.dll` behavior, a pure-forwarder design may be incomplete.

**Study notes**
- This file strongly suggests “no local logic, only export mapping.”
- To validate behavior, prioritize tracing loader/export resolution and forwarded call success rather than module-internal code paths.

---

### `sources/gaming/wine/dlls/wmi/wmi.spec`

**Purpose**
- Declares exported functions for `wmi.dll` and forwards nearly all of them directly to `advapi32` implementations.

**Important symbols/config**
- Export entries use `@ stdcall ... advapi32.<name>`: explicit stdcall ABI plus forward target.
- Mixed ETW + WMI API surface:
  - ETW-like: `StartTrace[A/W]`, `OpenTrace[A/W]`, `ProcessTrace`, `EnableTrace`, `TraceEvent`, etc.
  - WMI-like: `WmiOpenBlock`, `WmiQueryAllData[A/W]`, `WmiSetSingleInstance[A/W]`, etc.
- `-ret64` markers (e.g., `GetTraceLoggerHandle`, `OpenTrace[A/W]`) indicate 64-bit return handling in spec metadata.
- ANSI/Unicode pairs (`A`/`W`) are consistently exported.

**Dependencies**
- Hard dependency on matching symbols in `advapi32` for every forwarded entry.
- Implicit dependency on correct Wine spec ABI handling (`stdcall`, pointer/int64 layout).

**Integration role**
- Provides API presence/entry points under `wmi.dll` name for applications expecting that module, while centralizing functional implementation in `advapi32`.
- Reduces duplication: one implementation backend (`advapi32`) serves multiple DLL entry surfaces.

**Risks**
- Signature mismatch risk: several entries use generic/empty parameter lists (e.g., `Wmi...()`), which can hide prototype precision issues.
- Forwarding completeness risk if apps require additional exports/ordinals not listed.
- Cross-arch calling convention and return-size correctness is critical; `-ret64` mistakes can cause hard runtime faults.

**Study notes**
- Treat this as an export-contract file, not behavior code.
- Best follow-up validation:
  1. Compare export set against native Windows `wmi.dll`.
  2. Verify forwarded symbol existence in Wine `advapi32`.
  3. Run ABI-focused tests around `int64` handles and `A/W` variants.

