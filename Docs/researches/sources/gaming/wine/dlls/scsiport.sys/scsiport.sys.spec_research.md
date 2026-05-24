# Research: sources/gaming/wine/dlls/scsiport.sys/scsiport.sys.spec

Source group: `group-019413-77d44c74b69d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/scsiport.sys/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `scsiport.sys` module (Windows SCSI port driver compatibility layer).

**Important symbols/configuration**
- `MODULE = scsiport.sys`: builds a native-style driver binary name.
- `IMPORTS = ntoskrnl`: links against Wine’s kernel-facing NTOSKRNL implementation.
- `EXTRADLLFLAGS = -Wl,--subsystem,native`: marks binary as native subsystem (driver-style, not user GUI/console).
- `SOURCES`: only `scsiport.c` and `scsiport.sys.spec`.

**Dependencies**
- Build-time dependency on Wine’s driver toolchain and `ntoskrnl` import library.
- Runtime behavior depends on exports declared in `.spec`.

**Integration role**
- Minimal scaffolding module in Wine’s `dlls` tree to satisfy software expecting `scsiport.sys` presence/APIs.

**Risks**
- Very thin source set suggests mostly unimplemented behavior; consumers may load but fail on functional calls.

**Study notes**
- Pair this with nearby Wine storage stack modules (`storport`, `classpnp`-adjacent components) to understand intended delegation or replacement strategy.

---

## FILE: `sources/gaming/wine/dlls/scsiport.sys/scsiport.c`

**Purpose**
- Provides the module entry point (`DriverEntry`) for Wine’s `scsiport.sys`.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(scsiport)`: enables categorized debug logging.
- `NTSTATUS WINAPI DriverEntry(DRIVER_OBJECT *driver, UNICODE_STRING *path)`: canonical NT driver init signature.
- Logs arguments via `TRACE("(%p, %s)\n", ...)`.
- Returns `STATUS_SUCCESS` unconditionally.

**Dependencies**
- NT/WDM headers: `ntstatus.h`, `ddk/wdm.h`, `winternl.h`.
- Wine debug infrastructure: `wine/debug.h`, `debugstr_w`.

**Integration role**
- Lets loader initialize module successfully even though actual SCSI port APIs are not implemented here.
- Acts as compatibility placeholder to avoid hard load failures in some software paths.

**Risks**
- No driver-object dispatch setup, no device creation, no init validation.
- Unconditional success can mask missing functionality until later API invocation crashes/fails.
- `path->Buffer` is assumed valid for logging; likely safe in expected loader path, but no defensive checks.

**Study notes**
- Key question: who calls the exported `ScsiPort*` entry points and how stub returns are handled by callers.

---

## FILE: `sources/gaming/wine/dlls/scsiport.sys/scsiport.sys.spec`

**Purpose**
- Declares exported entry points for `scsiport.sys` ABI compatibility.

**Important symbols/configuration**
- All listed exports are `@ stub ...`, including:
- Initialization/notification: `DllInitialize`, `PortNotification`, `ScsiPortInitialize`, `ScsiPortNotification`.
- Memory/address translation: `ScsiPortGetPhysicalAddress`, `ScsiPortGetVirtualAddress`, conversion helpers.
- Port/register I/O families: `ScsiPortRead*`, `ScsiPortWrite*` variants for `Uchar/Ushort/Ulong`, buffer/register/port forms.
- DMA and bus helpers: `ScsiPortFlushDma`, `ScsiPortGetBusData`, `ScsiPortSetBusDataByOffset`.
- Error/time/utilities: `ScsiPortLogError`, `ScsiPortQuerySystemTime`, `ScsiPortMoveMemory`, etc.

**Dependencies**
- Export table consumed by Wine loader/linker to expose expected symbols to binaries.
- Actual implementations are absent in this file and (from provided sources) absent in C as well.

**Integration role**
- Primary compatibility surface: satisfies symbol resolution for binaries importing legacy SCSI port APIs.

**Risks**
- Stubbed low-level I/O/DMA functions imply major functional gaps for real storage miniport behavior.
- Potential for runtime `FIXME`/stub failures in apps/drivers expecting hardware interaction semantics.
- Duplicate-looking names (`PortNotification` and `ScsiPortNotification`) may reflect real Windows ABI but require careful call-path tracing.

**Study notes**
- Prioritize identifying stub return behavior in Wine’s spec-generated stubs to assess failure mode (e.g., status code vs no-op).
- Compare export set against Windows `scsiport.sys` versions to gauge coverage and missing APIs.

