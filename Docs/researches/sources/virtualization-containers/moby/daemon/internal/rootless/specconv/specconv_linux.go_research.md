# Research: sources/virtualization-containers/moby/daemon/internal/rootless/specconv/specconv_linux.go

Source group: `group-032488-c6ae234af9bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/internal/rootless/specconv/specconv_linux.go`

**Purpose**
- Adapts OCI runtime specs for rootless execution constraints in Moby.
- Handles two modes:
  - `ToRootfulInRootless`: minimal compatibility patch for rootful-in-rootless dind.
  - `ToRootless`: full rootless conversion (cgroups trimming, namespace-related mount rewrites, OOM score adjustment, `/sys` handling with detached netns).

**Important symbols / configuration**
- `ToRootfulInRootless(spec *specs.Spec)`: raises `Process.OOMScoreAdj` to current daemon value when requested value is lower.
- `ToRootless(spec *specs.Spec, v2Controllers []string) error`: entrypoint for rootless conversion; delegates to `toRootless(...)`.
- `toRootless(...)` behavior pivots on `v2Controllers`:
  - Empty: removes all cgroup settings (`Linux.Resources=nil`, `Linux.CgroupsPath=""`).
  - Non-empty: selectively keeps only supported cgroup v2 controllers; always drops `Devices`, `HugepageLimits`, `Network`.
- `getCurrentOOMScoreAdj()`: reads `/proc/self/oom_score_adj`; logs warning and falls back to `0` on read/parse failure.
- Namespace detection:
  - `isHostNS(spec, nsType)` checks whether a namespace path resolves to the same inode link as `/proc/self/ns/*`.
  - Returns `true` if namespace type is absent in spec (interpreted as host/default behavior).
- Mount fixups:
  - `bindMountHostProcfs`: replaces `/proc` mount with bind+rbind and strips `/proc/*` from `Linux.ReadonlyPaths`.
  - `bindMountHostIPC`: bind-mount rewrites for `/dev/shm` and `/dev/mqueue`.
  - `removeSysfs`: removes `/sys*` mounts only when a `sysfs` mount type is present.

**Dependencies**
- Internal: `github.com/moby/moby/v2/daemon/internal/rootless` (`DetachedNetNS()` gate for `/sys` logic).
- External:
  - OCI spec types: `github.com/opencontainers/runtime-spec/specs-go`.
  - Logging: `github.com/containerd/log`.
  - Linux procfs/ns introspection via `os.ReadFile`, `os.Readlink`.

**Integration role**
- Sits on daemon-side spec mutation path before handing specs to rootless `runc`/runtime.
- Encodes compatibility workarounds for rootless + host namespace combinations (`--pid=host`, `--ipc=host`, `--net=host` with detached netns).
- Prevents daemon from requesting unsupported cgroup controls in constrained rootless environments.

**Risks / edge cases**
- Silent fallback to `OOMScoreAdj=0` if `/proc/self/oom_score_adj` read/parse fails may weaken intended protection.
- `isHostNS` assumes absence of a namespace entry means host-equivalent; correct for OCI defaults but can surprise readers.
- Namespace equality depends on `os.Readlink` string match; failure paths bubble as hard errors.
- `removeSysfs` only triggers if any mount has `Type=="sysfs"`; custom mount layouts may bypass expected cleanup.
- In-place mount/path rewrites can interact with user-provided custom mounts and readonly path policies.

**Study notes**
- Compare behavior against BuildKit/nerdctl rootless spec conversion references noted in comments.
- Validate how `v2Controllers` is populated upstream (especially systemd+cgroup v2 detection path).
- Check runtime expectations for `ReadonlyPaths` pruning when `/proc` is host-bound to ensure no security regressions.


