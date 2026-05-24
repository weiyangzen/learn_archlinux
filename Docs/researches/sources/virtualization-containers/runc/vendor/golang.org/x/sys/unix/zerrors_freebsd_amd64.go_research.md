# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_freebsd_amd64.go

Source group: `group-037145-127aa6fab04b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_freebsd_386.go`

- **Purpose:** Auto-generated FreeBSD/i386 constant and lookup table source for `golang.org/x/sys/unix`; provides syscall-adjacent numeric definitions plus errno/signal name+description tables.
- **Important symbols/configuration:** Build tag `386 && freebsd`; very large `const` block (socket families/options, ioctl numbers, mount/mmap/ptrace/rlimit/net constants, BPF, TCP/IP tunables), `Errors` (`syscall.Errno`), `Signals` (`syscall.Signal`), and `errorList`/`signalList`.
- **Dependencies:** Only imports Go stdlib `syscall`; generated from `_const.go` via `cgo -godefs` and `mkerrors.sh -m32`, so values depend on FreeBSD headers/ABI at generation time.
- **Integration role:** Compile-time platform backend for the `unix` package; other FreeBSD-specific `x/sys/unix` wrappers rely on these symbols instead of hardcoding values.
- **Risks:** Manual edits will be overwritten; stale vendored generation can drift from newer FreeBSD ABI; 32-bit ABI-sensitive values (ioctl encodings, `BPF_ALIGNMENT=4`, `NFDBITS=32`, `CAP_IOCTLS_ALL=0x7fffffff`) can break behavior if mixed with wrong arch assumptions.
- **Study notes:** Treat as generated data, not logic. For behavior, cross-read FreeBSD syscall wrapper files and generator inputs (`mkerrors.sh`, `_const.go`).

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_freebsd_amd64.go`

- **Purpose:** Same generated role as above, but for FreeBSD/amd64 (`mkerrors.sh -m64`).
- **Important symbols/configuration:** Build tag `amd64 && freebsd`; same structure (`const`, `Errors`, `Signals`, `errorList`, `signalList`) with amd64-specific numeric encodings.
- **Dependencies:** `syscall` import only; generated with `cgo -godefs -- -m64`, binding values to 64-bit FreeBSD ABI/layout.
- **Integration role:** Supplies amd64-correct constants for all `unix` package call sites; enables portable source while selecting correct binary constants at build time.
- **Risks:** Subtle arch deltas can cause hard-to-debug issues if constants are copied across files (examples: `BPF_ALIGNMENT=8`, `NFDBITS=64`, `CAP_IOCTLS_ALL=0x7fffffffffffffff`, many ioctl size-field differences, `MAP_32BIT` present here).
- **Study notes:** When auditing FreeBSD bugs, compare this file with 32-bit variants first; ioctl and bit-width differences are the highest-value check.

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_freebsd_arm.go`

- **Purpose:** Generated FreeBSD/arm constant/error/signal table file for `x/sys/unix`.
- **Important symbols/configuration:** Build tag `arm && freebsd`; same generated layout; includes arm-specific ptrace register constants (`PT_GETVFPREGS`/`PT_SETVFPREGS`) instead of x86 register controls.
- **Dependencies:** Imports `syscall`; generated from `_const.go` via `cgo -godefs` (no explicit `-m32/-m64` flag in header, but values reflect ARM FreeBSD ABI).
- **Integration role:** ARM architecture specialization for the same `unix` API surface used by vendored `runc` dependencies.
- **Risks:** ABI-width-sensitive constants still matter (`BPF_ALIGNMENT=4`, `NFDBITS=32`, `CAP_IOCTLS_ALL=0x7fffffff`); any regeneration mismatch against target FreeBSD/arm headers can desync ioctl and socket option values.
- **Study notes:** For cross-arch analysis, compare against `386` and `amd64` files to separate true OS semantics from ABI encoding differences.

