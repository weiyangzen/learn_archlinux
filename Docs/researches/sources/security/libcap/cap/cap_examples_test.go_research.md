# Research: sources/security/libcap/cap/cap_examples_test.go

Source group: `group-026747-b6bce372fc19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/libcap/cap/License`
- Purpose: Declares dual-license terms for `libcap/cap`: `BSD-3-Clause OR GPL-2.0-only` (also shown as SPDX).
- Important symbols/configuration: Explicit “you choose” licensing model; full GPLv2 text embedded.
- Dependencies: Legal dependency for redistribution/compliance, not code.
- Integration role: Governs how downstream projects can consume, modify, and distribute this Go package.
- Risks: Mixing this package into projects with incompatible license policy can create distribution/compliance issues.
- Study notes: Treat SPDX line as canonical machine-readable identifier; use full text for legal review.

## `sources/security/libcap/cap/README`
- Purpose: Minimal package overview for Go bindings to Linux capabilities.
- Important symbols/configuration: References official libcap site and confirms dual BSD-3-Clause/GPL2 licensing.
- Dependencies: Informational pointer to upstream release/announcement source.
- Integration role: Entry-level orientation for users and packagers.
- Risks: Sparse docs; behavior details are in code/comments/tests, not here.
- Study notes: Use with `cap.go` docs for actual API semantics.

## `sources/security/libcap/cap/cap.go`
- Purpose: Core types and syscall wrappers for process/bounding/ambient capability operations.
- Important symbols/configuration: `Value`, `Flag`, `Set`, `Diff`; kernel ABI constants `kv1/kv2/kv3`; lazy init via `startUp.Do(cInit)`; runtime-detected `words` and `maxValues`.
- Dependencies: `syscall`, `unsafe`, synchronization primitives, plus global syscall routing (`multisc`, `singlesc`) from `syscalls.go`.
- Integration role: Foundation layer used by nearly every other file (`flags`, `text`, `file`, `iab`, `convenience`, `launch`).
- Risks: `GetProc()` panics on failure; write operations (`DropBound`, `SetAmbient`) are ordered and can partially apply before returning error.
- Study notes: Understand `syscaller` split (`r*` read vs `w*` write) and why write calls are serialized for process-wide security semantics.

## `sources/security/libcap/cap/cap_examples_test.go`
- Purpose: Executable examples documenting public API usage and expected text/binary forms.
- Important symbols/configuration: Examples for `FromText`, `GetProc`, `NewSet`, `MaxBits`, `IAB*`, `Export/Import`, `SetUID`.
- Dependencies: Public API surface; kernel/runtime environment affects non-Output-asserted examples.
- Integration role: Documentation-by-test for idiomatic calls and output formats.
- Risks: Environment-sensitive examples can behave differently depending on privileges/capabilities.
- Study notes: Good quick map of “happy path” API flow before diving into internal implementation.

## `sources/security/libcap/cap/cap_file_test.go`
- Purpose: Integration test for file capability set/get/remove behavior, including symlink handling.
- Important symbols/configuration: Requires Linux/go1.16 build tag; tests `SetFile`, `GetFile`, nil `*Set` removal semantics.
- Dependencies: Actual kernel file-capability support and `SETFCAP` privilege.
- Integration role: Verifies file xattr path is secure (rejects symlink targeting) and round-trip correctness.
- Risks: Privilege-dependent; skips without required capability, so CI coverage may be partial.
- Study notes: Shows expected semantics for removal (`var lesser *Set; lesser.SetFile(...)`).

## `sources/security/libcap/cap/cap_test.go`
- Purpose: Unit/integration coverage for bit masking, text parsing, import/export, IAB behavior, and launcher state isolation.
- Important symbols/configuration: Tests `bitOf/allMask`, `FromText/String`, `Import/Export`, `IABFromText`, `FuncLauncher`, `Prctl/Prctlw`.
- Dependencies: Global mutable package vars (`maxValues`, `words`, `MinExtFlagSize`) manipulated and restored in tests.
- Integration role: Regression protection for encoding/parsing and privileged state containment.
- Risks: Some tests rely on process capabilities and kernel support; stateful globals can make tests order-sensitive if extended carelessly.
- Study notes: `TestFuncLaunch` is key for confirming launch-thread privilege changes do not leak.

## `sources/security/libcap/cap/convenience.go`
- Purpose: Higher-level helpers for securebits, mode transitions, UID/GID switching, and prctl wrappers.
- Important symbols/configuration: `Secbits`, `Mode` enums (`NOPRIV`, `PURE1E`, `HYBRID`, etc.), `SetUID`, `SetGroups`, `Prctlw`.
- Dependencies: Low-level cap operations plus prctl/setuid/setgid syscalls.
- Integration role: Safer “policy-level” APIs layered over raw capability primitives.
- Risks: Mode transitions can be irreversible in practice (e.g., bounding drops, securebits locks); privileged mutations are multi-step and may fail mid-sequence.
- Study notes: `Mode.Set()` and `setMode()` are central for understanding package opinionated security posture.

## `sources/security/libcap/cap/fd.go`
- Purpose: Go 1.12+ file descriptor extraction without `File.Fd()` thread-pinning side effects.
- Important symbols/configuration: Uses `SyscallConn().Control()` to capture fd.
- Dependencies: `os.File` syscall connection interface.
- Integration role: Shared utility for file capability syscalls (`GetFd`, `SetFd`).
- Risks: Returns `^uintptr(0)` on `SyscallConn` failure; caller must handle invalid fd path indirectly via syscall errors.
- Study notes: Performance/runtime-behavior optimization specifically for Go scheduler/thread semantics.

## `sources/security/libcap/cap/fdlegacy.go`
- Purpose: Pre-Go1.12 fallback for fd extraction.
- Important symbols/configuration: Direct `file.Fd()` conversion.
- Dependencies: Older Go toolchains.
- Integration role: Compatibility bridge selected by build tags.
- Risks: Uses thread-locking behavior noted as suboptimal.
- Study notes: Historical compatibility only; modern builds should use `fd.go`.

## `sources/security/libcap/cap/file.go`
- Purpose: File capability xattr read/write, serialization/deserialization, and external binary import/export.
- Important symbols/configuration: `security.capability` xattr name; VFS revisions 1/2/3 structs; errors (`ErrBadSize`, `ErrBadMagic`, `ErrBadPath`, `ErrOutOfRange`); `ExtMagic`, `MinExtFlagSize`.
- Dependencies: Linux xattr syscalls (`GETXATTR`, `SETXATTR`, `F*XATTR`), `/proc/self/fd` path logic, `procRoot` from `iab.go`.
- Integration role: Connects capability sets to executable files and interoperable binary encoding with libcap C APIs.
- Risks: Linux effective bits for file caps are lossy by design (single legacy effective flag); incorrect assumptions here can cause privilege surprises.
- Study notes: `SetFile` has a special unreadable-file path using `O_PATH|O_NOFOLLOW` plus stable `/proc/self/fd/<n>`.

## `sources/security/libcap/cap/flags.go`
- Purpose: Bit-level capability flag manipulation and set comparison.
- Important symbols/configuration: `GetFlag`, `SetFlag`, `FillFlag`, `ClearFlag`, `Cf`, `Diff.Has`; `ErrBadValue`; helper `bitOf`, `allMask`.
- Dependencies: Runtime-discovered `words`/`maxValues`; mutex-protected `Set.flat`.
- Integration role: Core mutator/query operations used across parsing, import/export, and convenience APIs.
- Risks: `bitOf` allows up to `Value(words*32)` (inclusive check), so call sites must still treat out-of-range carefully.
- Study notes: `SetFlag` is transactional for requested values (restores prior state on first encountered error).

## `sources/security/libcap/cap/go.mod`
- Purpose: Module metadata for Go package.
- Important symbols/configuration: Module path `kernel.org/pub/linux/libs/security/libcap/cap`; `go 1.11`; dependency on `.../psx v1.2.78`.
- Dependencies: `psx` provides all-thread syscall behavior for POSIX-like semantics.
- Integration role: Pins core runtime dependency for capability writes across threads.
- Risks: Old Go baseline may constrain language/runtime features in this package.
- Study notes: The `psx` dependency is security-relevant, not just convenience.

## `sources/security/libcap/cap/iab.go`
- Purpose: IAB abstraction over Inheritable/Ambient/Bounding vectors, including parsing and process application.
- Important symbols/configuration: `IAB`, `Vector` (`Inh/Amb/Bound`), `IABDiff`, `IABGetProc`, `IABGetPID`, `SetVector`, `Fill`, `Cf`, `ProcRoot`.
- Dependencies: `GetProc`, `GetAmbient`, `GetBound`, `/proc/<pid>/status` parsing.
- Integration role: Higher-order model for inheritable privilege state used by launcher and user APIs.
- Risks: `IABGetPID` depends on `/proc` formatting and mount location; malformed or unexpected proc data yields invalid parse.
- Study notes: Bound vector is stored inverted (`nb`), so “raised” means blocked/dropped in kernel bounding set.

## `sources/security/libcap/cap/launch.go`
- Purpose: Controlled callback/exec launcher using disposable thread-local security state.
- Important symbols/configuration: `Launcher`, `FuncLauncher`, `Launch`, setters (`SetUID`, `SetGroups`, `SetMode`, `SetIAB`, `SetChroot`), launch errors (`ErrNoLaunch`, ambiguity errors).
- Dependencies: Go runtime thread locking, syscall `ForkExec`, state machine from `syscalls.go`, validation in `oslocks*.go`.
- Integration role: Escape hatch for per-launch privilege variance while keeping normal package operations process-synchronized.
- Risks: Explicitly not strong isolation; misuse of non-cap syscalls in callbacks can corrupt runtime security assumptions.
- Study notes: Critical pattern is launching on a locked non-main thread and waiting for that thread’s exit before restoring global write semantics.

## `sources/security/libcap/cap/legacy.go`
- Purpose: Arch-specific syscall constant selection for setgroups on linux/arm and linux/386.
- Important symbols/configuration: `sysSetGroupsVariant = SYS_SETGROUPS32`.
- Dependencies: Kernel syscall numbering differences.
- Integration role: Used by `SetGroups` helper.
- Risks: Wrong build-tag selection would break supplementary group changes.
- Study notes: Pure compatibility shim.

## `sources/security/libcap/cap/modern.go`
- Purpose: Non-arm/386 syscall constant selection for setgroups.
- Important symbols/configuration: `sysSetGroupsVariant = SYS_SETGROUPS`.
- Dependencies: Standard Linux syscall ABI on most archs.
- Integration role: Paired with `legacy.go` to keep `SetGroups` portable.
- Risks: Minimal; build-tag correctness is key.
- Study notes: Complement of `legacy.go`.

## `sources/security/libcap/cap/names.go`
- Purpose: Auto-generated canonical capability names, values, and bidirectional maps.
- Important symbols/configuration: `NamedCount = 41`; constants from `CHOWN` through `CHECKPOINT_RESTORE`; maps `names` and `bits`.
- Dependencies: Kernel capability namespace at generation time.
- Integration role: Powers `Value.String()` and `FromName()`, text parsing/formatting, user-facing diagnostics.
- Risks: Can lag newer kernels; unknown capabilities then appear numeric only.
- Study notes: Generated file; edits should come from generator (`mknames.go`), not manual changes.

## `sources/security/libcap/cap/oslockluster.go`
- Purpose: Pre-Go1.10 launcher support gate (disabled path).
- Important symbols/configuration: `LaunchSupported = false`; `validatePA` returns `ErrNoLaunch`.
- Dependencies: Go runtime behavior before locked-thread cleanup support.
- Integration role: Compile-time safety block for unsupported runtimes.
- Risks: Launch APIs unavailable on these builds by design.
- Study notes: Historical guardrail tied to old Go runtime bugs/features.

## `sources/security/libcap/cap/oslocks.go`
- Purpose: Go1.10+ launcher support validation.
- Important symbols/configuration: `LaunchSupported = true`; `validatePA` forbids conflicting `SysProcAttr` fields (chroot/credential/ambient).
- Dependencies: `syscall.ProcAttr` and `SysProcAttr`.
- Integration role: Ensures launcher-controlled privilege settings are not ambiguously duplicated in raw proc attrs.
- Risks: Misconfigured caller-provided `ProcAttr.Sys` leads to explicit ambiguity errors.
- Study notes: Central enforcement of “use Launcher setters, not mixed low-level fields.”

## `sources/security/libcap/cap/syscalls.go`
- Purpose: Syscall backend wiring and synchronization state machine for safe capability writes during launches.
- Important symbols/configuration: `multisc` (psx-backed writes), `singlesc` (raw syscall writes), launch states (`launchIdle/launchActive/launchBlocked`), `scwStateSC`, `scwSetState`.
- Dependencies: `psx` package, runtime thread APIs, syscall TID introspection.
- Integration role: Concurrency/security backbone preventing unsafe interleaving of process-wide and launch-thread-local privileged writes.
- Risks: Complex state transitions; deadlock or state leak bugs here would have broad security impact.
- Study notes: Understand this before modifying launcher or any write-path syscall behavior.

## `sources/security/libcap/cap/text.go`
- Purpose: Textual encoding/decoding of capabilities and `Set` string canonicalization.
- Important symbols/configuration: `Value.String`, `FromName`, `Set.String`, `FromText`, `ErrBadText`, operation syntax (`=`, `+`, `-`, `all`).
- Dependencies: Name maps from `names.go`; bit operations from `flags.go`; runtime `maxValues`.
- Integration role: Human-readable config/API boundary and compatibility target with libcap text semantics.
- Risks: Parser is intentionally permissive/complex; malformed or ambiguous input can fail with `ErrBadText`, and understanding reset semantics is critical.
- Study notes: `Set.String()` uses histogram-based compression, so equivalent sets may have many input forms but one canonical-ish output for that version.

