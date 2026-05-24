# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_openbsd_amd64.go

Source group: `group-035863-3adb693e30d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_openbsd_386.go`

- **Purpose:** Generated OpenBSD/386 Go syscall wrapper layer for `golang.org/x/sys/unix`; exposes many libc-backed syscalls to Go code with Go-friendly signatures and error conversion.
- **Important symbols/configuration:**
  - Build tag: `//go:build openbsd && 386`.
  - Generated via `mksyscall.go -l32 -openbsd -libc -tags openbsd,386 ...` (`DO NOT EDIT`).
  - Per-syscall `libc_*_trampoline_addr` plus `//go:cgo_import_dynamic ... "libc.so"`.
  - Core call shims: `syscall_rawSyscall`, `syscall_syscall`, `syscall_syscall6`, `syscall_syscall9`.
  - Error mapping pattern: `if e1 != 0 { err = errnoErr(e1) }`.
  - String/buffer marshaling helpers: `BytePtrFromString`, `_zero` sentinel for empty slices.
- **Dependencies:** Go `syscall`, `unsafe`, OpenBSD `libc.so`, companion assembly trampoline file, and shared types/helpers in the `unix` package (`Timespec`, `Rusage`, `errnoErr`, etc.).
- **Integration role:** Low-level ABI boundary used by higher-level `unix` APIs consumed transitively by Podman’s vendored Go runtime/platform code when targeting OpenBSD 386.
- **Risks:**
  - Regeneration drift if syscall signatures or libc symbol mapping change.
  - 32-bit argument packing is sensitive (`Seek`, `pread/pwrite`, `mmap`, `truncate/ftruncate` split high/low words).
  - Any manual edits will be overwritten and can break ABI correctness.
- **Study notes:** Good file to study syscall wrapper patterns, especially 32-bit handling of `int64` offsets and architecture-specific calling conventions.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_openbsd_386.s`

- **Purpose:** Generated OpenBSD/386 assembly trampolines that bridge Go symbol references to dynamically imported libc syscall symbols.
- **Important symbols/configuration:**
  - Generated via `mkasm.go openbsd 386`.
  - Repeated pattern: `TEXT libc_*_trampoline<>(SB) ... JMP libc_*(SB)`.
  - Exposes pointer variables via `GLOBL ·libc_*_trampoline_addr ...` and `DATA ...`.
  - Uses `$4` storage for trampoline addresses (32-bit pointer width).
- **Dependencies:** Go assembler (`textflag.h`), dynamic symbols imported by matching `.go` file via `cgo_import_dynamic`.
- **Integration role:** Supplies concrete function addresses consumed by `zsyscall_openbsd_386.go` wrappers.
- **Risks:**
  - Must stay in lockstep with generated Go declarations.
  - Wrong pointer-size/layout would break runtime calls immediately.
- **Study notes:** This file is almost purely linkage metadata; behavior is in libc and wrapper call sites, not in trampoline logic.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_openbsd_amd64.go`

- **Purpose:** Generated OpenBSD/amd64 syscall wrapper layer equivalent to 386 variant, adapted to 64-bit ABI.
- **Important symbols/configuration:**
  - Build tag: `//go:build openbsd && amd64`.
  - Generated via `mksyscall.go -openbsd -libc -tags openbsd,amd64 ...`.
  - Same `libc_*_trampoline_addr` + `cgo_import_dynamic` scheme.
  - Same marshaling/error conventions (`BytePtrFromString`, `_zero`, `errnoErr`).
  - 64-bit ABI simplifications visible in several calls (e.g., `Seek` returns directly from `r0`; some 64-bit args no high-word split).
- **Dependencies:** Same as 386 variant, but paired with amd64 assembly trampoline file and amd64 syscall ABI.
- **Integration role:** Architecture-specific implementation backing `unix` package syscalls on OpenBSD amd64 for vendored Podman build targets.
- **Risks:**
  - ABI-sensitive generation; mismatch with assembly or libc symbol set causes hard failures.
  - Cross-arch assumptions can be wrong (code patterns differ vs 32-bit variants).
- **Study notes:** Compare with 386/arm files to see exactly where 64-bit ABI removes argument splitting complexity.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_openbsd_amd64.s`

- **Purpose:** Generated OpenBSD/amd64 trampoline assembly for dynamic libc syscall binding.
- **Important symbols/configuration:**
  - Generated via `mkasm.go openbsd amd64`.
  - Same `TEXT ... JMP libc_*` trampoline pattern as other arches.
  - `GLOBL`/`DATA` entries use `$8` size (64-bit pointer width).
- **Dependencies:** `textflag.h`, matching Go wrapper declarations, libc symbols resolved dynamically.
- **Integration role:** Provides trampoline address symbols consumed by `zsyscall_openbsd_amd64.go`.
- **Risks:**
  - Any desync with Go wrapper declarations or pointer-size assumptions breaks syscall dispatch.
- **Study notes:** Key difference from 32-bit `.s` files is address slot width (`$8`), not trampoline control flow.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_openbsd_arm.go`

- **Purpose:** Generated OpenBSD/arm syscall wrappers; function set mirrors other OpenBSD architectures but with ARM/32-bit ABI argument layout.
- **Important symbols/configuration:**
  - Build tag: `//go:build openbsd && arm`.
  - Generated via `mksyscall.go -l32 -openbsd -arm -libc -tags openbsd,arm ...`.
  - Same dynamic import + trampoline-address model.
  - Same wrapper idioms for strings/buffers/errors.
  - Notable 32-bit ABI packing variations in some calls (`Ftruncate`, `Truncate`, `pread/pwrite`, `Seek`, `mmap`) differ from both 386 and amd64 call layouts.
- **Dependencies:** `syscall`, `unsafe`, OpenBSD libc, shared `unix` package types/helpers, paired ARM trampoline assembly file.
- **Integration role:** OpenBSD ARM backend for vendored `x/sys/unix`; enables platform-specific system interactions in higher-level code.
- **Risks:**
  - High sensitivity to argument order/word splitting for 64-bit values on ARM.
  - Generated code can silently drift from libc ABI if not regenerated with correct tooling/version.
- **Study notes:** Best used for cross-arch ABI comparison; ARM shows explicit slot padding/order differences even among 32-bit ports.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_openbsd_arm.s`

- **Purpose:** Generated OpenBSD/arm assembly trampoline table to jump into libc syscall symbols and expose their addresses to Go.
- **Important symbols/configuration:**
  - Generated via `mkasm.go openbsd arm`.
  - Repeated trampoline/address-export pattern identical in structure to 386/amd64 versions.
  - Uses `$4` `GLOBL` size (32-bit pointers).
- **Dependencies:** Go assembler support, matching generated Go wrappers, runtime dynamic linker resolution of libc symbols.
- **Integration role:** Mechanical linkage layer required by `zsyscall_openbsd_arm.go` wrappers.
- **Risks:**
  - Incorrect regeneration or manual edits can sever Go-to-libc binding across many syscalls at once.
- **Study notes:** Treat as generated ABI glue; functional behavior and semantics are determined by libc and Go wrapper call conventions, not by custom assembly logic.

