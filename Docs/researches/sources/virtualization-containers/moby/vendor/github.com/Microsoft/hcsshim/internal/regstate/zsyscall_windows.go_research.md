# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/regstate/zsyscall_windows.go

Source group: `group-032922-e024dd78201b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/regstate/doc.go`
- **Purpose:** Package marker only (`package regstate`); no package docs are present.
- **Important symbols/configuration:** None defined here.
- **Dependencies:** None in this file.
- **Integration role:** Exists to anchor the package directory; behavior is implemented in sibling files.
- **Risks:** Lack of package-level documentation increases onboarding cost.
- **Study notes:** Treat this as a placeholder; all meaningful analysis is in `regstate.go` and generated syscall bindings.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/regstate/regstate.go`
- **Purpose:** Windows-only registry-backed ephemeral state store for `hcsshim` objects (IDs mapped to subkeys/values), including create/read/update/delete and enumeration.
- **Important symbols/configuration:**
  - Build tag: `//go:build windows`.
  - `rootPath = SOFTWARE\Microsoft\runhcs`.
  - Hive selection via `hive(perUser bool)` (`HKLM` vs `HKCU`).
  - `createVolatileKey(...)` uses `RegCreateKeyExW` with `_REG_OPTION_VOLATILE`, so keys are non-persistent across reboot.
  - ID escaping: `url.PathEscape`/`PathUnescape` for subkey-safe names.
  - Error types: `NotFoundError` (ID missing), `NoStateError` (value missing under existing ID).
  - Typed value handling in `set`/`Get`:
    - `bool` -> DWORD (0/1)
    - `int` -> QWORD
    - `string` -> REG_SZ
    - other types -> JSON bytes in binary value
- **Dependencies:**
  - Stdlib: `encoding/json`, `errors`, `fmt`, `net/url`, `os`, `path/filepath`, `reflect`, `syscall`.
  - Windows APIs via `golang.org/x/sys/windows` and `.../windows/registry`.
  - Generated syscall shim (`regCreateKeyEx`) from `zsyscall_windows.go`.
- **Integration role:** Acts as a small persistence/state abstraction for higher hcsshim layers needing per-container (or per-ID) runtime state in registry, with per-user or machine scope and explicit “container already exists” semantics in `Create`.
- **Risks:**
  - Volatile registry keys can disappear on reboot; callers must tolerate missing state.
  - `reflect.TypeOf(state)`/`.Elem()` assumptions can panic on nil or wrong pointer types.
  - `int` roundtrip uses `uint64`/cast back to `int`; potential overflow/truncation on 32-bit or large values.
  - JSON fallback is schema-unversioned; type drift across versions can break unmarshalling.
  - `Open` creates volatile keys even for access; side effects from reads/initialization may be surprising.
- **Study notes:**
  - `Create` enforces non-existence by checking disposition from `RegCreateKeyExW`.
  - `RemoveAll` enumerates child IDs then deletes each before deleting root subkey.
  - Errors are normalized to path-rich `os.PathError` where possible, improving diagnostics.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/regstate/zsyscall_windows.go`
- **Purpose:** Generated Windows syscall wrapper for `RegCreateKeyExW` used by `regstate.go`.
- **Important symbols/configuration:**
  - Build tag: `//go:build windows`.
  - Generated notice: do not edit manually.
  - Lazy DLL/proc resolution: `advapi32.dll` / `RegCreateKeyExW`.
  - `regCreateKeyEx(...)` performs `syscall.SyscallN` invocation.
  - `errnoErr` helper exists for common errno boxing optimization.
- **Dependencies:**
  - Stdlib: `syscall`, `unsafe`.
  - `golang.org/x/sys/windows` for lazy DLL loading.
- **Integration role:** Low-level bridge enabling `createVolatileKey` to request volatile key creation and capture disposition (`created` vs `opened existing`), which the higher logic depends on for `Create` semantics.
- **Risks:**
  - Generated code drift if source signature changes without re-running `go generate`.
  - Windows API call safety relies on correct pointer/value marshalling; manual edits would be high-risk.
- **Study notes:** This file is mechanical output; functional behavior should be reasoned from call sites in `regstate.go`, not from modifying generated bindings.

