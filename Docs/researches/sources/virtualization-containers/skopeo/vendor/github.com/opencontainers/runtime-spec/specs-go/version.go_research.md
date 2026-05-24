# Research: sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/runtime-spec/specs-go/version.go

Source group: `group-037375-88f22a38860e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/runtime-spec/specs-go/config.go`

**Purpose**
Defines the OCI runtime configuration model (`Spec`) and nearly all subordinate structs/enums used to serialize `config.json` for containers/VM-style workloads across Linux, Windows, Solaris, z/OS, and FreeBSD.

**Important symbols/configuration**
- `Spec`: root document (`ociVersion`, `process`, `root`, `mounts`, `hooks`, platform blocks like `linux`, `windows`, `vm`, etc.).
- `Process` + `User`: process launch contract (args/env/cwd, uid/gid, caps, rlimits, no-new-privileges, SELinux/AppArmor, scheduler, IO priority, CPU affinity).
- `Linux` + `LinuxResources`: namespace, cgroup, seccomp, device, sysctl, mount propagation, masked/readonly paths, NUMA policy, Intel RDT.
- `Hooks`: lifecycle hook points (`createRuntime`, `createContainer`, `startContainer`, `poststart`, `poststop`) and deprecated `prestart`.
- Platform-specific blocks: `Windows*`, `Solaris*`, `ZOS*`, `FreeBSD*`, `VM*`.
- Large enum sets for seccomp actions/operators/arch flags, scheduler policies/flags, namespace types, memory policy modes.

**Dependencies**
- Direct import: `os` (for `os.FileMode` in Linux/FreeBSD device structs).
- Strong internal dependency on same-package types and constants; many fields are JSON-tagged with `omitempty` and platform tags.

**Integration role**
- This is the canonical typed schema for OCI config in vendored `runtime-spec`.
- Any code reading/writing OCI specs in this repo should map through these types for validation/serialization consistency.

**Risks**
- Many fields are optional pointers/slices/maps: nil vs zero-value semantics can change emitted JSON behavior.
- Deprecated fields remain present (`Hooks.Prestart`, Linux kernel memory note), risking legacy/new-runtime mismatch.
- Cross-platform fields coexist in one struct; invalid platform combinations are possible unless validated elsewhere.
- Several policy values are free-form strings/enums at type level but not runtime-validated here.

**Study notes**
- Track where `Spec` is marshaled/unmarshaled in skopeo paths to see effective validation boundaries.
- Check how consuming code handles deprecated hooks and seccomp notify (`listenerPath`, fd naming) compatibility.
- Confirm runtime-side expectations for newer fields (`time` namespace, `memoryPolicy`, `scheduler`) vs deployed kernel/runtime versions.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/runtime-spec/specs-go/state.go`

**Purpose**
Defines OCI runtime state payloads (`state.json`-style structures) and container lifecycle status constants.

**Important symbols/configuration**
- `ContainerState`: `"creating" | "created" | "running" | "stopped"`.
- `State`: runtime-visible container status (`ociVersion`, `id`, `status`, `pid`, `bundle`, `annotations`).
- `SeccompFdName`: constant `"seccompFd"` for fd name exchange conventions.
- `ContainerProcessState`: process-oriented state bundle with passed fd names, pid, metadata, and nested `State`.

**Dependencies**
- No imports; pure data model in `specs` package.

**Integration role**
- Shared contract for runtime↔caller state inspection and process execution metadata passing.
- Supports features like seccomp notify fd handoff via named descriptors.

**Risks**
- `Status` is typed string; unknown values are possible unless checked by caller.
- `Pid` is `omitempty` in `State`, so absent PID must be interpreted carefully during create/created phases.
- `Fds` index-order contract is fragile if producer/consumer disagree on descriptor ordering.

**Study notes**
- Verify where `SeccompFdName` is matched in higher layers for fd passing.
- Audit callers for strict handling of state transitions instead of string equality scattered across code.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/runtime-spec/specs-go/version.go`

**Purpose**
Publishes the OCI spec version supported by these vendored types.

**Important symbols/configuration**
- Version components: `VersionMajor=1`, `VersionMinor=3`, `VersionPatch=0`, `VersionDev=""`.
- `Version`: computed string via `fmt.Sprintf("%d.%d.%d%s", ...)`, currently `1.3.0`.

**Dependencies**
- Direct import: `fmt`.

**Integration role**
- Single source of truth for stamping/checking `ociVersion` in spec/state documents generated or validated against this package.

**Risks**
- Vendored version drift: repo behavior may diverge from host runtimes supporting older/newer OCI revisions.
- `VersionDev` suffix mechanism can alter compatibility signaling in development snapshots if set non-empty.

**Study notes**
- Compare this vendored `1.3.0` with runtime/tooling versions actually used in the broader repo to detect compatibility gaps.

