# Research: sources/virtualization-containers/containerd/vendor/github.com/moby/sys/capability/capability_linux.go

Source group: `group-028919-aad64e565d24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/capability/CHANGELOG.md`
- **Purpose:** Release history for the vendored `moby/sys/capability` fork, with semantic-versioned behavior/API changes.
- **Important symbols/config:** Tracks API additions like `GetAmbient`/`SetAmbient`/`ResetAmbient`, `GetBound`/`DropBound`, and deprecations (`List` in favor of `ListKnown`/`ListSupported`).
- **Dependencies:** References pkg.go.dev API docs, GitHub releases, and upstream PR links.
- **Integration role:** Critical for understanding behavior differences across vendor bumps (notably `Apply` semantics and capability handling changes).
- **Risks:** Upgrading across `0.1.x -> 0.4.0` can change runtime behavior (e.g., `Apply` now errors on non-zero `pid`, removed `CAP_LAST_CAP` variable, old capability versions removed).
- **Study notes:** Focus first on `0.4.0` and `0.3.0`; they contain most migration-impacting API and behavior updates.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/capability/LICENSE`
- **Purpose:** Defines redistribution and liability terms.
- **Important symbols/config:** BSD-2-Clause-style terms (retain copyright notice + disclaimer in source/binary distributions).
- **Dependencies:** None in code; legal dependency for reuse/compliance.
- **Integration role:** Enables containerd to vendor and redistribute this package.
- **Risks:** Compliance risk if notice/disclaimer isn’t preserved in redistributed artifacts.
- **Study notes:** Treat as permissive license with standard warranty/liability disclaimer.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/capability/README.md`
- **Purpose:** Short package identity doc; states this is a fork of `syndtr/gocapability` for Linux capabilities.
- **Important symbols/config:** Points to `CHANGELOG.md` and `capabilities(7)` man page; mentions alternative `libcap` Go package.
- **Dependencies:** External docs (`man7`, pkg.go.dev).
- **Integration role:** Minimal orientation for maintainers; not implementation detail.
- **Risks:** Sparse README means behavior understanding must come from code/changelog.
- **Study notes:** Use as entry point only; detailed semantics live in `capability*.go`.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/capability/capability.go`
- **Purpose:** Public API surface (`Capabilities` interface + constructors/helpers).
- **Important symbols/config:** `CapType` sets (`EFFECTIVE`, `PERMITTED`, `INHERITABLE`, `BOUNDING`, `AMBIENT`), mutators (`Set`/`Unset`/`Fill`/`Clear`), lifecycle (`Load`/`Apply`), and top-level helpers (`LastCap`, ambient/bounding functions).
- **Dependencies:** Delegates to platform-specific implementations (`newPid`, `newFile`, `lastCap`, etc.).
- **Integration role:** Stable abstraction consumed by callers; decouples users from Linux syscall/xattr details.
- **Risks:** Deprecated constructors (`NewPid`, `NewFile`) auto-load state and may mask desired lazy-loading patterns; callers should migrate to `*2` APIs.
- **Study notes:** `Apply(kind)` only commits selected groups; understanding `kind` bitmasks is key to safe use.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/capability/capability_linux.go`
- **Purpose:** Linux implementation for process/file capabilities, including ambient/bounding operations.
- **Important symbols/config:** `capsV3`, `capsFile`, kernel version constants (`linuxCapVer*`), `capUpperMask`, `capVersion`/`lastCap` caching via `sync.OnceValues`, `/proc/*/status` parsing (`CapBnd`, `CapAmb`), and `Apply` gating by `CapType` groups.
- **Dependencies:** `capget`/`capset`/`prctl` wrappers, `/proc/sys/kernel/cap_last_cap`, `/proc/<pid>/status`, xattr helpers (`getVfsCap`/`setVfsCap`).
- **Integration role:** Core enforcement path for runtime capability mutations used by higher-level container/runtime logic.
- **Risks:** Capability mutation is privilege-sensitive; `Apply` intentionally rejects non-zero `pid` changes, ignores `EINVAL` for unsupported kernel features (ambient/bounding ops), and behavior varies by kernel support and effective `CAP_SETPCAP`.
- **Study notes:** Separate mental models: `capsV3` (process state) vs `capsFile` (file xattr state). `capsFile.Apply` only affects `CAPS`, not ambient/bounding.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/capability/capability_noop.go`
- **Purpose:** Non-Linux stub implementation.
- **Important symbols/config:** Build tag `!linux`; all constructors/helpers return `errNotSup`.
- **Dependencies:** Standard `errors` only.
- **Integration role:** Keeps API compilable cross-platform while making capability operations explicit no-ops with errors.
- **Risks:** Callers that ignore errors may assume capabilities were applied on unsupported platforms.
- **Study notes:** `LastCap()` returns `-1` with error; platform checks or error propagation are mandatory.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/capability/enum.go`
- **Purpose:** Type system and canonical capability constants/list APIs.
- **Important symbols/config:** `CapType` bit flags (`CAPS`, `BOUNDS`, `AMBS` composites), capability constants `CAP_CHOWN`..`CAP_CHECKPOINT_RESTORE`, `ListKnown`, `ListSupported`, deprecated `List`.
- **Dependencies:** `slices.DeleteFunc` (Go stdlib) + runtime `LastCap()` for kernel filtering.
- **Integration role:** Shared enum contract used by API callers and string/list generation.
- **Risks:** Constant set may lag future kernel additions; callers relying on exhaustive modern capabilities should prefer `ListSupported()` + robust unknown handling.
- **Study notes:** `ListSupported()` is runtime-aware and safer than static lists in heterogeneous environments.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/capability/enum_gen.go`
- **Purpose:** Generated mapping for `Cap.String()` and static ordered capability list.
- **Important symbols/config:** `String()` switch and `list()` backing `ListKnown`.
- **Dependencies:** Generated from `go:generate` directive in `enum.go`.
- **Integration role:** Avoids manual drift in string/list plumbing and centralizes known-cap ordering.
- **Risks:** Regeneration required when enum constants change; stale generated code can desync names/lists.
- **Study notes:** Treat as derived artifact; update generator inputs, not this file directly.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/capability/syscall_linux.go`
- **Purpose:** Low-level Linux syscall/xattr bridge layer.
- **Important symbols/config:** Raw wrappers for `SYS_CAPGET`, `SYS_CAPSET`, `SYS_PRCTL`; ambient `prctl` op constants; file capability xattr constants (`security.capability`, v1/v2 masks/flags); `vfscapData` encoding.
- **Dependencies:** `syscall`, `unsafe`, kernel syscall ABI, filesystem xattr support.
- **Integration role:** Foundation used by `capability_linux.go` for all kernel interactions.
- **Risks:** ABI-sensitive unsafe/raw-syscall code; mis-sized/invalid xattr payloads return `EINVAL`; only v1/v2 file-cap formats accepted.
- **Study notes:** `getVfsCap` handles `ENODATA` by returning an empty v2-like state; effective flag semantics are reconstructed from magic bits.

