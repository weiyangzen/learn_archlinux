# Research: sources/virtualization-containers/podman/RELEASE_NOTES.md

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/podman/RELEASE_NOTES.md`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/podman/RELEASE_NOTES.md/chunk-238273a36f37-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/podman/RELEASE_NOTES.md/chunk-238273a36f37-00002-of-00003_research.md` |
| 3 | 524288-565300 | `Docs/researches/chunks/sources/virtualization-containers/podman/RELEASE_NOTES.md/chunk-238273a36f37-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-238273a36f37-00001-of-00003`

## `sources/virtualization-containers/podman/RELEASE_NOTES.md` (chunk 1/3, bytes 0-262144)

### Purpose
This file is the historical change log for Podman releases (here: **5.6.0 down to part of 4.0.0**).  
It documents feature additions, breaking changes, bug fixes, API changes, security fixes (CVEs), and dependency bumps.

### Important symbols and configuration surfaces
- Core command families repeatedly expanded:
  - `podman machine *` (providers, init/start/list/cp/reset behavior)
  - `podman kube play/generate` (K8s compatibility, annotations, probes, volumes, userns, resource controls)
  - `podman artifact *` (OCI artifacts lifecycle + later stabilization)
  - `podman update`, `podman build/buildx`, `podman volume *`, `podman secret *`, `podman network *`
  - Quadlet lifecycle and unit-generation commands/keys (`.container`, `.pod`, `.image`, `.build`, `.network`, `.kube`)
- High-impact config keys/files/env:
  - `containers.conf` fields (network backend, defaults, logging, proxy, machine provider, `base_hosts_file`, etc.)
  - `policy.json` requirement for machine image pulls (v5 transition)
  - env vars like `CONTAINER_HOST`, `DOCKER_HOST`, proxy vars, `PODMAN_IGNORE_CGROUPSV1_WARNING`
- API surfaces:
  - Frequent Docker-compat (`Compat`) behavior alignment
  - New Libpod/Compat endpoints (notably artifacts endpoints in 5.6.0)
  - Response-shape/status-code compatibility fixes across versions

### Dependencies and ecosystem touchpoints
- Frequent coordinated bumps:
  - Buildah
  - `containers/common`
  - `containers/storage`
  - `containers/image`
- Runtime/networking ecosystem shifts:
  - Netavark vs CNI evolution
  - `pasta` becoming default rootless networking
  - VM/provider transitions (QEMU/AppleHV/libkrun/WSL/Hyper-V)
  - Go version floor increases (notably Go 1.22+, then 1.23+ in later releases)

### Integration role
This release-note stream is effectively a compatibility map for:
- CLI behavior changes
- Remote client vs local feature parity
- API contract drift for Docker-compatible consumers
- Systemd/Quadlet operational patterns
- OS/provider-specific behaviors (Linux/macOS/Windows/FreeBSD)

### Risks and migration watchpoints
- Multiple **breaking-change clusters**:
  - Podman 5 machine backend rewrite and VM recreation requirements
  - BoltDB deprecation path toward SQLite-only operation
  - network backend defaults/deprecations (CNI gating, `pasta` implications)
  - changed parsing semantics for multi-value CLI flags
- Security-sensitive areas:
  - recurring CVE fixes around build/mount/image paths and machine image transport
- Operational risk:
  - remote/local behavior differences by release
  - Quadlet parser/merge semantics changed repeatedly (drop-ins, comments, dependency mapping)
  - machine provider defaults and Rosetta enablement toggles can alter developer workflows

### Study notes
- Treat this file as authoritative for **version-gated behavior** when debugging regressions.
- Build a per-version checklist for:
  - DB backend (BoltDB/SQLite), network backend, machine provider, Quadlet key support.
- Since this chunk ends mid-entry (`4.0.0` bugfix list truncates), complete analysis requires chunks 2/3 and 3/3 before drawing final compatibility conclusions.

### Chunk 2: `chunk-238273a36f37-00002-of-00003`

### `sources/virtualization-containers/podman/RELEASE_NOTES.md` (chunk `00002-of-00003`)

**Purpose (from this chunk)**
- Historical changelog slice covering many Podman releases (roughly `3.4.x` back through `1.2.0`), with sections for `Security`, `Features`, `Changes`, `Bugfixes`, `API`, and `Misc`.
- Primary value is operational: tracks behavior changes, compatibility shifts, and security fixes over time.

**Important symbols / configuration knobs**
- Core commands repeatedly changed: `podman run/create`, `play kube`, `generate kube`, `generate systemd`, `network connect/disconnect/reload`, `stats`, `cp`, `build`, `machine`, `auto-update`, `secret`, `volume`, `manifest`.
- Config files and env vars: `containers.conf`, `libpod.conf` (older), `storage.conf`, `registries.conf`, `PODMAN_USERNS`, `TMPDIR`, `XDG_RUNTIME_DIR`.
- Runtime/network controls: `--userns`, `--cgroups`, `--network` (incl. `slirp4netns`, CNI), `--security-opt`, `--log-driver`, `--systemd`, `--pull`, `--mount`, `--volume`, `--publish`.
- API signals: multiple compat/libpod endpoint fixes; explicit API version bumps (e.g., remote API v4.0.0, Libpod v3.0.0), plus Docker-compat alignment work.

**Dependencies and external components referenced**
- Frequent vendor/library bumps: `Buildah`, `containers/image`, `containers/storage`, `containers/common`, `containers/psgo`.
- Runtime/network stack dependencies: `conmon`, OCI runtimes (`crun`, `runc`, Kata), `slirp4netns`, `rootlesskit`, CNI plugins (`dnsname`), `gvproxy`, systemd/dbus/journald.
- Platform-specific surfaces: Linux rootless/rootful behavior, macOS and Windows remote/client + `podman machine`.

**Integration role**
- Acts as the contract history between Podman CLI, REST API, runtime stack, and ecosystem compatibility (especially Docker compatibility and Kubernetes YAML interoperability).
- Useful for deciding minimum supported versions, diagnosing regressions, and planning migrations for remote API clients and automation scripts.

**Risks / migration watchouts in this slice**
- Many semantic changes in defaults and behavior (e.g., logging defaults, namespace/network behavior, `podman machine` behavior, `--storage-opt` semantics).
- Numerous deprecations/removals (`varlink` deprecation/removal, deprecated flags, alias behavior changes).
- Security-critical entries (multiple CVEs) mean older versions may be unsafe even if functionally “working”.
- API compatibility can break silently if client/server versions diverge; changelog shows many Docker-compat bugfixes and response-shape corrections.
- Rootless networking/cgroup behavior changed repeatedly; automation relying on edge behavior is high risk.

**Study notes**
- Read by themes instead of release order: `rootless`, `network/CNI/slirp4netns`, `kube import/export`, `systemd integration`, `remote API compatibility`.
- Build a migration matrix keyed by:
  1. CLI flags relied upon,
  2. API endpoints used,
  3. runtime/network backend (`crun/runc`, CNI/slirp4netns),
  4. host OS (Linux/macOS/Windows).
- This chunk starts mid-line (`xed a bug...`), so the preceding release header/context is outside this partial view.

### Chunk 3: `chunk-238273a36f37-00003-of-00003`

## File: `sources/virtualization-containers/podman/RELEASE_NOTES.md` (chunk `00003/00003`)

### Purpose
This chunk is a historical changelog segment documenting Podman evolution from roughly `1.1.x` back through `0.8.x`, with per-release `Features`, `Bugfixes`, `Misc`, and occasional `Compatibility` notes. It is primarily operational knowledge for behavior changes across versions.

### Important symbols / configuration surfaces
- Core CLI surface expansion:
  - New/extended commands: `podman system *`, `podman cp`, `podman play kube`, `podman generate kube`, `podman volume *`, checkpoint/restore flows, rootless pod support.
  - Frequent flag semantics changes: `--latest`, `--all`, `--format`, `--password-stdin`, `--all-tags`, `--max-workers`, `--timeout/--time`, `--dns=none`, `--no-hosts`, `--network-cmd-path`, `--rm` + `--detach` compatibility.
- Key config files/options:
  - `libpod.conf`, `storage.conf`, `mounts.conf`, `hooks_dir`, rootless config under `~/.config/containers/`.
  - UID/GID mapping (`/etc/subuid`, `/etc/subgid`) and single-UID/GID rootless support.
- Runtime/network/storage pivots:
  - Rootless networking (`slirp4netns`), CNI behavior, firewall/iptable handling.
  - OCI runtime interactions (`runc`, gVisor, Kata), checkpoint/restore requiring proper `criu`.
  - Locking/state migrations (`podman system renumber`), container state sync (`podman ps --sync`).

### Dependencies and external components called out
- Build stack/library bumps: Buildah (multiple versions), `containers/image`, `containers/storage`, `psgo`.
- Runtime/tooling dependencies: `slirp4netns`, `newuidmap`/`newgidmap`, `criu`, systemd/cgroup drivers, SELinux/AppArmor, firewall subsystems.
- Remote integration direction: Varlink remote client support increments for pod/image/container subcommands.

### Integration role in the codebase/research run
- Serves as versioned behavioral reference for:
  - CLI compatibility with Docker semantics.
  - Rootless/container networking/storage edge cases.
  - Deprecated/hidden commands and alias churn.
- Useful for mapping when specific behaviors appeared/fixed (especially regressions around exit codes, parsing, mounts, SELinux labels, namespace sharing, and pod networking).

### Risks / gotchas highlighted by this chunk
- Strong version sensitivity:
  - Same command/flag may differ materially by release.
  - Some releases require post-upgrade actions (`system renumber`, firewall restart recommendations).
- Compatibility breaks/migrations:
  - Path/default changes in rootless mode can orphan perceived state.
  - Encoding/library transitions can affect older container metadata compatibility.
- Operational footguns:
  - Historical bugs include wrong exit codes, silent parse failures, segfaults, incorrect mount/label handling, and rootless networking failures.

### Study notes
- Dominant themes over these releases:
  - Rapid CLI parity work vs Docker.
  - Heavy stabilization of rootless mode.
  - Progressive pod/Kubernetes workflow support (`play kube`, `generate kube`).
  - Ongoing convergence of storage/network/runtime correctness under varied host constraints.
- For downstream analysis, treat this file as a timeline index: correlate issue IDs and release versions before inferring current Podman behavior.
