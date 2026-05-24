# Research: sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/sdjournal/functions.go

Source group: `group-035191-5faf2458fdc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/sdjournal/functions.go`
- **Purpose**: Centralized dynamic symbol loader for `libsystemd`/`libsystemd-journal`, so the package can bind sd-journal C symbols at runtime instead of static linking to a single SONAME.
- **Important symbols/config**:
  - `libsystemdNames`: fallback SONAME list across systemd eras (`libsystemd-journal*` pre-209, `libsystemd*` post-merge).
  - `libsystemdHandle`: lazily initialized shared handle.
  - `libsystemdFunctions`: per-symbol cache (`name -> unsafe.Pointer`).
  - `getFunction(name)`: mutex-protected lazy handle init + lazy symbol lookup.
- **Dependencies**: `github.com/coreos/go-systemd/v22/internal/dlopen`, `sync`, `unsafe`.
- **Integration role**: Used by `journal.go` methods before each C trampoline call; this is the package’s ABI-compatibility gate.
- **Risks**:
  - Global process-wide cache/handle; no unload path.
  - Runtime symbol resolution failures surface only when specific methods are first called.
- **Study notes**: This file is the key to portability across distro/systemd versions; understand it first before tracing any journal operation.

---

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/sdjournal/journal.go`
- **Purpose**: Core Go wrapper around `sd_journal` API, exposing open/read/filter/seek/wait/catalog/boot-id operations.
- **Important symbols/config**:
  - Large cgo block defines `my_sd_*` trampolines that accept `void*` function pointers from `getFunction`.
  - Field constants (`SD_JOURNAL_FIELD_*`) mirror systemd journal keys.
  - Event constants: `SD_JOURNAL_NOP`, `SD_JOURNAL_APPEND`, `SD_JOURNAL_INVALIDATE`.
  - `IndefiniteWait` sentinel maps to all-ones `uint64` timeout.
  - `Journal{cjournal, mu}`: wrapper with per-instance mutex around C calls.
  - `JournalEntry` and `Match` types structure entry and filter handling.
- **Dependencies**: cgo headers (`systemd/sd-journal.h`, `sd-id128.h`), `getFunction` from `functions.go`, stdlib (`syscall`, `time`, `unsafe`, `strings`, etc.).
- **Integration role**: Primary low-level API consumed directly or via higher-level reader (`read.go`) for journald access in vendored Podman stack.
- **Risks**:
  - Several helpers assume `key=value` shape and index `[1]` after `SplitN` (`GetDataValue`, `GetDataValueBytes`), which can panic on malformed payloads.
  - `Wait` returns `-1` if symbol resolution fails, losing detailed error cause.
  - Heavy cgo boundary usage; correctness depends on lifetime/memory discipline (`C.CString`/`C.free`) and strict call ordering (`Next/Previous` before `Get*`).
- **Study notes**: Focus on call contracts: seek methods require subsequent cursor movement; many read methods depend on current cursor state; errors from systemd are translated from negative return values to `syscall.Errno`.

---

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/sdjournal/read.go`
- **Purpose**: Higher-level `io.ReadCloser` abstraction (`JournalReader`) that turns journald entries into stream bytes with optional filtering/start-position controls.
- **Important symbols/config**:
  - `JournalReaderConfig` precedence is explicit: `Since` > `NumFromTail` > `Cursor`.
  - `Matches []Match`, optional `Path`, pluggable `Formatter`.
  - `Read`: buffers per-entry formatted strings via internal `strings.Reader`.
  - `Follow`: tail-follow loop with periodic `Wait(100ms)` and timeout channel; returns `ErrExpired` on `until`.
  - `simpleMessageFormatter`: default output `${timestamp} ${MESSAGE}\n`.
- **Dependencies**: `Journal` API from `journal.go`, `io`, `time`, `sync`, `log`, `strings`.
- **Integration role**: Convenience layer similar to `journalctl` semantics; likely used where sequential streaming/follow behavior is needed instead of low-level cursor operations.
- **Risks**:
  - `JournalReader` is explicitly not goroutine-safe.
  - `Follow` continuously spawns short-lived goroutines for wait polling; functional but adds scheduling overhead.
  - Formatter failures are terminal for reading/following.
- **Study notes**: For behavior debugging, trace state transitions in `Read` (`msgReader nil/non-nil`) and `Follow`’s two-phase loop (drain existing entries, then wait for append/invalidate events).

