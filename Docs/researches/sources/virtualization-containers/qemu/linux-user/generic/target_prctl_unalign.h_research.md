# Research: sources/virtualization-containers/qemu/linux-user/generic/target_prctl_unalign.h

Source group: `group-036489-7133d40868db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/linux-user/generic/fcntl.h`
- **Purpose:** Generic target-side `open(2)`/`fcntl(2)` flag and command definitions, plus lock-owner/lock-struct ABI layouts.
- **Important symbols/config:** `TARGET_O_*`, `TARGET_F_*`, `TARGET_F_OFD_*`; composed flags like `TARGET_O_SYNC`; structs `target_f_owner_ex`, `target_flock`, `target_flock64`; override hooks via `#ifndef` and `TARGET_HAVE_ARCH_STRUCT_FLOCK*`.
- **Dependencies:** ABI typedefs (`abi_long`, `abi_llong`, etc.), arch padding macros (`TARGET_ARCH_FLOCK_PAD`, `TARGET_ARCH_FLOCK64_PAD`).
- **Integration role:** Core constant/layout source for linux-user syscall translation between guest ABI and host `fcntl/open` behavior.
- **Risks:** Wrong per-arch numeric values or struct packing causes silent syscall misbehavior (especially record locking and 32/64 ABI boundaries).
- **Study notes:** Compare with arch-specific headers under `linux-user/*/` to confirm overridden constants and flock padding.

### FILE: `sources/virtualization-containers/qemu/linux-user/generic/signal.h`
- **Purpose:** Generic guest signal numbers, `sigaction` flags, `sigprocmask` modes, and alt-stack structure.
- **Important symbols/config:** `TARGET_SA_*`, `TARGET_SIG*` (1..`TARGET_SIGRTMIN`), `TARGET_SIG_BLOCK/UNBLOCK/SETMASK`, `target_sigaltstack`, `TARGET_SS_*`, `TARGET_MINSIGSTKSZ`.
- **Dependencies:** ABI integer/ulong types.
- **Integration role:** Used by signal delivery/emulation and signal-related syscall argument marshalling.
- **Risks:** Signal numbering/flag mismatches across architectures; comment indicates `TARGET_SA_NOCLDWAIT` “not supported yet”.
- **Study notes:** Verify where RT signals beyond `SIGRTMIN` are handled and whether arch overrides exist.

### FILE: `sources/virtualization-containers/qemu/linux-user/generic/sockbits.h`
- **Purpose:** Generic socket-level (`SOL_SOCKET`) option numbers for `getsockopt/setsockopt`.
- **Important symbols/config:** `TARGET_SOL_SOCKET`, broad `TARGET_SO_*` set including newer `_NEW` time/timestamp options.
- **Dependencies:** None beyond consumers in syscall translation.
- **Integration role:** Numeric mapping layer for guest socket option constants.
- **Risks:** Kernel evolution/arch divergence can desync constants; time-related options are particularly compatibility-sensitive.
- **Study notes:** Check architecture-specific sockbits overrides and translation code paths for timeval/timespec size handling.

### FILE: `sources/virtualization-containers/qemu/linux-user/generic/target_errno_defs.h`
- **Purpose:** Canonical generic guest errno number table (asm-generic based).
- **Important symbols/config:** `TARGET_E*` definitions from `EPERM=1` through `EHWPOISON=133`.
- **Dependencies:** Used by errno conversion helpers (host↔target).
- **Integration role:** Fundamental for syscall return/error translation correctness.
- **Risks:** Any mismatch against target ABI breaks userspace error handling semantics; aliases may be defined elsewhere and must stay consistent.
- **Study notes:** Audit architecture-specific errno override headers and conversion tables for exact parity.

### FILE: `sources/virtualization-containers/qemu/linux-user/generic/target_flat.h`
- **Purpose:** Default FLAT binary loader policy macros for architectures without custom `target_flat.h`.
- **Important symbols/config:** `flat_*` macro hooks for relocation validity, relocation address computation, persistence, and write-back (`flat_put_addr_at_rp`).
- **Dependencies:** `put_user_ual`, pointer/relocation semantics from linux-user FLAT loader.
- **Integration role:** Plug-in contract used by FLAT executable loading code.
- **Risks:** Defaults are mostly identity behavior; unsuitable for arches needing nontrivial relocation/persistence rules.
- **Study notes:** Read FLAT loader call sites to see each hook’s exact expected semantics before arch customization.

### FILE: `sources/virtualization-containers/qemu/linux-user/generic/target_mman.h`
- **Purpose:** Generic memory-management constants for `mmap`, `madvise`, and `msync` families.
- **Important symbols/config:** `TARGET_MAP_*`, `TARGET_PROT_SEM`, `TARGET_MADV_*` (including newer populate/pageout/cold), `TARGET_MS_*`; many `#ifndef` override points.
- **Dependencies:** Consumer translation code for memory syscalls.
- **Integration role:** Shared target ABI constant source for memory-related syscall decoding/encoding.
- **Risks:** Missing/new kernel flags or arch-specific values can cause wrong syscall behavior; bit collisions are hard to diagnose.
- **Study notes:** Cross-check with current kernel UAPI and per-arch headers for completeness and numeric compatibility.

### FILE: `sources/virtualization-containers/qemu/linux-user/generic/target_prctl_unalign.h`
- **Purpose:** Generic handlers for `prctl(PR_GET_UNALIGN/PR_SET_UNALIGN)` in linux-user.
- **Important symbols/config:** `do_prctl_get_unalign`, `do_prctl_set_unalign`; uses `CPUState.prctl_unalign_sigbus`, `PR_UNALIGN_NOPRINT`, `PR_UNALIGN_SIGBUS`, `put_user_u32`.
- **Dependencies:** `CPUArchState`, `CPUState`, `env_cpu()`, user-memory write helpers.
- **Integration role:** Implements guest-visible unaligned-access prctl state in emulator CPU state.
- **Risks:** Setter accepts bitmask without strict validation beyond SIGBUS bit; unsupported policy bits are ignored silently.
- **Study notes:** Confirm how this state is consumed during actual unaligned access traps for each CPU target.

### FILE: `sources/virtualization-containers/qemu/linux-user/generic/target_resource.h`
- **Purpose:** Generic `rlimit` struct layouts and `RLIMIT_*` numeric constants.
- **Important symbols/config:** `target_rlimit`, `target_rlimit64`, `TARGET_RLIM_INFINITY`, `TARGET_RLIMIT_*` (CPU..RTTIME).
- **Dependencies:** ABI integer widths (`abi_ulong`, `abi_ullong`).
- **Integration role:** Used by `getrlimit/setrlimit/prlimit` marshalling between guest and host representations.
- **Risks:** Width/sign mismatches for infinity and limit fields across ABIs.
- **Study notes:** Check compatibility with host-side conversion helpers, especially 32-bit guest on 64-bit host.

### FILE: `sources/virtualization-containers/qemu/linux-user/generic/target_structs.h`
- **Purpose:** Generic SysV IPC structure ABI definitions.
- **Important symbols/config:** `target_ipc_perm`, `target_shmid_ds`; `#if TARGET_ABI_BITS == 32` padding around time fields.
- **Dependencies:** ABI types and `TARGET_ABI_BITS`.
- **Integration role:** Shared layout contract for shm-related syscall data exchange.
- **Risks:** Layout/padding drift directly breaks `shmctl`/shared-memory metadata interpretation.
- **Study notes:** Validate field offsets against target libc/kernel ABI docs for each supported ABI width.

### FILE: `sources/virtualization-containers/qemu/linux-user/generic/termbits.h`
- **Purpose:** Generic terminal/tty ABI: termios structs, flag bits, line-control constants, and ioctl numbers.
- **Important symbols/config:** `target_termios/termios2/ktermios`, `TARGET_NCCS`, `TARGET_V*`, `TARGET_*FLAG` bitmasks, baud-rate constants, extensive `TARGET_TIOC*/TC*` ioctl definitions, packet-mode flags.
- **Dependencies:** `TARGET_IO/TARGET_IOR/TARGET_IOW/TARGET_IOWR` macros (defined elsewhere), referenced types in ioctl macros (e.g., `struct serial_iso7816`).
- **Integration role:** Central constant/layout header for tty-related `ioctl` translation and termios state marshalling.
- **Risks:** Ioctl encoding/layout mismatches are high-impact and architecture-sensitive; partial type availability for macro operands must remain consistent at compile sites.
- **Study notes:** Trace ioctl dispatch tables to confirm which commands are implemented vs declared, and where arch overrides diverge.

