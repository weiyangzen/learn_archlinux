# Research: sources/gaming/wine/dlls/setupx.dll16/setupx.dll16.spec

Source group: `group-019428-90bf29b4d92a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/setupx.dll16/Makefile.in`
- **Purpose:** Build definition for 16-bit `setupx.dll16`, Wine’s legacy SetupX compatibility layer.
- **Important symbols/configuration:** `MODULE=setupx.dll16`; `IMPORTS=setupapi user32 advapi32`; `EXTRADLLFLAGS=-m16 -Wb,--main-module,setupapi.dll`; sources are `devinst16.c`, `infparse.c`, `setupx_main.c`, `virtcopy.c`.
- **Dependencies:** Hard-linked to 32-bit `setupapi.dll` as main module bridge; uses user and registry APIs indirectly through imports.
- **Integration role:** Aggregates multiple partial subsystems (INF parsing, device installer, virtual copy, LDD/LDID) into one 16-bit DLL surface.
- **Risks:** 16/32 bridge complexity; behavior tightly coupled to `setupapi.dll` internals and Wine thunking.
- **Study notes:** `--main-module,setupapi.dll` is key to understanding why many functions forward/emulate SetupAPI behavior instead of full native SetupX reimplementation.

### `sources/gaming/wine/dlls/setupx.dll16/devinst16.c`
- **Purpose:** 16-bit device installer (`Di*`) entrypoints for SetupX ordinals 300+.
- **Important symbols/configuration:** `DiGetClassDevs16`, `DiCreateDeviceInfo16` allocate and map `DEVICE_INFO16` via `MapLS`; most others are `FIXME` stubs returning `FALSE` or `ERR_DI_REG_API`.
- **Dependencies:** `setupx16.h` `DEVICE_INFO16`; Win32 heap (`HeapAlloc`), WOW memory mapping (`MapLS`), Wine debug channel `setupapi`.
- **Integration role:** Provides ABI presence for installers expecting SetupX device APIs; minimal state object creation supports partial call flows.
- **Risks:** Leaks/lifetime issues (`DiDestroyDeviceInfoList16` stubbed); many success/error semantics likely incompatible with real callers; no real registry/device class operations.
- **Study notes:** Current implementation is mostly “API shape compatibility,” not functional device installation.

### `sources/gaming/wine/dlls/setupx.dll16/infparse.c`
- **Purpose:** 16-bit INF parsing/install helpers (`Ip*`, `Gen*`) built on SetupAPI.
- **Important symbols/configuration:** Handle table `handles[MAX_HANDLES]` with 16-bit virtual handles (`FIRST_HANDLE=32`); `get_last_error()` maps Win32 errors to `RETERR16`; `%...%` substitution via `string_subst` + `CtlGetLddPath16`; `GenInstall16` maps `GENINSTALL_DO_*` to `SPINST_*`.
- **Dependencies:** `setupapi` (`SetupOpenInfFileA`, `SetupGetLineTextA`, `SetupInstallFromInfSectionA`, queue callbacks), LDID resolver `CtlGetLddPath16`.
- **Integration role:** Core usable part of this DLL: opens/closes INFs, reads entries, performs section installs, and expands SetupX placeholders.
- **Risks:** Global non-thread-safe handle table; fixed-size limits; partial error mapping (`default -> IP_ERROR`); unsupported `GENINSTALL` flags logged but ignored.
- **Study notes:** This is the most operational subsystem; many higher-level SetupX calls can work if they funnel through these wrappers.

### `sources/gaming/wine/dlls/setupx.dll16/setupx.dll16.spec`
- **Purpose:** Ordinal export map defining SetupX 16-bit ABI surface.
- **Important symbols/configuration:** Large ordinal list (1–838 range shown) with many `stub` exports; active passthrough/implemented exports include `IpOpen16`, `IpClose16`, `GenInstall16`, `Ctl*Ldd*`, `Vcp*`, select `Di*`, `InstallHinfSection16`.
- **Dependencies:** Ties ordinal contracts to C implementations; missing implementations still exported as stubs for loader compatibility.
- **Integration role:** Primary compatibility contract for legacy installers that import by ordinal instead of name.
- **Risks:** High stub density means runtime feature gaps despite successful loading; ordinal conflicts/comments indicate historical compatibility constraints.
- **Study notes:** Use this file first to determine whether a failing installer call is implemented vs stubbed.

### `sources/gaming/wine/dlls/setupx.dll16/setupx16.h`
- **Purpose:** Shared 16-bit SetupX type system, constants, flags, structs, and prototypes.
- **Important symbols/configuration:** `RETERR16` error families (`IP_ERROR`, `VCP_ERROR`, `DI_ERROR`); virtual copy structures (`VIRTNODE`, `VCPSTATUS`, flags/messages); LDID/LDD model (`LOGDISKDESC_S`, predefined LDIDs); `DEVICE_INFO16`; `GENINSTALL_DO_*` and reboot flags.
- **Dependencies:** 16-bit Wine types (`windef16.h`), Win32 interoperable fields (`DWORD`, `HKEY`, `LPARAM`).
- **Integration role:** Semantic backbone used across all module C files and the spec-linked exports.
- **Risks:** Mixed 16/32 handle/type assumptions; caller-visible ABI sensitivity (struct sizes/field layout must remain exact); typo legacy (`GEINISTALL_DO_INIREG`) reflects historical API quirks.
- **Study notes:** Treat as authoritative reference for expected return codes and callback message contracts.

### `sources/gaming/wine/dlls/setupx.dll16/setupx_main.c`
- **Purpose:** Misc SetupX core: registry wrappers, `InstallHinfSection16`, LDID/LDD management, plus a few device/class stubs.
- **Important symbols/configuration:** `SURegOpenKey`/`SURegQueryValueEx` forward to Win32 registry; `InstallHinfSection16` forwards to `InstallHinfSectionA`; LDID defaults table `LDID_Data`; linked-list store `LDD_LIST` with lazy init `SETUPX_CreateStandardLDDs`; APIs `CtlSet/Get/Find/Add/DelLdd16`, `CtlGet/SetLddPath16`.
- **Dependencies:** Registry (`HKLM\...\Setup`), Windows/System directory APIs, SetupAPI directory IDs (`SetupSetDirectoryIdA`), heap allocations.
- **Integration role:** Supplies logical directory resolution used by INF substitution and VCP path expansion; bridges old SetupX registry behavior.
- **Risks:** Global mutable state, non-thread-safe; linked-list edge bug potential (`CtlDelLdd16` sets `pFirstLDD=NULL` when deleting head, potentially dropping remainder); many FIXME/unknown return semantics.
- **Study notes:** LDID infrastructure is central glue; correctness here affects `%<dirid>%` expansion and virtual file operation paths.

### `sources/gaming/wine/dlls/setupx.dll16/virtcopy.c`
- **Purpose:** Virtual copy queue subsystem (`Vcp*`, `vsm*`) for staged copy/delete/rename with callbacks and optional UI handling.
- **Important symbols/configuration:** Global session state (`VCP_opened`, callback proc/ref); VHSTR refcount string table (`vsmStringAdd/Delete/Get*`); queued `VIRTNODE` list (`VcpQueueCopy/Delete/Rename`); execution path `VcpClose16 -> VCP_CheckPaths -> VCP_CopyFiles`; message-based callback protocol (`VCPM_*`).
- **Dependencies:** File/registry/UI APIs (`CopyFileA`, `Reg*`, dialogs/classes), LDID path resolver `CtlGetLddPath16`, WOW callback thunk `WOWCallback16Ex`.
- **Integration role:** Emulates SetupX deferred file operations used by installers before commit/close.
- **Risks:** Multiple semantic mismatches/bugs: `CopyFileA` overwrite flag uses `VNLP_COPYIFEXISTS` from `lParam` but checked against `fl`; many notifications are placeholders; no robust cleanup for all allocations; uses setupapi.dll resources for UI (explicit FIXME dependency).
- **Study notes:** Functionally partial but materially used path; callback contract fidelity and flag handling are the highest-value audit targets.

