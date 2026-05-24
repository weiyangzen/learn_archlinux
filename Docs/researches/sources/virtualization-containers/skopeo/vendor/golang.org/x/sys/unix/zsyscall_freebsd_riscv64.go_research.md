# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_freebsd_riscv64.go

Source group: `group-037643-5880a2cce51b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_freebsd_386.go`

- **Purpose:** Generated FreeBSD `386` syscall shim layer for `golang.org/x/sys/unix`; maps Go calls to kernel `SYS_*` entry points.
- **Important symbols/config:** `//go:build freebsd && 386`; generated via `mksyscall.go -l32`; heavy use of `RawSyscall`, `Syscall`, `Syscall6`, `Syscall9`; helpers `errnoErr`, `BytePtrFromString`, `_zero`.
- **Dependencies:** `syscall`, `unsafe`, and package-local ABI types (`_Socklen`, `Stat_t`, `Rusage`, `Timespec`, `Iovec`-like structs, etc.).
- **Integration role:** Architecture-specific backend for higher-level unix APIs (file, process, socket, mmap, time, capsicum, extattr), vendored into Skopeo so FreeBSD/386 builds do not depend on host `x/sys`.
- **Risks:** 32-bit argument packing is fragile (`int64` split across words in calls like `Seek`, `mmap`, `Ftruncate`, `Truncate`, `Fadvise`); pointer misuse can panic/corrupt if upstream wrappers pass invalid buffers; editing by hand will be overwritten.
- **Study notes:** Compare this file with amd64/arm variants when debugging offset/length bugs; 386 uses explicit high/low word handling much more often.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_freebsd_amd64.go`

- **Purpose:** Generated syscall bridge for FreeBSD `amd64`.
- **Important symbols/config:** `//go:build freebsd && amd64`; generated without `-l32`; same syscall surface as 386 file.
- **Dependencies:** same core deps (`syscall`, `unsafe`, package-local syscall constants/types).
- **Integration role:** Primary 64-bit FreeBSD path for unix package operations used transitively by container tooling.
- **Risks:** ABI drift if FreeBSD syscall signatures/numbers change upstream; unsafe pointer conversions still require correct caller-side lifetimes; generated code must stay in sync with type definitions.
- **Study notes:** Simpler 64-bit argument passing than 386/arm (e.g., `Seek` is direct `Syscall` return cast, fewer split-word calls).

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_freebsd_arm.go`

- **Purpose:** Generated FreeBSD `arm` syscall wrappers.
- **Important symbols/config:** `//go:build freebsd && arm`; generator flags include `-l32 -arm`; same API coverage as other FreeBSD files.
- **Dependencies:** same as other FreeBSD syscall files.
- **Integration role:** Enables unix package portability to 32-bit FreeBSD ARM targets.
- **Risks:** ARM EABI calling/argument slot quirks are handled by special packing patterns (`Syscall9` in `Fadvise`, shifted placement in `Mknodat`, `Seek`, `mmap`); these are easy to regress if regeneration inputs are wrong.
- **Study notes:** This is the most layout-sensitive FreeBSD variant here; inspect it first for cross-arch behavior mismatches on offsets/dev numbers.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_freebsd_arm64.go`

- **Purpose:** Generated syscall bindings for FreeBSD `arm64`.
- **Important symbols/config:** `//go:build freebsd && arm64`; standard 64-bit generation path; includes broad syscall surface (networking, fs, process, memory, capsicum/extattr).
- **Dependencies:** `syscall`, `unsafe`, and shared unix type/constant tables.
- **Integration role:** 64-bit ARM FreeBSD backend for vendored unix abstractions.
- **Risks:** Unsafe pointer conversions and buffer-to-pointer coercion remain key footguns; any divergence from kernel ABI would break silently at runtime.
- **Study notes:** Close to amd64 in structure; useful baseline when validating whether an issue is 32-bit-specific or generic FreeBSD.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_freebsd_riscv64.go`

- **Purpose:** Generated syscall layer for FreeBSD `riscv64`.
- **Important symbols/config:** `//go:build freebsd && riscv64`; generated via `mksyscall.go` for that tag; same function families as other FreeBSD targets.
- **Dependencies:** same core syscall machinery and unix package types.
- **Integration role:** Extends vendored unix compatibility to FreeBSD RISC-V 64 builds.
- **Risks:** Less commonly exercised architecture can hide regressions; runtime-only failures likely if syscall numbering/ABI changed and vendored code lags.
- **Study notes:** Structurally mirrors amd64/arm64 more than 32-bit variants; good candidate for diff-based audits against amd64 output.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_illumos_amd64.go`

- **Purpose:** Generated illumos `amd64` syscall stubs using dynamic libc/libsocket symbol binding, not direct `SYS_*` calls.
- **Important symbols/config:** `//go:build illumos && amd64`; generator `mksyscall_solaris.go -illumos`; `//go:cgo_import_dynamic` and `//go:linkname` for `readv`, `preadv`, `writev`, `pwritev`, `accept4`; dispatch via `sysvicall6`.
- **Dependencies:** `unsafe`, runtime syscall trampoline type `syscallFunc`, dynamic symbols from `libc.so` and `libsocket.so`.
- **Integration role:** illumos-specific vector I/O and `accept4` plumbing for unix package APIs where direct syscall wrappers differ from FreeBSD/Linux style.
- **Risks:** Dynamic symbol resolution/library availability issues; linkname/import_dynamic are low-level and toolchain-sensitive; only a narrow syscall subset is present here, so other illumos functionality lives in other files.
- **Study notes:** Distinct mechanism from FreeBSD files; debugging should include loader/symbol-level checks, not just syscall argument checks.

