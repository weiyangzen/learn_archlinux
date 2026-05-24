# Research: sources/virtualization-containers/runc/vendor/modules.txt

Source group: `group-037068-c2855cdc6820`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/modules.txt`

**Purpose**
- `vendor/modules.txt` is Go’s vendoring manifest for `runc`; it records the exact module versions and vendored package paths used for offline/reproducible builds.
- It is metadata, not executable logic.

**Important symbols/configuration**
- `# <module> <version>` lines pin module versions (for example `github.com/opencontainers/runtime-spec v1.3.0`).
- `## explicit; go X.Y` marks modules explicitly required by `go.mod` and the module’s declared Go baseline.
- Following package-path lines enumerate which packages from each module are actually vendored/used.

**Dependencies and what they indicate**
- Runtime/container core: `opencontainers/runtime-spec`, `opencontainers/cgroups`, `moby/sys/*`, `containerd/console`.
- Kernel/security surface: `libseccomp-golang`, `opencontainers/selinux`, `moby/sys/capability`, `vishvananda/netlink/netns`, `cilium/ebpf`.
- CRIU/checkpointing: `checkpoint-restore/go-criu/v7` + `protobuf`.
- System integration/logging/CLI: `coreos/go-systemd`, `godbus/dbus`, `logrus`, `urfave/cli/v3`.
- Hardening/path safety: `cyphar/go-pathrs`, `cyphar/filepath-securejoin`.
- Platform portability: both `golang.org/x/sys/unix` and `golang.org/x/sys/windows` are vendored (cross-platform source presence, even if runtime is Linux-centric).

**Integration role in repo**
- Acts as the lockfile-equivalent for vendored mode in this subtree.
- Enables deterministic dependency resolution for builds/tests in environments without network access.
- Also serves as a quick architecture map of `runc`’s external coupling (kernel APIs, cgroups, LSMs, checkpointing, networking).

**Risks**
- Drift risk: manual edits or stale vendor state can desync from `go.mod`/`go.sum`.
- Security risk: pinned versions may lag upstream fixes (important for seccomp/selinux/netlink/protobuf paths).
- Toolchain compatibility risk: some deps declare high Go baselines (`go 1.24`/`1.25`), which can constrain maintainers using older compilers.
- Large kernel-facing surface (ebpf/netlink/cgroups/seccomp) increases regression risk across kernel versions/distros.

**Study notes**
- For impact analysis, prioritize modules touching privilege boundaries: `seccomp`, `selinux`, `cgroups`, `netlink`, `capability`.
- Compare this manifest with `go.mod` and CI Go version to detect incompatibilities early.
- Track updates around CRIU/protobuf and kernel-integration libs, since they commonly carry compatibility/security churn.

