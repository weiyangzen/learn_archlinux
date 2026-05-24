# Research: sources/gaming/wine/dlls/wnaspi32/wnaspi32.spec

Source group: `group-019830-a8e625fb46be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/wnaspi32/Makefile.in`
- **Purpose**: Build definition for Wine’s `wnaspi32.dll` compatibility module.
- **Important configuration**:
  - `MODULE = wnaspi32.dll`
  - `IMPORTLIB = wnaspi32`
  - `IMPORTS = advapi32` (registry/API dependency)
  - Sources: `aspi.c`, `winaspi32.c`
- **Dependencies**: Links against `advapi32`; runtime behavior in code also depends on Wine registry and heap APIs.
- **Integration role**: Declares this DLL as a small two-source shim in Wine’s gaming/storage compatibility layer.
- **Risks**: Minimal build complexity, but fixed `IMPORTS` implies runtime coupling to registry APIs even when many functions are stubbed.
- **Study notes**: Good entry point for scope: only two C files implement exported behavior.

---

### FILE: `sources/gaming/wine/dlls/wnaspi32/aspi.c`
- **Purpose**: Internal helper layer for ASPI controller/adapter discovery used by both WNASPI32 and WINASPI-facing logic.
- **Important symbols/configuration**:
  - `wDevicemapScsi = "HARDWARE\\DEVICEMAP\\Scsi"`
  - `ASPI_GetNumControllers()`: enumerates registry SCSI port keys and sums child counts as host adapters.
  - `ASPI_GetHCforController(int controller)`: maps logical controller index to packed `(host_adapter << 16) | channel`.
- **Dependencies**:
  - Win32 registry APIs: `RegOpenKeyExW`, `RegEnumKeyW`, `RegQueryInfoKeyW`, `RegCloseKey`
  - CRT: `wcstol`
  - Wine debug channel `aspi`
- **Integration role**: Supplies low-level topology mapping consumed by exported WNASPI entry points (notably support-info reporting).
- **Risks**:
  - Heuristic parsing of key names via fixed offsets (`&wPortName[9]`, `&wBusName[9]`) is format-sensitive.
  - Assumes registry layout mirrors expected `Scsi Port X` / `Scsi Bus X` naming.
  - Uses `int`/`DWORD` mix; invalid controller path returns `0xFFFFFFFF` sentinel.
  - FIXME notes indicate missing override/config path and multi-channel mapping limitations.
- **Study notes**: Behavior is registry-emulation-dependent; correctness hinges on Wine’s synthetic hardware tree quality, not actual kernel SCSI probing in this file.

---

### FILE: `sources/gaming/wine/dlls/wnaspi32/aspi.h`
- **Purpose**: Shared ASPI constants/macros for both WINASPI and WNASPI32 code paths.
- **Important symbols/configuration**:
  - Status codes: `STATUS_GOOD`, `STATUS_CHKCOND`, `STATUS_BUSY`, `STATUS_RESCONF`
  - Transfer direction macros on `SRB_Flags`: `HOST_TO_TARGET`, `TARGET_TO_HOST`, `NO_DATA_TRANSFERRED`
  - Posting macro: `ASPI_POSTING(prb)`
  - Command constants (`CMD_TEST_UNIT_READY`, `CMD_REQUEST_SENSE`, `CMD_INQUIRY`, scanner-specific opcodes)
  - `SENSE_BUFFER(prb)` macro derives sense area from CDB tail
  - `#pragma pack(push,1)` for byte-exact layout compatibility
- **Dependencies**: Requires SRB structure definitions from included ASPI headers (`wnaspi32.h` side), plus `windef.h`/`winbase.h`.
- **Integration role**: Protocol contract and bit-level helpers used by command submission/interpretation layers.
- **Risks**:
  - Typo/duplication: `INQURIY_*` misspelling and `INQUIRY_VENDOR` duplicate define; can confuse maintainers.
  - Packed-structure assumptions can be ABI-sensitive across compilers/platforms.
- **Study notes**: Mostly legacy compatibility constants; scanner opcodes suggest historical app-specific interoperability concerns.

---

### FILE: `sources/gaming/wine/dlls/wnaspi32/winaspi32.c`
- **Purpose**: Implements exported `WNASPI32` API surface, mostly as minimal/stub compatibility behavior.
- **Important symbols/functions**:
  - `GetASPI32SupportInfo()`: returns status + adapter count via `ASPI_GetNumControllers()`.
  - `SendASPI32Command()`: currently unsupported, returns `SS_INVALID_SRB` with FIXME.
  - `GetASPI32DLLVersion()`: stub, returns `0`.
  - `GetASPI32Buffer()/FreeASPI32Buffer()`: heap-backed allocation/free for ASPI buffer struct.
  - `TranslateASPI32Address()`: stub returning `TRUE`.
- **Dependencies**:
  - Internal: `aspi.h`, `winescsi.h`
  - External APIs: process heap (`HeapAlloc`, `HeapFree`)
  - Wine debug logging (`FIXME`, `WINE_DEFAULT_DEBUG_CHANNEL`)
- **Integration role**: User-visible DLL entry points for legacy Windows apps expecting ASPI; currently offers limited discovery and buffer helpers, not command execution.
- **Risks**:
  - Core command path is nonfunctional (`SendASPI32Command` stub), likely breaking real ASPI workloads.
  - `TranslateASPI32Address` success-stub may mask unsupported behavior.
  - `GetASPI32Buffer` lacks input validation in this file (assumes valid `PASPI32BUFF` fields).
- **Study notes**: Module appears intentionally compatibility-minimal; comments direct future work toward `DeviceIoControl`-based implementation.

---

### FILE: `sources/gaming/wine/dlls/wnaspi32/winescsi.h`
- **Purpose**: Tiny internal interface exposing ASPI helper functions.
- **Important symbols**:
  - `int ASPI_GetNumControllers(void);`
  - `DWORD ASPI_GetHCforController(int controller);`
- **Dependencies**: Requires `DWORD` type from Windows headers in includers.
- **Integration role**: Decouples helper implementation (`aspi.c`) from consumer (`winaspi32.c`) via simple prototypes.
- **Risks**: Very thin abstraction; no documented error contract beyond return values in implementation.
- **Study notes**: Good file for quickly identifying the module’s only internal cross-file API.

---

### FILE: `sources/gaming/wine/dlls/wnaspi32/wnaspi32.spec`
- **Purpose**: Wine spec file mapping exported ordinals/names/calling conventions for `wnaspi32.dll`.
- **Important configuration**:
  - Active exports: ordinals `1`, `2`, `4`, `7`, `8`, `14`
  - `6` (`RegisterWOWPost`) marked `stub`
  - Commented note about ordinal clashes, including Adaptec compatibility note for ordinal `5`
  - Explicit workaround: `FreeASPI32Buffer` placed at ordinal `14` due to clash
- **Dependencies**: Must align with function implementations/signatures in `winaspi32.c`.
- **Integration role**: ABI compatibility contract for applications importing by ordinal or name.
- **Risks**:
  - Ordinal clash history indicates fragile compatibility expectations with third-party ASPI DLL behavior.
  - Stubbed exports may satisfy loader but fail functional expectations at runtime.
- **Study notes**: This file is critical for binary compatibility auditing; check ordinals first when debugging app-specific load/resolve issues.

