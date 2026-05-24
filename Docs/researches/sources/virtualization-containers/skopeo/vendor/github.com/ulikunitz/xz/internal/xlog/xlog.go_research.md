# Research: sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/internal/xlog/xlog.go

Source group: `group-037425-79cb2aa1c2af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/ulikunitz/xz/internal/xlog/xlog.go`

### Purpose
Implements a lightweight, category-filterable logger used by vendored `xz` code. It supports severity-like channels (`Warn`, `Print`, `Debug`, `Panic`, `Fatal`) and optional header metadata (date/time/file), with both instance methods (`*Logger`) and package-level helpers bound to a standard logger (`std`).

### Important Symbols / Configuration
- `type Logger`: stateful logger with mutex-protected fields:
  - `prefix string`, `flag int`, `out io.Writer`, reusable `buf []byte`.
- Flag constants:
  - Header flags: `Ldate`, `Ltime`, `Lmicroseconds`, `Llongfile`, `Lshortfile`.
  - Suppression flags: `Lnopanic`, `Lnofatal`, `Lnowarn`, `Lnoprint`, `Lnodebug`.
  - Default: `Lstdflags = Ldate | Ltime | Lnodebug`.
- Core formatting path:
  - `Output`, `Outputf`, `Outputln` -> `output` -> `formatHeader`.
- Global logger and wrappers:
  - `var std = New(os.Stderr, "", Lstdflags)`.
  - Package functions mirror methods for convenience.
- Runtime behavior controls:
  - `SetFlags`, `SetPrefix`, `SetOutput` (+ getters) for both instance and global logger.
- Terminating methods:
  - `Fatal*` always call `os.Exit(1)` after attempted log.
  - `Panic*` always `panic(...)` after attempted log.

### Dependencies
- Standard library only: `fmt`, `io`, `os`, `runtime`, `sync`, `time`.
- `runtime.Caller` used when file/line flags are enabled.
- No external package coupling inside this file.

### Integration Role
- Serves as an internal logging primitive for vendored compression-related code (`xz` subtree).
- Suppression-bit design allows callers to compile one logger path and selectively mute categories instead of wiring multiple logger instances.
- Standard logger (`std`) makes drop-in package-level logging easy for internal call sites.

### Risks / Edge Cases
- `output` temporarily unlocks mutex to call `runtime.Caller`, then relocks; this avoids lock-held caller lookup overhead but means logger state can change between initial check and final format/write.
- Suppression flags mute output only; they do **not** prevent side effects (`panic`, `os.Exit`).
- `Lshortfile` path splitting assumes `/` separators; non-Unix paths may not shorten as expected.
- `Fatalln` method signature includes an unused `format string` parameter (`func (l *Logger) Fatalln(format string, v ...interface{})`), likely API inconsistency/bug.
- Write errors from logging are returned by `Output*` but ignored by convenience methods (`Warn`, `Print`, etc.).

### Study Notes
- Call depth handling: public wrappers pass `2`, then `Output*` adds `+1`, ensuring correct caller attribution for wrapper layers.
- Allocation-conscious design: shared `buf` + custom `itoa` reduce formatting overhead versus heavier fmt-only header construction.
- Concurrency model: one mutex serializes writes and protects mutable logger config, providing atomic line output per call.

