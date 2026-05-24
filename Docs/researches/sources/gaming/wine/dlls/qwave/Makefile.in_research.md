# Research: sources/gaming/wine/dlls/qwave/Makefile.in

Source group: `group-019365-7168964db9dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/qwave/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `qwave.dll` implementation unit.

**Important symbols/configuration**
- `MODULE = qwave.dll`: names the produced PE module.
- `IMPORTLIB = qwave`: emits import library for linker consumers.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: prefers native Windows DLL when available.
- `SOURCES = main.c`: only one C translation unit is compiled.

**Dependencies**
- Build-system level dependency on Wine’s DLL build tooling and `main.c`.

**Integration role**
- Registers `qwave` as a Wine DLL with native-preference behavior, shaping runtime override/fallback behavior.

**Risks**
- `--prefer-native` can mask Wine-side implementation gaps during mixed native/builtin runs.
- Single-source module indicates minimal/stub coverage.

**Study notes**
- Cross-check this flag with test expectations for environments that force builtin vs native DLLs.

---

## FILE: `sources/gaming/wine/dlls/qwave/main.c`

**Purpose**
- Provides initial/stub implementations of key qWAVE QoS APIs.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(qwave)`: routes logs to `+qwave`.
- Exported functions implemented:
- `QOSCreateHandle(PQOS_VERSION, PHANDLE)`
- `QOSAddSocketToFlow(HANDLE, SOCKET, PSOCKADDR, QOS_TRAFFIC_TYPE, DWORD, PQOS_FLOWID)`
- `QOSCloseHandle(HANDLE)`

**Behavior details**
- `QOSCreateHandle`:
- Validates version == `1.0` and non-null handle.
- On bad params: `SetLastError(ERROR_INVALID_PARAMETER)`.
- On seemingly valid params: sets `ERROR_SERVICE_ALREADY_RUNNING`.
- Always returns `FALSE` (stub behavior).
- `QOSAddSocketToFlow`:
- Logs FIXME, sets `ERROR_NOT_SUPPORTED`, returns `FALSE`.
- `QOSCloseHandle`:
- Logs FIXME, returns `FALSE` (does not set last error here).

**Dependencies**
- Windows/Wine headers: `windef.h`, `winbase.h`, `qos2.h`, `wine/debug.h`.
- Uses Win32 error model (`SetLastError`) and socket/QoS types from platform headers.

**Integration role**
- Satisfies link/load requirements for applications importing qWAVE APIs while signaling unimplemented functionality.

**Risks**
- API present but functionally unavailable; apps depending on real QoS flows may fail or degrade.
- `QOSCloseHandle` returning `FALSE` without explicit error code may yield ambiguous caller diagnostics.
- Error codes may not perfectly match native qWAVE semantics.

**Study notes**
- Verify callers tolerate stub semantics (`FALSE` + specific `GetLastError` values).
- Compare with native qWAVE docs/behavior for potential compatibility improvements.

---

## FILE: `sources/gaming/wine/dlls/qwave/qwave.spec`

**Purpose**
- Declares qwave DLL export table and calling conventions for Wine’s loader/PE interface.

**Important symbols/configuration**
- `@ stdcall` exports:
- `QOSAddSocketToFlow(ptr long ptr long long ptr)`
- `QOSCloseHandle(ptr)`
- `QOSCreateHandle(ptr ptr)`
- `@ stub` exports include:
- `QOSCancel`, `QOSEnumerateFlows`, `QOSNotifyFlow`, `QOSQueryFlow`, `QOSRemoveSocketFromFlow`, `QOSSetFlow`, `QOSStartTrackingClient`, `QOSStopTrackingClient`
- plus diagnostics/service entries like `QDLHPathDiagnostics`, `ServiceMain`.

**Dependencies**
- Must stay synchronized with C implementations (`main.c`) for non-stubbed entries.
- Depends on Wine spec tooling and ABI conventions (`stdcall`, parameter layout).

**Integration role**
- Defines externally visible ABI surface so Windows apps can resolve qwave symbols even when most are stubs.

**Risks**
- ABI/signature drift between `.spec` and implementation can cause runtime crashes/call corruption.
- Large stubbed surface may satisfy import resolution but not functional requirements.

**Study notes**
- Track which exports are true stubs vs implemented to prioritize compatibility work.
- Validate parameter types in `.spec` against Windows SDK declarations when expanding implementations.

