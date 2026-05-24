# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_freebsd_amd64.go

Source group: `group-034302-16b2b6d1c04c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_freebsd_386.go`

- **Purpose**: Generated FreeBSD/386 constant + errno/signal mapping file for `golang.org/x/sys/unix`; provides syscall numbers/flags/types as Go constants.
- **Key symbols/config**:
  - Build gate: `//go:build 386 && freebsd`
  - Generated markers: `mkerrors.sh -m32`, `cgo -godefs -- -m32 _const.go`
  - Large constant sets (`AF_*`, `SO_*`, `SIO*`, `IP*`, `TCP_*`, `PT_*`, etc.), plus `errorList` and `signalList`.
- **Dependencies**: only `import "syscall"`; constants are typed as `syscall.Errno`/`syscall.Signal` where relevant.
- **Integration role**: architecture-specific backend for FreeBSD builds of the vendored `unix` package; other package files consume these constants/tables for syscall wrappers and error/signal string behavior.
- **Notable 386 traits**:
  - 32-bit sizing impacts many ioctl values (e.g., `BIOCGDLTLIST`, `SIOCGIFCONF` forms).
  - `BPF_ALIGNMENT = 0x4`, `NFDBITS = 0x20`.
  - Has x86-specific ptrace constants like `PT_GETXMMREGS`/`PT_SETXMMREGS`.
- **Risks/study notes**:
  - Do not edit manually; regenerated artifacts will overwrite changes.
  - Vendor drift vs upstream `x/sys`/FreeBSD headers can silently break ioctl/ptrace behavior.
  - For portability debugging, compare this file with amd64/arm variants to catch struct-size-induced constant differences.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_freebsd_amd64.go`

- **Purpose**: Same role as above, but for FreeBSD/amd64 ABI and data-layout.
- **Key symbols/config**:
  - Build gate: `//go:build amd64 && freebsd`
  - Generated markers: `mkerrors.sh -m64`, `cgo -godefs -- -m64 _const.go`
  - Includes same broad constant domains and the same `errorList`/`signalList` structure.
- **Dependencies**: `syscall` package only.
- **Integration role**: selected only on FreeBSD amd64 builds; ensures vendored `unix` wrappers use correct numeric ABI constants.
- **Notable amd64 traits**:
  - 64-bit-dependent ioctl encodings differ from 32-bit files.
  - `BPF_ALIGNMENT = 0x8`, `NFDBITS = 0x40`.
  - Has `MAP_32BIT`, and wider caps like `CAP_IOCTLS_ALL = 0x7fffffffffffffff`.
  - Ptrace set differs from 386/arm (xstate accessors present, no arm VFP constants).
- **Risks/study notes**:
  - Numeric constants are ABI-sensitive; mixing files across arch breaks runtime behavior despite compiling.
  - Keep synced with upstream x/sys when FreeBSD adds/removes socket/TCP/ioctl options.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_freebsd_arm.go`

- **Purpose**: FreeBSD/arm generated constants/errors/signals for `unix` package.
- **Key symbols/config**:
  - Build gate: `//go:build arm && freebsd`
  - Generated markers: `mkerrors.sh` and `cgo -godefs -- _const.go` (no explicit `-m32/-m64` flag in header).
  - Same constant families plus `errorList`/`signalList`.
- **Dependencies**: `syscall` import only.
- **Integration role**: arm-specific syscall constant source for FreeBSD targets in vendored `x/sys/unix`.
- **Notable arm traits**:
  - 32-bit-style layout in many encodings (`NFDBITS = 0x20`, `BPF_ALIGNMENT = 0x4`).
  - Ptrace uses ARM FP register constants (`PT_GETVFPREGS`/`PT_SETVFPREGS`) instead of x86 XMM/xstate constants.
  - Some ioctl numeric values align with 32-bit families but are not guaranteed identical to 386.
- **Risks/study notes**:
  - Architecture-specific ptrace/ioctl constants are easy to misuse in cross-arch tooling.
  - Treat these files as generated ABI snapshots; regenerate/update from upstream rather than hand-fixing.

