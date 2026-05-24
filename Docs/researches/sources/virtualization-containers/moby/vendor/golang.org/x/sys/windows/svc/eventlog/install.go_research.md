# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/eventlog/install.go

Source group: `group-034331-8e7ba462d2c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/eventlog/install.go`

### Purpose
Windows-only helper for **registering/unregistering an event source** in the Windows Registry so services/apps can write to the Application Event Log.

### Important Symbols / Configuration
- `Info`, `Warning`, `Error`: exported constants mapping to Windows event type bit flags.
- `addKeyName`: `SYSTEM\CurrentControlSet\Services\EventLog\Application` (base registry path for Application log sources).
- `Install(src, msgFile, useExpandKey, eventsSupported)`:
  - Creates `HKLM\...\Application\<src>`.
  - Writes:
    - `CustomSource` = `1` (DWORD)
    - `EventMessageFile` = `msgFile` (`REG_EXPAND_SZ` if `useExpandKey`, else `REG_SZ`)
    - `TypesSupported` = bitmask from `Info|Warning|Error`.
  - Fails if source key already exists.
- `InstallAsEventCreate`: convenience wrapper using `%SystemRoot%\System32\EventCreate.exe`.
- `Remove(src)`: deletes the source subkey under Application log.

### Dependencies
- `golang.org/x/sys/windows` for event type constants.
- `golang.org/x/sys/windows/registry` for registry open/create/delete/value writes.
- `errors` for explicit “already exists” error.

### Integration Role
Provides provisioning lifecycle for event-log source metadata used by runtime logging (`log.go`), typically during service install/setup and uninstall/cleanup flows.

### Risks
- Requires elevated permissions (HKLM writes); likely fails without admin rights.
- `Install` is non-idempotent by design (errors if key exists).
- `Remove` deletes only the source key; behavior depends on key state/permissions.
- `EventMessageFile` choice matters: incorrect path/type can break event message rendering.

### Study Notes
- `eventsSupported` should be constructed as a bitwise OR of the exported constants.
- `useExpandKey=true` is useful for `%SystemRoot%`-style environment expansion.
- Registry operations are carefully closed via `defer` to avoid handle leaks.

---

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/eventlog/log.go`

### Purpose
Windows-only runtime API for **opening an event source handle and reporting events** to the Windows Event Log (local or remote host).

### Important Symbols / Configuration
- `type Log struct { Handle windows.Handle }`: wrapper around event source handle.
- `Open(source)` → local shorthand for `OpenRemote("", source)`.
- `OpenRemote(host, source)`:
  - Validates non-empty `source`.
  - Converts host/source to UTF-16 pointers.
  - Calls `windows.RegisterEventSource`.
- `Close()`:
  - Calls `windows.DeregisterEventSource`.
- `report(etype, eid, msg)`:
  - UTF-16 conversion for message string.
  - Calls `windows.ReportEvent` with one insertion string.
- `Info/Warning/Error`:
  - Convenience wrappers binding event type constants.
  - Comment notes `EventCreate.exe` path implies `eid` range `1..1000`.

### Dependencies
- `golang.org/x/sys/windows` for Event Log syscalls/wrappers and constants.
- `syscall` for UTF-16 pointer conversion.
- `errors` for input validation errors.

### Integration Role
Consumes event source registration (from `install.go`) to emit structured Windows events from Go services, with support for remote host targeting via `OpenRemote`.

### Risks
- Empty `source` is rejected.
- UTF-16 conversion fails on embedded NUL chars in inputs.
- Handle lifecycle is manual; missing `Close()` can leak resources.
- Event IDs/messages must align with configured message file semantics (especially when using `EventCreate.exe` constraints).

### Study Notes
- API surface is intentionally small: open, report by severity, close.
- All reporting routes through one internal `report` path, so behavior is uniform across severities.
- Remote logging path exists but depends on host accessibility/permissions outside this file.

