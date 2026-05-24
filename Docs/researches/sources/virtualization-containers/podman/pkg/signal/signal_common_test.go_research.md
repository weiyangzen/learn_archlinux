# Research: sources/virtualization-containers/podman/pkg/signal/signal_common_test.go

Source group: `group-034772-f9e87b8c117e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/signal/signal_common.go`
- **Purpose:** Cross-platform signal utilities: parse user-provided signal names/numbers, register forwarding handlers, and format signals for Docker-compatible strings.
- **Important symbols/configuration:** `SignalBufferSize=2048` (matches runc buffer sizing intent), `ParseSignal`, `ParseSignalNameOrNumber`, `CatchAll`, `StopCatch`, `ParseSysSignalToName`, `ToDockerFormat`.
- **Dependencies:** Go stdlib `os/signal`, `syscall`, `strconv`, `strings`, `fmt`; relies on platform-provided `SignalMap` and `isSignalIgnoredBySigProxy`.
- **Integration role:** Core parsing/forwarding layer used by higher-level sig-proxy/container control paths, with OS-specific signal tables injected via build-tagged files.
- **Risks:** Numeric parsing accepts any nonzero integer (`923` valid), so semantic validity is deferred downstream; `ParseSysSignalToName` is map-iteration-based, so alias signals (same numeric value) may return nondeterministic names; `StopCatch` closes caller channel (safe for this package’s ownership model, risky if shared writers exist).
- **Study notes:** `ToDockerFormat` gracefully falls back to raw number string when signal name lookup fails, preserving compatibility for unknown/RT/custom values.

## `sources/virtualization-containers/podman/pkg/signal/signal_common_test.go`
- **Purpose:** Unit coverage for parse and reverse-lookup behavior in `signal_common.go`.
- **Important symbols/configuration:** `TestParseSignal`, `TestParseSignalNameOrNumber`, `TestParseSysSignalToName`.
- **Dependencies:** `testing`, `syscall`, and compile-time `SignalMap` behavior from target OS build.
- **Integration role:** Protects user-facing CLI/API parsing semantics (case-insensitive names, optional `SIG` prefix, numeric pass-through, invalid input errors).
- **Risks:** No tests for `CatchAll`, `StopCatch`, `ToDockerFormat`, or ignored-signal policy; no assertions around alias-name nondeterminism in reverse lookup.
- **Study notes:** Test explicitly documents permissive numeric behavior (`"923"` accepted), which appears intentional contract rather than bug.

## `sources/virtualization-containers/podman/pkg/signal/signal_linux.go`
- **Purpose:** Linux (non-MIPS) signal catalog and sig-proxy ignore policy.
- **Important symbols/configuration:** Build tag excludes MIPS variants; `sigrtmin=34`, `sigrtmax=64`; `SIGWINCH` export; large `SignalMap` including RT ranges (`RTMIN+n`, `RTMAX-n`); `isSignalIgnoredBySigProxy`.
- **Dependencies:** `golang.org/x/sys/unix` for canonical Linux signal constants; `syscall`.
- **Integration role:** Primary Linux mapping used by parser/formatter and forwarding setup in common code.
- **Risks:** Aliases (`CHLD/CLD`, `ABRT/IOT`, `IO/POLL`) can cause reverse-name instability; hardcoded RT bounds assume Linux ABI conventions for this arch set.
- **Study notes:** Ignore list (`SIGCHLD`, `SIGPIPE`, `SIGURG`, `SIGSTOP`) reflects practical Podman runtime behavior and Go runtime interaction (`SIGURG` note references Go 1.14 preemption).

## `sources/virtualization-containers/podman/pkg/signal/signal_linux_mipsx.go`
- **Purpose:** Linux MIPS-family variant of signal catalog.
- **Important symbols/configuration:** Build tag for `mips/mipsle/mips64/mips64le`; `sigrtmin=34`, `sigrtmax=127` (key difference from non-MIPS); includes `EMT` entry; same ignore policy.
- **Dependencies:** `golang.org/x/sys/unix`, `syscall`.
- **Integration role:** Ensures parsing/formatting/forwarding matches MIPS signal numbering and RT range.
- **Risks:** Divergence from non-MIPS map must stay synchronized for shared names/policies; reverse-lookup alias nondeterminism still applies.
- **Study notes:** This file exists mainly to correct architecture-specific RT max semantics; behavior otherwise intentionally mirrors standard Linux path.

## `sources/virtualization-containers/podman/pkg/signal/signal_unix.go`
- **Purpose:** Non-Linux Unix fallback (aix/darwin/*bsd/solaris/zos) providing Linux-like signal number map for Podman workflows.
- **Important symbols/configuration:** Build tag for Unix non-Linux OSes; hardcoded Linux numeric constants in `SignalMap`; `sigrtmin=34`, `sigrtmax=64`; same ignore policy as Linux.
- **Dependencies:** `syscall` only (no `x/sys/unix` here).
- **Integration role:** Lets common signal parsing/formatting compile and behave consistently where Podman client code may run off-Linux.
- **Risks:** Uses Linux-sourced constants on non-Linux kernels; correctness is contractually tied to “Podman runs containers on Linux,” so local signal semantics may not truly match host OS.
- **Study notes:** Comments explicitly acknowledge this portability compromise and frame it as low-risk for current product assumptions.

## `sources/virtualization-containers/podman/pkg/signal/signal_unsupported.go`
- **Purpose:** Last-resort implementation for unsupported OS targets.
- **Important symbols/configuration:** Broad negative build tag; Linux-like hardcoded `SignalMap`; `SIGWINCH` set to sentinel `0xff`; `isSignalIgnoredBySigProxy` always returns `false`.
- **Dependencies:** `syscall`.
- **Integration role:** Keeps package buildable outside supported OS sets; avoids special ignore behavior and forwards all signals in this mode.
- **Risks:** Semantics are largely synthetic; sentinel `SIGWINCH` and Linux-derived values may not correspond to real host behavior; forwarding-all policy differs from supported platforms.
- **Study notes:** This is a compile-time compatibility shim, not a strong runtime correctness path.

