# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/signal/signal_unsupported.go

Source group: `group-035647-d05b2d82caf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `signal_common.go`
**Purpose**
- Provides platform-agnostic parsing helpers that convert user-facing signal strings into `syscall.Signal`.

**Important symbols/config**
- `ParseSignal(rawSignal string)`: accepts numeric (`"9"`) or symbolic (`"KILL"`, `"SIGKILL"`) input; rejects `0`; returns `-1` + error on invalid input.
- `ParseSignalNameOrNumber(rawSignal string)`: additionally accepts leading `-` (e.g., `"-TERM"`), then resolves via `ParseSignal` and case-insensitive fallback scan of `signalMap`.
- Relies on `signalMap` defined in platform-specific files.

**Dependencies**
- Standard libs: `fmt`, `strconv`, `strings`, `syscall`.
- Indirect dependency on per-OS/arch `signalMap`.

**Integration role**
- Canonical parsing boundary for CLI/API signal inputs before kill/stop behavior elsewhere in Podman/common code.

**Risks**
- Numeric parsing accepts any nonzero integer; out-of-range/unsupported values are not validated here.
- Two-pass name lookup (`uppercase+trim SIG` then `EqualFold` loop) is slightly redundant but functionally tolerant.

**Study notes**
- `SIG` prefix normalization is only in `ParseSignal`; `ParseSignalNameOrNumber` broadens compatibility with leading `-`.
- Error sentinel `-1` is consistently used for invalid conversions.

---

## `signal_linux.go`
**Purpose**
- Linux (non-MIPS*) signal definitions and runtime signal subscription helpers.

**Important symbols/config**
- Build tag: `linux && !mips && !mipsle && !mips64 && !mips64le`.
- Constants: `sigrtmin=34`, `sigrtmax=64`, `SIGWINCH=syscall.SIGWINCH`.
- `signalMap`: maps symbolic names (`TERM`, `KILL`, `RTMIN+N`, `RTMAX-N`) to `unix`/numeric signal values.
- `CatchAll(sigc)`: subscribes channel to all mapped signals.
- `StopCatch(sigc)`: calls `signal.Stop` then closes channel.

**Dependencies**
- `os`, `os/signal`, `syscall`, `golang.org/x/sys/unix`.

**Integration role**
- Supplies Linux canonical signal universe used by parser and signal-forwarding paths.

**Risks**
- `CatchAll` iterates map values; duplicate numeric values from aliases (`CHLD`/`CLD`, etc.) may be passed repeatedly (usually harmless).
- `StopCatch` closes caller-owned channel; unsafe if multiple producers/consumers assume different lifecycle.

**Study notes**
- Real-time range is hardcoded rather than kernel-queried.
- `SIGWINCH` constant exists partly for cross-compilation compatibility expectations.

---

## `signal_linux_mipsx.go`
**Purpose**
- Linux MIPS-specific variant of signal map and handlers.

**Important symbols/config**
- Build tag: `linux && (mips || mipsle || mips64 || mips64le)`.
- Constants: `sigrtmin=34`, `sigrtmax=127` (key divergence from non-MIPS); `SIGWINCH=syscall.SIGWINCH`.
- `signalMap` largely mirrors Linux map, but includes MIPS-relevant `EMT`.
- Same `CatchAll` / `StopCatch` behavior as non-MIPS Linux file.

**Dependencies**
- Same as `signal_linux.go`.

**Integration role**
- Ensures parsing/forwarding aligns with MIPS signal numbering and RT range.

**Risks**
- Architecture-specific RT upper bound must stay correct; mismatch could misparse RT signals.
- Same channel-close ownership caveat as other Linux implementation.

**Study notes**
- This file exists mainly to preserve correct realtime signal semantics across Linux architectures.

---

## `signal_unsupported.go`
**Purpose**
- Non-Linux compatibility stub: allows signal parsing logic to compile while explicitly disabling runtime catch/stop behavior.

**Important symbols/config**
- Build tag: `!linux`.
- `SIGWINCH` fake value: `syscall.Signal(0xff)`.
- `signalMap` uses Linux numeric constants encoded directly (comment notes sourced from Linux `x/sys/unix`).
- `CatchAll` and `StopCatch` both `panic("Unsupported on non-linux platforms")`.

**Dependencies**
- `os`, `syscall`.

**Integration role**
- Supports code reuse (especially parsing/tests/tooling) on non-Linux builds without pretending signal handling works.

**Risks**
- Any non-Linux runtime path invoking `CatchAll`/`StopCatch` will hard panic.
- Linux-number assumptions may drift over time if upstream definitions evolve.

**Study notes**
- Intent is explicit: Podman container runtime is Linux-centric; this file is a guardrail, not functional parity.

---

## Cross-file observations
**Purpose/integration summary**
- `signal_common.go` is parser front-end; platform files provide `signalMap` and catch/stop implementation behind build tags.

**Key configuration split**
- Linux non-MIPS vs Linux MIPS differs primarily in realtime max (`64` vs `127`) and one extra signal name (`EMT` on MIPS file).
- Non-Linux keeps parse-time mapping but disables runtime signaling via panic.

**Primary risks to track**
- Hardcoded RT bounds and numeric tables.
- Channel lifecycle ownership in `StopCatch`.
- Parser permissiveness for arbitrary nonzero numeric input.

