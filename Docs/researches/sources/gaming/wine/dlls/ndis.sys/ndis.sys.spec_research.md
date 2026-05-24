# Research: sources/gaming/wine/dlls/ndis.sys/ndis.sys.spec

Source group: `group-019217-0d01a25c3c36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ndis.sys/Makefile.in`

**Purpose**
Build definition for Wine’s `ndis.sys` module (a native-subsystem DLL/driver-style component) from `main.c` and export spec.

**Important symbols/configuration**
- `MODULE = ndis.sys`: names the produced module.
- `IMPORTS = advapi32 ntoskrnl iphlpapi`: pulls registry APIs, kernel/driver APIs, and network-interface table APIs.
- `EXTRADLLFLAGS = -Wl,--subsystem,native`: links as a native subsystem binary (driver-like context, not normal Win32 GUI/console).
- `SOURCES = main.c ndis.sys.spec`: implementation + export table/stub map.

**Dependencies**
- Build-time Wine module system.
- Runtime dependency surface implied by imports: registry, NT kernel I/O manager entry points, IP Helper/NetIO APIs.

**Integration role**
Connects Wine loader/build system to expose `ndis.sys` as a compatibility shim for Windows software expecting NDIS exports and IOCTL behavior.

**Risks**
- Native subsystem/link mode can impose stricter runtime assumptions.
- Limited import set suggests deliberately narrow implementation; callers expecting full NDIS behavior may fail.

**Study notes**
- Compare with other Wine `*.sys` Makefiles to confirm common patterns for pseudo-driver modules.
- Track whether additional imports get added when more NDIS APIs are implemented.

---

## `sources/gaming/wine/dlls/ndis.sys/main.c`

**Purpose**
Minimal Wine implementation of `ndis.sys`:
- Creates per-interface device objects from host network interfaces.
- Handles `IOCTL_NDIS_QUERY_GLOBAL_STATS` for a small subset of OIDs.
- Exposes a few NDIS APIs; most behavior remains stubbed/failing.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(ndis)`: logging channel.
- `DriverEntry(...)`: registers `IRP_MJ_DEVICE_CONTROL` handler and enumerates network devices.
- `ndis_ioctl(...)`: dispatches IOCTLs; only supports `IOCTL_NDIS_QUERY_GLOBAL_STATS`.
- `query_global_stats(...)`: supports:
  - `OID_GEN_MEDIA_SUPPORTED`, `OID_GEN_MEDIA_IN_USE`
  - `OID_802_3_PERMANENT_ADDRESS`
  - `OID_802_3_CURRENT_ADDRESS`
- `create_network_devices(...)` + `add_device(...)` + `add_key(...)`:
  - uses `GetIfTable2` to enumerate host adapters.
  - creates `\Device\{GUID}` and `\DosDevices\{GUID}`.
  - writes volatile registry keys under `HKLM\Software\Microsoft\Windows NT\CurrentVersion\NetworkCards\<InterfaceIndex>`.
- Exported NDIS functions implemented here:
  - `NdisAllocateMemoryWithTag` (stub, returns failure)
  - `NdisAllocateSpinLock` (stub)
  - `NdisRegisterProtocol` (stub, sets failure)
  - `NdisSystemProcessorCount` (real, via `GetSystemInfo`)

**Dependencies**
- Windows/Wine driver APIs: `IoCreateDevice`, `IoCreateSymbolicLink`, IRP stack helpers, `MmGetSystemAddressForMdlSafe`.
- Network info APIs: `GetIfTable2`, `MIB_IF_ROW2`, `FreeMibTable`.
- Registry APIs: `RegCreateKeyExW`, `RegSetValueExW`.
- NDIS/WDM headers and OID constants.

**Integration role**
Acts as a compatibility bridge so Windows components probing NDIS can discover adapters and read basic link/MAC metadata, while leaving most NDIS stack functionality unimplemented.

**Risks**
- Functionality gap: most NDIS APIs are stubs; protocol/miniport-heavy software likely fails.
- `query_global_stats` buffer handling copies fixed array sizes (`PermanentPhysicalAddress` / `PhysicalAddress`) while reporting variable `PhysicalAddressLength`; worth validating against expected semantics.
- Device/registry entries are created at load; cleanup lifecycle is not visible here.
- Returns `STATUS_INVALID_PARAMETER` for unsupported OIDs rather than richer status mapping some callers might expect.

**Study notes**
- Trace call paths from user-mode/network drivers that issue `IOCTL_NDIS_QUERY_GLOBAL_STATS` to see which additional OIDs are needed most.
- Validate IRP buffering assumptions (`SystemBuffer` input + MDL output) against actual callers.
- Check other Wine networking modules for complementary behavior and cleanup patterns.

---

## `sources/gaming/wine/dlls/ndis.sys/ndis.sys.spec`

**Purpose**
Export specification for `ndis.sys`: declares the module’s NDIS API surface and marks nearly all entries as stubs.

**Important symbols/configuration**
- Large list of `@ stub ...` exports covering classic NDIS/protocol/miniport/filter routines.
- Explicit implemented exports mapped to C functions in `main.c`:
  - `@ stdcall NdisAllocateMemoryWithTag(ptr long long)`
  - `@ stdcall NdisAllocateSpinLock(ptr)`
  - `@ stdcall NdisRegisterProtocol(ptr ptr ptr long)`
  - `@ stdcall NdisSystemProcessorCount()`
- Forwarded export:
  - `NdisInitUnicodeString` forwarded to `ntdll.RtlInitUnicodeString`.

**Dependencies**
- Depends on Wine spec loader/export machinery.
- Tied directly to `main.c` for non-stub implementations.
- Relies on `ntdll` for forwarded string-init routine.

**Integration role**
Provides ABI compatibility: binaries can resolve expected `ndis.sys` symbols even when behavior is not implemented, enabling partial startup/probing workflows.

**Risks**
- High stub density means many runtime calls will no-op/fail, causing feature breakage or subtle fallback paths.
- Signature correctness is critical; mismatched calling conventions would crash callers.
- As implementations are added, spec drift risk increases if declarations and C signatures diverge.

**Study notes**
- Prioritize converting stubs based on observed call frequency from target applications/drivers.
- Cross-check this spec against Windows version-specific NDIS export sets for missing/extra entries.
- Add tests around the currently implemented exports and key failure modes for stubs.

