# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/signal/signal_unsupported.go

Source group: `group-027930-7ddbc110309e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/signal/signal_common.go`
- Purpose: Shared parsing helpers that convert user-provided signal strings into `syscall.Signal`.
- Important symbols/configuration: `ParseSignal`, `ParseSignalNameOrNumber`; normalizes names by uppercasing and trimming `SIG` prefix; `ParseSignalNameOrNumber` also trims leading `-` (CLI-style `-9` / `-TERM`).
- Dependencies: `strconv`, `strings`, `fmt`, `syscall`, plus package-level `signalMap` supplied by platform-specific files.
- Integration role: Front door for validating kill/stop signal inputs before runtime signaling logic.
- Risks: `ParseSignal` accepts any non-zero integer (including negative), so correctness depends on callers preferring `ParseSignalNameOrNumber` and/or later validation; error sentinel is `-1` which is non-idiomatic but consistent in this package.
- Study notes: Check call sites to confirm they use `ParseSignalNameOrNumber` for CLI inputs and handle invalid numeric ranges.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/signal/signal_linux.go`
- Purpose: Linux signal definitions and catch/stop helpers for non-MIPS Linux.
- Important symbols/configuration: build tag `linux && !mips...`; `sigrtmin=34`, `sigrtmax=64`; `SIGWINCH` alias; `signalMap` includes standard + realtime (`RTMIN+n`, `RTMAX-n`) entries.
- Dependencies: `os`, `os/signal`, `syscall`, `golang.org/x/sys/unix`.
- Integration role: Supplies actual Linux signal numbers and runtime registration behavior used by shared parsing code.
- Risks: `signalMap` includes aliases (`CHLD`/`CLD`, `IO`/`POLL`) so `CatchAll` may register duplicates; realtime bounds are hardcoded and may not match all kernels/ABIs.
- Study notes: Verify whether downstream code expects deterministic signal iteration order (map iteration is random) and whether realtime signals are used in practice.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/signal/signal_linux_mipsx.go`
- Purpose: MIPS-specific Linux variant of signal definitions/handling.
- Important symbols/configuration: build tag `linux && (mips || mipsle || mips64 || mips64le)`; `sigrtmax=127` (differs from non-MIPS); includes `EMT` signal not present in the other Linux file.
- Dependencies: same as non-MIPS Linux file (`os`, `os/signal`, `syscall`, `x/sys/unix`).
- Integration role: Architecture override ensuring parse/register behavior matches MIPS signal numbering/ranges.
- Risks: Architecture divergence can cause subtle cross-arch behavior differences, especially for realtime signals and portability of configured signal names.
- Study notes: If debugging cross-arch issues, compare parsed numeric outputs for `RT*` names between this and non-MIPS builds.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/signal/signal_unsupported.go`
- Purpose: Non-Linux fallback that preserves parsing map but disables runtime catch/stop behavior.
- Important symbols/configuration: build tag `!linux`; Linux-like numeric `signalMap` hardcoded via `syscall.Signal(...)`; `SIGWINCH` set to `0xff`; `CatchAll`/`StopCatch` `panic`.
- Dependencies: `os`, `syscall`.
- Integration role: Allows code to compile on non-Linux while making runtime signal subscription explicitly unsupported.
- Risks: Any non-Linux path invoking `CatchAll` or `StopCatch` will panic; hardcoded Linux values may mislead if reused for host-native signaling assumptions.
- Study notes: Ensure non-Linux binaries gate these functions behind platform checks and only use this package for parsing/normalization where safe.

