# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go

Source group: `group-029141-4bf5fe70b3db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/.gitignore`
- **Purpose:** Excludes local build/test artifacts for this vendored submodule.
- **Important symbols/configuration:** `_obj/`, `unix.test`.
- **Dependencies/integration:** Used by Git tooling only; no runtime impact.
- **Risks:** Accidentally committing generated/test binaries if patterns change.
- **Study notes:** Confirms this tree is expected to be code-generated/tested locally.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/README.md`
- **Purpose:** Maintainer guide for generating `x/sys/unix` syscall/types/constants.
- **Important symbols/configuration:** Old host-header build vs Dockerized Linux build; generators `mkall.sh`, `mksyscall.go`, `mksysnum`, `mkerrors.sh`, `mkpost.go`, `mkmerge`.
- **Dependencies/integration:** Ties generated `z*` files to kernel/libc headers and per-OS scripts.
- **Risks:** Header drift, non-reproducible outputs (old flow), wrong OS/version provenance.
- **Study notes:** Core reference for understanding why vendored `z*` files look machine-generated and OS-sliced.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/affinity_linux.go`
- **Purpose:** Linux CPU affinity bitmask APIs (fixed and dynamic masks).
- **Important symbols/configuration:** `CPUSet`, `CPUSetDynamic`, `NewCPUSet`, `SchedGetaffinity*`, `SchedSetaffinity*`, `_NCPUBITS`, `_CPU_SETSIZE`.
- **Dependencies/integration:** Uses `RawSyscall`, Linux syscall numbers, `unsafe`, `math/bits`.
- **Risks:** Fixed `CPUSet` caps at CPU IDs 0–1023; wrong size can yield `EINVAL`; out-of-range setters silently no-op.
- **Study notes:** Dynamic variant is the safer API for large-core hosts and modern NUMA systems.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/aliases.go`
- **Purpose:** Re-exports selected `syscall` types under `unix`.
- **Important symbols/configuration:** Type aliases `Signal`, `Errno`, `SysProcAttr`; broad Unix build tag.
- **Dependencies/integration:** Compile-time aliasing only; keeps API compatibility.
- **Risks:** Behavior tied to stdlib `syscall` type definitions.
- **Study notes:** Small but important for cross-package type compatibility.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_aix_ppc64.s`
- **Purpose:** AIX/ppc64 syscall entry shims.
- **Important symbols/configuration:** `·syscall6`, `·rawSyscall6` jump to `syscall` package.
- **Dependencies/integration:** Relies on runtime/syscall implementation for AIX.
- **Risks:** ABI/signature mismatch would break low-level syscall path.
- **Study notes:** Minimal trampoline pattern; no direct syscall opcode here.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_bsd_386.s`
- **Purpose:** BSD/386 syscall trampoline stubs.
- **Important symbols/configuration:** `Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`, `RawSyscall6`.
- **Dependencies/integration:** Delegates to `syscall` package/runtime-known entrypoints.
- **Risks:** Stack frame size and calling convention are architecture-sensitive.
- **Study notes:** “Just jump” strategy avoids duplicating runtime syscall machinery.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_bsd_amd64.s`
- **Purpose:** BSD/amd64 syscall trampolines.
- **Important symbols/configuration:** Same entrypoints as 386 variant, amd64 frame sizes.
- **Dependencies/integration:** Thin delegation to `syscall` package.
- **Risks:** Wrong frame layout can corrupt call ABI.
- **Study notes:** Pattern repeated across BSD arches.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_bsd_arm.s`
- **Purpose:** BSD/arm syscall trampolines.
- **Important symbols/configuration:** Branch (`B`) to syscall implementations.
- **Dependencies/integration:** Runtime/syscall-owned syscall logic.
- **Risks:** ARM branch/call convention differences matter.
- **Study notes:** Same abstraction goal as amd64/386 files.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_bsd_arm64.s`
- **Purpose:** BSD/arm64 syscall trampolines.
- **Important symbols/configuration:** `Syscall*` and `RawSyscall*` jump stubs.
- **Dependencies/integration:** Uses `syscall` package entrypoints.
- **Risks:** ABI drift across toolchains/OS variants.
- **Study notes:** Keeps architecture-specific assembly minimal.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_bsd_ppc64.s`
- **Purpose:** BSD/ppc64 trampoline stubs.
- **Important symbols/configuration:** Standard syscall and raw syscall jump symbols.
- **Dependencies/integration:** Delegates to `syscall`.
- **Risks:** ppc64 calling convention issues if mismatched.
- **Study notes:** Extends BSD multi-arch support matrix.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_bsd_riscv64.s`
- **Purpose:** BSD/riscv64 syscall trampolines.
- **Important symbols/configuration:** `Syscall*`, `RawSyscall*` jump wrappers.
- **Dependencies/integration:** Runtime/syscall-defined internals.
- **Risks:** riscv64 ABI and register usage sensitivity.
- **Study notes:** Confirms riscv64 BSD support in vendor snapshot.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_linux_386.s`
- **Purpose:** Linux/386 syscall path, including explicit `NoError` variants.
- **Important symbols/configuration:** `INVOKE_SYSCALL INT $0x80`, `SyscallNoError`, `RawSyscallNoError`, `socketcall`, `seek`.
- **Dependencies/integration:** Calls `runtime·enter/exitsyscall`; delegates other paths to `syscall`.
- **Risks:** Legacy `int 0x80` path performance/compat nuance; register setup bugs are catastrophic.
- **Study notes:** Demonstrates why 32-bit Linux has extra syscall-id and calling quirks.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_linux_amd64.s`
- **Purpose:** Linux/amd64 syscall shims plus direct `NoError` syscall implementation.
- **Important symbols/configuration:** `SYSCALL` instruction, register setup (`DI/SI/DX/R10/R8/R9`), `gettimeofday` jump.
- **Dependencies/integration:** Runtime enter/exit hooks for scheduler awareness.
- **Risks:** Register ordering mistakes would silently corrupt syscall arguments.
- **Study notes:** `NoError` variants avoid errno decoding overhead where caller handles semantics.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_linux_arm.s`
- **Purpose:** Linux/arm syscall trampolines and direct no-error calls.
- **Important symbols/configuration:** `SWI $0`, syscall number in `R7`.
- **Dependencies/integration:** Runtime enter/exit hooks; delegated standard wrappers.
- **Risks:** ARM EABI register convention sensitivity.
- **Study notes:** `seek` handled via syscall package symbol.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_linux_arm64.s`
- **Purpose:** Linux/arm64 syscall stubs with direct `SVC`.
- **Important symbols/configuration:** Trap in `R8`, args in `R0-R5`, `SyscallNoError`/`RawSyscallNoError`.
- **Dependencies/integration:** Runtime enter/exit around scheduler-visible syscalls.
- **Risks:** Return register interpretation (`R0/R1`) must match ABI.
- **Study notes:** Mirrors amd64 design, arm64 register mapping.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_linux_loong64.s`
- **Purpose:** Linux/loong64 syscall wrappers.
- **Important symbols/configuration:** `SYSCALL`, trap in `R11`, sets `r2` to 0 in no-error path.
- **Dependencies/integration:** Runtime enter/exit hooks.
- **Risks:** Newer arch support can lag kernel/toolchain edge cases.
- **Study notes:** Shows x/sys expansion to loong64.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_linux_mips64x.s`
- **Purpose:** Linux mips64/mips64le no-error syscall assembly.
- **Important symbols/configuration:** Trap in `R2`; returns in `R2/R3`.
- **Dependencies/integration:** Standard jump delegation for other syscall funcs.
- **Risks:** Endianness/ABI variant mismatch potential.
- **Study notes:** Explicit register handling highlights non-uniform return conventions.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_linux_mipsx.s`
- **Purpose:** Linux mips/mipsle syscall assembly.
- **Important symbols/configuration:** Includes `Syscall9`; `SYSCALL` with 32-bit registers.
- **Dependencies/integration:** Runtime enter/exit for scheduler-aware variant.
- **Risks:** 32-bit truncation and argument width pitfalls.
- **Study notes:** Necessary because mips has distinct low-level call conventions.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_linux_ppc64x.s`
- **Purpose:** Linux ppc64/ppc64le explicit no-error syscall path.
- **Important symbols/configuration:** Uses `SYSCALL R9`; only `NoError` variants defined here.
- **Dependencies/integration:** Assumes standard `Syscall` wrappers exist elsewhere.
- **Risks:** Partial function set may confuse readers; compile-time symbol resolution is key.
- **Study notes:** Architecture-specific specialization only where needed.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_linux_riscv64.s`
- **Purpose:** Linux/riscv64 syscall wrappers with direct `ECALL`.
- **Important symbols/configuration:** Trap in `A7`, args in `A0-A2`, returns `A0/A1`.
- **Dependencies/integration:** Runtime enter/exit for non-raw path.
- **Risks:** Kernel/userspace ABI updates can impact low-level assumptions.
- **Study notes:** Clean modern arch implementation pattern.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_linux_s390x.s`
- **Purpose:** Linux/s390x syscall wrappers.
- **Important symbols/configuration:** Branch `BR` to syscall package; direct `SYSCALL` for `NoError`.
- **Dependencies/integration:** Runtime hooks around scheduler-visible calls.
- **Risks:** s390x register conventions are less familiar and easy to misread.
- **Study notes:** Similar shape to other Linux arch files, with s390x mnemonics.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_openbsd_mips64.s`
- **Purpose:** OpenBSD/mips64 syscall trampoline file.
- **Important symbols/configuration:** `Syscall*` and `RawSyscall*` jump wrappers.
- **Dependencies/integration:** Delegates implementation to `syscall` package.
- **Risks:** Platform niche; regressions may be lightly exercised.
- **Study notes:** Maintains parity with other OpenBSD arches.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_solaris_amd64.s`
- **Purpose:** Solaris amd64 syscall bridge symbols.
- **Important symbols/configuration:** `sysvicall6`, `rawSysvicall6`.
- **Dependencies/integration:** Runtime/syscall Solaris-specific backend.
- **Risks:** Solaris-specific ABI paths easy to break without CI coverage.
- **Study notes:** Uses SysV-style call naming, unlike standard Linux-style wrappers.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/asm_zos_s390x.s`
- **Purpose:** Major z/OS s390x assembly runtime/glue layer for LE, SVC, errno/err2, safe pointer probes.
- **Important symbols/configuration:** `initZosLibVec`, `svcCall`, `svcLoad/svcUnload`, `CallLeFuncWithErr`, `ptrtest`, `safeload`, extensive control-block offsets/macros.
- **Dependencies/integration:** Tight coupling to z/OS PSA/LCA/CAA layout, LE function descriptors, runtime `save_g/load_g`.
- **Risks:** Extremely fragile to ABI/control-block changes; manual byte opcodes are hard to audit.
- **Study notes:** High-value file for z/OS port understanding; treat as platform-critical assembly substrate.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/auxv.go`
- **Purpose:** Exposes ELF auxiliary vector via runtime hook on Go 1.21+.
- **Important symbols/configuration:** `runtime_getAuxv` linkname, `Auxv()` returns `[][2]uintptr`, ENOENT/EINVAL checks.
- **Dependencies/integration:** Depends on runtime-provided auxv access and `unsafe.Slice`.
- **Risks:** Non-ELF/locked-down environments return errors; linkname ties to runtime internals.
- **Study notes:** Fresh-copy semantics avoid caller aliasing bugs.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/auxv_unsupported.go`
- **Purpose:** Fallback `Auxv()` for pre-Go-1.21 builds.
- **Important symbols/configuration:** Always returns `ENOTSUP`.
- **Dependencies/integration:** Build-tag gate preserves API shape across toolchains.
- **Risks:** Consumers must handle unsupported path.
- **Study notes:** Clean compatibility shim.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/bluetooth_linux.go`
- **Purpose:** Linux Bluetooth protocol/channel/socket-level constants.
- **Important symbols/configuration:** `BTPROTO_*`, `HCI_CHANNEL_*`, `SOL_BLUETOOTH/SOL_HCI/...`.
- **Dependencies/integration:** Constant-only support used by socket/ioctl wrappers elsewhere.
- **Risks:** Kernel header drift can require regeneration/update.
- **Study notes:** No behavior; reference map for low-level Bluetooth calls.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/bpxsvc_zos.go`
- **Purpose:** z/OS BPX service wrappers and structs for stat/open/chattr/ptrace/getthent/etc.
- **Important symbols/configuration:** `bpxcall`, `A2e/E2a`, BPX offsets (`BPX4OPN`, `BPX4STA`, ...), large ptrace constant block, packed-like structs (`Pgtha`, `Bpxystat_t`, `Bpxyatt_t`).
- **Dependencies/integration:** Relies on `bpxsvc_zos.s` assembly call path and EBCDIC conversion; heavy `unsafe.Pointer` parameter arrays.
- **Risks:** Fixed-size buffers (1024), alignment/packing assumptions, EBCDIC conversion correctness, opaque return triplets (`rv/rc/rn`) easy to misuse.
- **Study notes:** Core z/OS Unix System Services interop layer; critical for file metadata and process/thread introspection.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/bpxsvc_zos.s`
- **Purpose:** Assembly implementation of `bpxcall` and ASCII↔EBCDIC conversion primitives.
- **Important symbols/configuration:** `bpxcall`, `A2e`, `E2a`, embedded 256-byte translation tables, USS vector lookup.
- **Dependencies/integration:** Called by Go BPX wrappers; depends on z/OS control blocks and calling conventions.
- **Risks:** Table errors or register misuse corrupts path conversion/system calls; comments include typos, so trust code not prose.
- **Study notes:** Essential companion to `bpxsvc_zos.go`; demonstrates direct z/OS ABI interaction.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/cap_freebsd.go`
- **Purpose:** Go-side manipulation of FreeBSD Capsicum capability rights bitsets.
- **Important symbols/configuration:** `CapRightsSet/Clear/IsSet/Init/Get/Limit`, version/size guards, `bit2idx` map.
- **Dependencies/integration:** Wraps lower-level cap syscalls and mirrors kernel bit layout.
- **Risks:** Rights version/index mismatch yields errors; subtle bit math bugs would be security-relevant.
- **Study notes:** Defensive checks are explicit; useful example of validating kernel-encoded bitfields.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/constants.go`
- **Purpose:** Cross-Unix `access(2)` mode constants.
- **Important symbols/configuration:** `R_OK`, `W_OK`, `X_OK`.
- **Dependencies/integration:** Shared by access wrappers across OS files.
- **Risks:** Minimal.
- **Study notes:** Small normalization layer.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/dev_aix_ppc.go`
- **Purpose:** Device number encoding helpers for AIX/ppc.
- **Important symbols/configuration:** `Major`, `Minor`, `Mkdev` bit splits.
- **Dependencies/integration:** Used when mapping stat `dev_t` values to major/minor.
- **Risks:** Comments say “Linux device number” despite AIX file; potential doc confusion.
- **Study notes:** Encoding differs from other OS files; do not assume portability.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/dev_aix_ppc64.go`
- **Purpose:** Device number helpers for AIX/ppc64 variant.
- **Important symbols/configuration:** 64-bit layout with `DEVNO64` high-bit marker.
- **Dependencies/integration:** Stat/dev tooling on AIX ppc64.
- **Risks:** Misinterpreting marker bit leads wrong major/minor extraction.
- **Study notes:** Architecture-specific encoding differs from AIX ppc file.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/dev_darwin.go`
- **Purpose:** Darwin dev number encode/decode.
- **Important symbols/configuration:** Major in bits 24..31, minor low 24 bits.
- **Dependencies/integration:** Uniform API with OS-specific implementation.
- **Risks:** Wrong assumptions if reused on non-Darwin inputs.
- **Study notes:** Straightforward compared to Linux split fields.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/dev_dragonfly.go`
- **Purpose:** DragonFlyBSD device number encode/decode.
- **Important symbols/configuration:** `Major` from byte 8..15; `Minor` preserves cookie bits.
- **Dependencies/integration:** Mirrors DragonFly `sys/types.h` semantics.
- **Risks:** “Minor as cookie” semantics can surprise consumers expecting simple integers.
- **Study notes:** Same pattern also in FreeBSD file.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/dev_freebsd.go`
- **Purpose:** FreeBSD device number encode/decode.
- **Important symbols/configuration:** Same cookie-style minor as DragonFly.
- **Dependencies/integration:** Consumed by filesystem/device tooling.
- **Risks:** Not interchangeable with Linux layout.
- **Study notes:** Keep OS-specific conversions explicit.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/dev_linux.go`
- **Purpose:** Linux/glibc-compatible 64-bit `dev_t` major/minor packing.
- **Important symbols/configuration:** Multi-field masks/shifts for backward compatibility.
- **Dependencies/integration:** Used by stat wrappers and callers decoding device IDs.
- **Risks:** Bitmask mistakes here would break broad device handling.
- **Study notes:** Good reference for Linux `sysmacros.h` encoding details.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/dev_netbsd.go`
- **Purpose:** NetBSD device number helpers.
- **Important symbols/configuration:** 12-bit major, split minor fields.
- **Dependencies/integration:** OS-specific implementation of common API.
- **Risks:** Cross-OS misuse gives wrong IDs.
- **Study notes:** NetBSD format is distinct from OpenBSD/FreeBSD/Linux.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/dev_openbsd.go`
- **Purpose:** OpenBSD device number helpers.
- **Important symbols/configuration:** 8-bit major; minor spread across low/high bits.
- **Dependencies/integration:** Used by consumers needing stable major/minor extraction.
- **Risks:** Non-obvious bit layout.
- **Study notes:** Similar API, different bit contract.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/dev_zos.go`
- **Purpose:** z/OS s390x device number helpers.
- **Important symbols/configuration:** 16-bit major/minor split.
- **Dependencies/integration:** Stat/device operations on z/OS.
- **Risks:** Limited to `zos && s390x`; no generic z/OS assumptions beyond this.
- **Study notes:** Simpler than many Unix variants.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/dirent.go`
- **Purpose:** Generic directory-entry integer parsing and dirent-to-name extraction.
- **Important symbols/configuration:** `readInt*`, `ParseDirent`, endian-switch via `isBigEndian`.
- **Dependencies/integration:** Uses per-OS `direntReclen/Ino/Namlen` helpers; shared by readdir wrappers.
- **Risks:** Malformed records can cause early termination; careful bounds checks mitigate OOB.
- **Study notes:** Skips `"."` and `".."`; returns consumed bytes for iterative parsing.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/endian_big.go`
- **Purpose:** Compile-time endian flag for big-endian architectures.
- **Important symbols/configuration:** `const isBigEndian = true` with arch build tags.
- **Dependencies/integration:** Used by `readInt` parsing helpers.
- **Risks:** Build-tag coverage must stay aligned with Go arch naming.
- **Study notes:** Tiny file but central to safe byte interpretation.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/endian_little.go`
- **Purpose:** Compile-time endian flag for little-endian architectures.
- **Important symbols/configuration:** `const isBigEndian = false`.
- **Dependencies/integration:** Complements `endian_big.go`.
- **Risks:** Same build-tag correctness concern.
- **Study notes:** Ensures no runtime branch on architecture detection.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/env_unix.go`
- **Purpose:** Unix env var wrappers.
- **Important symbols/configuration:** `Getenv`, `Setenv`, `Clearenv`, `Environ`, `Unsetenv`.
- **Dependencies/integration:** Thin passthrough to `syscall`.
- **Risks:** Behavior inherited from process-global environment semantics.
- **Study notes:** API consistency layer in `unix` namespace.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/fcntl.go`
- **Purpose:** Shared fcntl helpers for several OSes.
- **Important symbols/configuration:** `fcntl64Syscall` override hook, `FcntlInt`, `FcntlFlock`.
- **Dependencies/integration:** Uses `Syscall` and `unsafe.Pointer`; consumed by higher APIs.
- **Risks:** 32-bit Linux mismatch if `fcntl64Syscall` not overridden.
- **Study notes:** Centralizes errno handling for common fcntl forms.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/fcntl_darwin.go`
- **Purpose:** Darwin-specific fcntl wrappers, including preallocation struct support.
- **Important symbols/configuration:** `FcntlFstore` for `F_PREALLOCATE`.
- **Dependencies/integration:** Uses Darwin `fcntl` signature/behavior.
- **Risks:** Pointer-to-int cast assumptions rely on platform pointer width semantics.
- **Study notes:** Adds Darwin-only functionality beyond generic file lock/int commands.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/fcntl_linux_32bit.go`
- **Purpose:** Init-time syscall number fixup for 32-bit Linux fcntl.
- **Important symbols/configuration:** sets `fcntl64Syscall = SYS_FCNTL64`.
- **Dependencies/integration:** Alters behavior of shared `fcntl.go`.
- **Risks:** Missing this would break struct-size expectations for locks.
- **Study notes:** Small but essential compatibility patch.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/fdset.go`
- **Purpose:** Bitset helpers for `select` FD sets.
- **Important symbols/configuration:** `Set`, `Clear`, `IsSet`, `Zero` on `FdSet`.
- **Dependencies/integration:** Used by callers building `select` masks.
- **Risks:** No bounds checking on fd index; caller must ensure valid range.
- **Study notes:** Direct bit arithmetic mirrors C macros.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/gccgo.go`
- **Purpose:** gccgo fallback syscall wrappers where gc assembly can’t be used.
- **Important symbols/configuration:** `realSyscall*` externs, `Syscall*` and `RawSyscall*` wrappers with scheduler enter/exit.
- **Dependencies/integration:** Couples to C bridge (`gccgo_c.c`) and `syscall.Entersyscall`.
- **Risks:** Varargs syscall bridge correctness and errno propagation rely on C layer.
- **Study notes:** Demonstrates alternate implementation strategy for non-gc toolchains.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/gccgo_c.c`
- **Purpose:** C bridge enabling varargs `syscall()` invocation for gccgo.
- **Important symbols/configuration:** `gccgoRealSyscall`, `gccgoRealSyscallNoError`, `struct ret`.
- **Dependencies/integration:** Symbol names use `GOPKGPATH`/label-prefix macros for Go linkage.
- **Risks:** C ABI/linker-name mismatch can break builds; errno is thread-local and must be read immediately.
- **Study notes:** Practical workaround for gccgo cgo limitations.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/gccgo_linux_amd64.go`
- **Purpose:** gccgo/linux/amd64 `gettimeofday` binding.
- **Important symbols/configuration:** extern `realGettimeofday`, `syscall.GetErrno()`.
- **Dependencies/integration:** Supplements gccgo syscall coverage with specific libc symbol.
- **Risks:** Relies on negative return convention and current errno.
- **Study notes:** Narrow platform-specific addon for gccgo path.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ifreq_linux.go`
- **Purpose:** Type-safe Linux `ifreq` wrapper for ioctl networking APIs.
- **Important symbols/configuration:** `Ifreq`, `NewIfreq`, union accessor methods (`Uint16/32`, `Inet4Addr`), internal `ifreqData` for pointer payload ioctls.
- **Dependencies/integration:** Heavy `unsafe` casts; used by ioctl helpers like ethtool/hwtstamp.
- **Risks:** Union layout misuse and pointer safety are delicate; requires correct name length and address family.
- **Study notes:** Strongly improves ergonomics over raw `ifreq` byte arrays.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ioctl_linux.go`
- **Purpose:** Linux-specific ioctl convenience API spanning RTC, ethtool, PTP, watchdog, clone/dedupe, HID, KCM, loop devices.
- **Important symbols/configuration:** Many `Ioctl*` helpers, `FdToClockID`, `FileDedupeRange` marshalling.
- **Dependencies/integration:** Built on `ioctl/ioctlPtr`, `Ifreq` wrappers, extensive Linux constants/structs.
- **Risks:** Complex buffer packing (`FIDEDUPERANGE`) and kernel ABI-version differences; requires correct fd type.
- **Study notes:** High-surface utility layer that maps common ioctl patterns into safer typed calls.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ioctl_signed.go`
- **Purpose:** ioctl helper variants for platforms with signed request type (`int`).
- **Important symbols/configuration:** `IoctlSet/Get*` for ints, strings, termios, winsize.
- **Dependencies/integration:** Build-tagged for aix/solaris.
- **Risks:** Request-type mismatch across OS families is a common portability bug.
- **Study notes:** This split prevents accidental type conversion bugs at call sites.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ioctl_unsigned.go`
- **Purpose:** ioctl helper variants for platforms with unsigned request type (`uint`).
- **Important symbols/configuration:** API mirrors signed file but `req uint`.
- **Dependencies/integration:** Used by Linux/BSD/Darwin/Hurd/OpenBSD/NetBSD/etc.
- **Risks:** Same API name across files means build tags must resolve correctly.
- **Study notes:** Uniform facade despite per-OS ioctl type differences.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ioctl_zos.go`
- **Purpose:** z/OS ioctl helpers with termios special handling via `Tcgetattr/Tcsetattr`.
- **Important symbols/configuration:** Validates `req` against `TCGETS/TCSETS*`; uses `runtime.KeepAlive`.
- **Dependencies/integration:** Mixes generic ioctl calls and z/OS-specific termios wrappers.
- **Risks:** Unsupported req returns `ENOSYS`; callers expecting generic ioctl behavior must adapt.
- **Study notes:** Good example of semantic adaptation where ioctl behavior diverges.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/mkall.sh`
- **Purpose:** Top-level generation orchestrator for syscall/types/errors files.
- **Important symbols/configuration:** Dispatch by `GOOS_GOARCH`; Docker path for Linux; per-OS `mksyscall/mksysnum/mktypes/mkasm` commands.
- **Dependencies/integration:** Invokes generator Go programs and shell scripts; writes `zsyscall*`, `ztypes*`, `zerrors*`, etc.
- **Risks:** Environment-sensitive; wrong `GOOS/GOARCH` or tool versions generate invalid vendor code.
- **Study notes:** Key script for reproducing vendored generated files.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/mkerrors.sh`
- **Purpose:** Generates constants/errors/signals tables from C preprocessor output plus runtime C probe program.
- **Important symbols/configuration:** Huge per-OS include lists, awk filters, `_errors.c` generator, Docker guard for Linux build system.
- **Dependencies/integration:** Requires C compiler/toolchain, `go tool cgo`, shell utils.
- **Risks:** Regex over/under-matching constants, header drift, host toolchain differences.
- **Study notes:** Central source of `zerrors_*` and human-readable `errorList/signalList`.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/mmap_nomremap.go`
- **Purpose:** Initializes mmap tracker for OSes without `mremap`.
- **Important symbols/configuration:** global `mapper` as `mmapper` with `active` map.
- **Dependencies/integration:** Used by mmap/munmap APIs for slice tracking.
- **Risks:** Tracking map correctness affects unmap safety.
- **Study notes:** Paired with `mremap.go` on Linux/NetBSD.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/mremap.go`
- **Purpose:** Linux/NetBSD mremap-capable mapper with active-slice bookkeeping.
- **Important symbols/configuration:** `mremapMmapper`, `Mremap`, `MremapPtr`, flags checks including `mremapFixed`/`mremapDontunmap`.
- **Dependencies/integration:** `unsafe` slice conversion, shared mapper lock/map.
- **Risks:** Requires exact slice identity/capacity; stale map entries or wrong flags can yield `EINVAL` or memory alias hazards.
- **Study notes:** Defensive validation prevents remapping arbitrary non-managed slices.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/pagesize_unix.go`
- **Purpose:** Exposes runtime page size for Unix targets.
- **Important symbols/configuration:** `Getpagesize()` passthrough.
- **Dependencies/integration:** Calls `syscall.Getpagesize`.
- **Risks:** Minimal.
- **Study notes:** Standard utility used by memory-mapping callers.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/pledge_openbsd.go`
- **Purpose:** OpenBSD `pledge(2)` wrappers with runtime version gate.
- **Important symbols/configuration:** `Pledge`, `PledgePromises`, `PledgeExecpromises`, `majmin`, `pledgeAvailable`.
- **Dependencies/integration:** Uses `Uname` release parsing and lower-level `pledge` syscall wrapper.
- **Risks:** Version parsing assumes single-digit major/minor positions; could misparse multi-digit formats.
- **Study notes:** Enforces minimum OpenBSD 6.4 contract before syscall usage.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ptrace_darwin.go`
- **Purpose:** Darwin ptrace adapter.
- **Important symbols/configuration:** `ptrace` delegates to generated `ptrace1`.
- **Dependencies/integration:** Used by higher ptrace helpers in Darwin syscall file.
- **Risks:** iOS excluded; wrong build tags would expose unsupported API.
- **Study notes:** Tiny indirection to unify call sites.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ptrace_ios.go`
- **Purpose:** iOS ptrace stub.
- **Important symbols/configuration:** Always returns `ENOTSUP`.
- **Dependencies/integration:** Build-tag isolation for iOS.
- **Risks:** Callers must handle unsupported behavior.
- **Study notes:** Maintains API compatibility while forbidding unsupported operation.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/race.go`
- **Purpose:** Race-detector-enabled synchronization hooks.
- **Important symbols/configuration:** `raceenabled=true`, wrappers to `runtime.Race*`.
- **Dependencies/integration:** Used by I/O wrappers to mark memory synchronization.
- **Risks:** Only built on selected OS+race combos.
- **Study notes:** Important for correctness in race instrumented builds.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/race0.go`
- **Purpose:** No-op race hook implementations when race detector is off/unsupported.
- **Important symbols/configuration:** `raceenabled=false`, empty functions.
- **Dependencies/integration:** Compile-time substitution for same API.
- **Risks:** None; intentional stubs.
- **Study notes:** Keeps call sites simple without build-tag branching at each use.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/readdirent_getdents.go`
- **Purpose:** `ReadDirent` implementation via `Getdents` on most Unix targets.
- **Important symbols/configuration:** Single forwarding function.
- **Dependencies/integration:** Relies on OS-specific `Getdents` syscall wrappers.
- **Risks:** Behavior tied to low-level kernel dirent record format.
- **Study notes:** Part of portable readdir abstraction.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go`
- **Purpose:** `ReadDirent` implementation via `Getdirentries` (darwin/zos).
- **Important symbols/configuration:** Allocates non-nil `basep` pointer workaround.
- **Dependencies/integration:** Calls `Getdirentries` wrappers.
- **Risks:** Uses guessed 64-bit base type; comment notes uncertainty.
- **Study notes:** Compatibility shim where API differs from getdents-based systems.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/sockcmsg_dragonfly.go`
- **Purpose:** DragonFly-specific control-message alignment logic.
- **Important symbols/configuration:** `cmsgAlignOf` with runtime ABI-version check.
- **Dependencies/integration:** Uses `supportsABI(_dragonflyABIChangeVersion)`.
- **Risks:** Wrong ABI detection breaks ancillary data parsing.
- **Study notes:** Highlights historical ABI transition handling.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/sockcmsg_linux.go`
- **Purpose:** Linux socket ancillary message helpers for credentials, pktinfo, original destination parsing.
- **Important symbols/configuration:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4/6`, `ParseOrigDstAddr`.
- **Dependencies/integration:** Uses `Cmsghdr`, sockaddr raw structs, `unsafe`.
- **Risks:** Requires correct socket options (`SO_PASSCRED`, `IP*_RECVORIGDSTADDR`); malformed control messages can error.
- **Study notes:** Common for advanced IPC/proxying use cases.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/sockcmsg_unix.go`
- **Purpose:** Core cross-Unix ancillary message packing/parsing utilities.
- **Important symbols/configuration:** `CmsgLen`, `CmsgSpace`, `ParseSocketControlMessage`, `UnixRights`, `ParseUnixRights`.
- **Dependencies/integration:** Depends on per-OS `cmsgAlignOf`.
- **Risks:** Length/alignment validation crucial; malformed buffers return `EINVAL`.
- **Study notes:** Foundational for fd-passing and ancillary protocol support.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/sockcmsg_unix_other.go`
- **Purpose:** Default `cmsgAlignOf` rules for non-DragonFly Unix OSes.
- **Important symbols/configuration:** Runtime GOOS/GOARCH switching for alignment quirks (AIX, Darwin/Solaris, NetBSD/OpenBSD arm, z/OS).
- **Dependencies/integration:** Used by core cmsg helpers.
- **Risks:** Incorrect alignment causes subtle memory corruption/parsing bugs.
- **Study notes:** Captures historical kernel ABI oddities in one place.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/sockcmsg_zos.go`
- **Purpose:** z/OS-specific ancillary helpers (credentials/pktinfo encoding).
- **Important symbols/configuration:** Same APIs as Linux subset, minus `ParseOrigDstAddr`.
- **Dependencies/integration:** Builds on shared cmsg core.
- **Risks:** Feature parity differs from Linux; callers expecting full Linux helper set should guard by build tags.
- **Study notes:** Keeps z/OS API aligned where supported.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/symaddr_zos_s390x.s`
- **Purpose:** Exposes addresses of selected function symbols for z/OS fix-up mechanisms.
- **Important symbols/configuration:** `getPipe2Addr`, `get_FlockAddr`, `get_GetxattrAddr`, etc.
- **Dependencies/integration:** Likely consumed by z/OS dynamic patching/binder logic in Go side.
- **Risks:** Symbol renames or signature changes can silently break address-based wiring.
- **Study notes:** Platform-specific indirection hook, not regular syscall path.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall.go`
- **Purpose:** Package-level docs and shared string/byte conversion utilities.
- **Important symbols/configuration:** `ByteSliceFromString`, `BytePtrFromString`, `ByteSliceToString`, `BytePtrToString`, `_zero`.
- **Dependencies/integration:** Used pervasively by syscall wrappers for C-string conversion.
- **Risks:** `BytePtrToString` assumes NUL termination; missing NUL can crash.
- **Study notes:** Core safety boundary for string-to-syscall marshalling.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_aix.go`
- **Purpose:** AIX syscall wrappers, sockaddr conversion, wait/group/env-like helpers, and many `//sys` declarations for codegen.
- **Important symbols/configuration:** Wrapped APIs (`Utimes*`, `Accept`, `Sendfile` placeholder `ENOSYS`, `Wait4` ERESTART loop), AIX-specific sockaddr handling.
- **Dependencies/integration:** Feeds `mksyscall`; relies on generated stubs and runtime syscall machinery.
- **Risks:** Large surface with manual wrappers around generated calls; TODO/unimplemented paths (sendfile) may surprise callers.
- **Study notes:** Primary AIX behavior definition file; generated and handwritten code meet here.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_aix_ppc.go`
- **Purpose:** AIX/ppc type-width and syscall binding adjustments.
- **Important symbols/configuration:** `Getrlimit` alias, `Seek` alias, `mmap` signature, `SetLen` methods for structs.
- **Dependencies/integration:** Architecture-specific glue used by generic wrappers.
- **Risks:** Incorrect width conversions for timespec/timeval/iovec lead ABI breakage.
- **Study notes:** Pure adaptation layer for 32-bit ppc.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_aix_ppc64.go`
- **Purpose:** AIX/ppc64 adjustments, including timestamp field fixups in `Stat_t`.
- **Important symbols/configuration:** `fixStatTimFields` post-processing, `mmap64`, struct SetLen helpers.
- **Dependencies/integration:** Wraps generated `stat/fstat/lstat/fstatat`.
- **Risks:** Manual bit-shift correction indicates generated type mismatch risk.
- **Study notes:** Important example where generated types require runtime correction.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_bsd.go`
- **Purpose:** Shared BSD-family syscall wrappers and utilities.
- **Important symbols/configuration:** Wait status methods, sockaddr encode/decode, socket send/recvmsg helpers, sysctl helpers, utime/futime wrappers, kevent helper.
- **Dependencies/integration:** Major cross-file hub for Darwin/FreeBSD/NetBSD/OpenBSD/DragonFly.
- **Risks:** High-complexity shared layer; any regression impacts multiple OSes.
- **Study notes:** One of the most important integration files in this package.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_darwin.go`
- **Purpose:** Darwin-specific syscall wrappers, sockaddr extensions, xattr support, uname/sysctl behavior, IO vector helpers, and many direct syscall declarations.
- **Important symbols/configuration:** `Getdirentries` simulation via `fdopendir/readdir_r`, `SockaddrCtl`, `SockaddrVM`, xattr wrappers with nil-pointer semantics, `Connectx`, `Pipe`, `Sendfile`.
- **Dependencies/integration:** Uses runtime-imported libc trampolines and generated stubs; extends BSD shared layer.
- **Risks:** Emulation logic (`Getdirentries`) has semantic caveats/performance costs; many platform quirks handled manually.
- **Study notes:** Central Darwin adaptation file with substantial nontrivial behavior.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_darwin_amd64.go`
- **Purpose:** Darwin/amd64 arch-specific type helpers and syscall mappings.
- **Important symbols/configuration:** `setTimespec/Timeval`, `SetKevent`, `Syscall9` decl, `SYS_*64` stat aliases.
- **Dependencies/integration:** Supplies arch widths and syscall numbers for Darwin wrappers.
- **Risks:** Wrong syscall aliasing breaks stat/fs APIs.
- **Study notes:** Mostly mechanical architecture specialization.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_darwin_arm64.go`
- **Purpose:** Darwin/arm64 arch-specific helper and syscall declarations.
- **Important symbols/configuration:** Same helper set as amd64; non-`*64` syscall names on arm64.
- **Dependencies/integration:** Binds arm64 Darwin generated syscalls.
- **Risks:** Signature mismatch would be compile/runtime critical.
- **Study notes:** Parallels amd64 file with arm64 naming differences.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_darwin_libSystem.go`
- **Purpose:** Linkname bridge to stdlib `syscall` runtime-backed libc syscall functions on Darwin.
- **Important symbols/configuration:** `syscall_syscall*`, `syscall_rawSyscall*`, `syscallPtr` linknames.
- **Dependencies/integration:** Enables wrappers to call into runtime-provided syscall glue without duplicating assembly.
- **Risks:** Linkname dependency on stdlib internals is brittle across Go runtime changes.
- **Study notes:** Critical plumbing for Darwin backend.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_dragonfly.go`
- **Purpose:** DragonFly-specific syscall wrappers, ABI-version probing, dirent parsing math, pipe variants, uname/sysctl wrappers.
- **Important symbols/configuration:** `supportsABI`, `_dragonflyABIChangeVersion`, `Pipe2`, `extpread/extpwrite` wrappers, `Accept4`, `Sendfile`, `Dup3`.
- **Dependencies/integration:** Extends BSD shared base with DragonFly-specific quirks.
- **Risks:** Runtime ABI detection failure affects cmsg alignment and socket behavior.
- **Study notes:** Handles historical ABI change explicitly, useful for compatibility reasoning.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_dragonfly_amd64.go`
- **Purpose:** DragonFly/amd64 arch-specific helpers and sendfile syscall9 path.
- **Important symbols/configuration:** `Syscall9` declaration, `sendfile` wrapper using `SYS_SENDFILE`, SetLen helpers.
- **Dependencies/integration:** Supports higher-level DragonFly syscall file.
- **Risks:** Manual `Syscall9` argument wiring must match kernel ABI.
- **Study notes:** Compact arch adapter with direct sendfile implementation.

