# Research: sources/virtualization-containers/moby/contrib/dockerd-rootless-setuptool.sh

Source group: `group-032372-c76eba6cf16c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/contrib/README.md`
- **Purpose:** Defines `contrib/` as a non-core area for helper scripts/images; explicitly warns content may be stale versus main Moby code.
- **Important symbols/config:** No code symbols; policy signal is the “out of date” caveat.
- **Dependencies:** None.
- **Integration role:** Sets maintenance expectations for everything under `contrib/` (best-effort tooling, not product-critical path).
- **Risks:** Users may over-trust scripts as production-grade despite explicit lower maintenance.
- **Study notes:** Treat all `contrib` scripts as reference utilities; verify behavior against current Docker/kernel/runtime docs before operational use.

## `sources/virtualization-containers/moby/contrib/check-config.sh`
- **Purpose:** Host readiness validator for Docker: checks kernel config flags, cgroup setup, sysctls, devices/commands, storage/network driver prerequisites, and exits non-zero on critical gaps.
- **Important symbols/config:**  
  - `CONFIG` + `possibleConfigs` kernel config discovery.  
  - `EXITCODE` accumulates failures; storage checks use temporary reset logic (`STORAGE` gate).  
  - Feature probes: `is_set*`, `check_flags`, `check_sysctl`, `check_device`, `check_command`.  
  - Kernel-version gating via `kernelMajor/kernelMinor` for legacy flags (`NF_NAT_IPV4`, `MEMCG_SWAP_ENABLED`, etc.).
- **Dependencies:** `zgrep`/`zcat`, `grep`, `sed`, `stat`, `sysctl`, `/proc/*`, `/sys/*`; optional distro tools (`apt-get`, `yum`) only for hints.
- **Integration role:** Pre-flight diagnostic often used before daemon install/debug on Linux hosts; maps low-level kernel state to Docker feature viability.
- **Risks:**  
  - Shell regex in `is_set` (`[y|m]`) is permissive-style matching, not strict alternation.  
  - Strong Linux layout assumptions (`/proc`, `/sys`, specific cgroup mount semantics).  
  - Some checks are explicitly cgroup v1-specific and may age.
- **Study notes:** Good reference for Docker’s kernel capability matrix and historical compatibility branches across kernel releases.

## `sources/virtualization-containers/moby/contrib/dockerd-rootless-setuptool.sh`
- **Purpose:** CLI installer/checker/uninstaller for rootless Docker (`dockerd-rootless.sh`), including prerequisite validation and user-level systemd unit management.
- **Important symbols/config:**  
  - Commands: `check`, `install`, `uninstall`, `nsenter`.  
  - Flags: `--force`, `--skip-iptables`.  
  - Key vars: `SYSTEMD_UNIT=docker.service`, `CLI_CONTEXT=rootless`, `DOCKERD_ROOTLESS_SH_FLAGS` (e.g., `--iptables=false`).  
  - `init()` centralizes OS/user/env/dependency/subuid-subgid/sysctl checks and emits remediation script.
- **Dependencies:** `systemctl --user`, `journalctl`, `rootlesskit`, `docker` CLI, `newuidmap/newgidmap`, `iptables`, `modprobe`, `getopt`, `getsubids`/`/etc/subuid|subgid`.
- **Integration role:** Orchestrates rootless bootstrap workflow around `dockerd-rootless.sh`; writes `~/.config/systemd/user/docker.service`; creates and switches Docker CLI context.
- **Risks:**  
  - Environment-sensitive (`XDG_RUNTIME_DIR`, user session type, lingering).  
  - May fail on distro-specific policy constraints (SELinux/xtables lock, userns restrictions).  
  - `--force` can bypass meaningful safety checks.
- **Study notes:** Primary operational entrypoint for rootless install UX; useful for understanding hard requirements vs optional tuning guidance.

## `sources/virtualization-containers/moby/contrib/dockerd-rootless.sh`
- **Purpose:** Launch wrapper that re-execs itself inside RootlessKit namespaces and then starts `dockerd` rootlessly with selected network/port drivers.
- **Important symbols/config:**  
  - Env-driven behavior: `DOCKERD_ROOTLESS_ROOTLESSKIT_*` family (state dir, net driver, MTU, port driver, loopback policy, detach-netns).  
  - Parent/child split via `_DOCKERD_ROOTLESS_CHILD`.  
  - Auto network-driver selection order: `slirp4netns` (v0.4+), `pasta`, `vpnkit`, fallback `gvisor-tap-vsock`.  
  - Child setup: remove `/run/*` symlinks, optional SELinux relabel, `nsenter` sysctl forwarding toggles, then `exec dockerd`.
- **Dependencies:** `rootlesskit` (or `docker-rootlesskit`), `nsenter`, `sysctl`, `mount`, `realpath`, optional `selinuxenabled/chcon`, and user namespace prerequisites configured externally.
- **Integration role:** Runtime backbone for rootless mode; consumed by setup tool and systemd unit to actually start daemon in unprivileged namespaces.
- **Risks:**  
  - Many host-kernel and userspace assumptions; fragile if namespace/network helpers are missing or old.  
  - `set -x` leaks command traces (potentially noisy/sensitive in logs).  
  - Behavior differs with detach-netns and driver choices, affecting compatibility/perf.
- **Study notes:** Central file for rootless networking/storage namespace mechanics and compatibility fallbacks.

## `sources/virtualization-containers/moby/contrib/dockerize-disk.sh`
- **Purpose:** Converts a VM disk image into a Docker image by mounting the disk, diffing against optional base image layers, creating a new layer tar, and `docker load`ing it.
- **Important symbols/config:**  
  - Inputs: `image-name[:tag] disk-image-file [base-image]`.  
  - Uses fixed `block_device=/dev/nbd0`; temp workspace with `cleanup` trap.  
  - AUFS union mount combines `diff` + optional unpacked base layers (`ro+wh`).  
  - Constructs legacy image metadata (`VERSION`, `json`, `repositories`) then pipes tar to `docker load`.
- **Dependencies:** `qemu-nbd`, `modprobe nbd`, `mount`, `aufs`, `docker`, `tar`, `diff`, root privileges/capabilities.
- **Integration role:** Migration/interop utility for turning cloud/VM disk artifacts into Docker images.
- **Risks:**  
  - Assumes partition `-P 1`; breaks for multi/alt partition layouts.  
  - Hardcoded `/dev/nbd0` can conflict with concurrent usage.  
  - Uses older Docker image metadata format (`docker_version 1.4.1`) and AUFS-specific flow; portability is limited.
- **Study notes:** Historically interesting for image-format internals; likely unsuitable as-is on modern hosts without AUFS or with stricter image-spec expectations.

## `sources/virtualization-containers/moby/contrib/download-frozen-image-v2.sh`
- **Purpose:** CI-oriented script to fetch image manifests/blobs directly from Docker Hub registry API and assemble a local `docker load`-compatible image tar directory.
- **Important symbols/config:**  
  - Registry/auth endpoints: `registry-1.docker.io`, `auth.docker.io`.  
  - Core funcs: `fetch_blob`, `handle_single_manifest_v2`, `get_target_arch`, `get_target_variant`.  
  - Supports schema v2 + OCI manifests/indexes; partial support path for schema v1 with warning.  
  - Multi-arch selection via `TARGETARCH`/`TARGETVARIANT` (or host inference).
- **Dependencies:** `bash`, `curl`, `jq`, `sha256sum`, `tar`; network access to Docker Hub token + blob endpoints.
- **Integration role:** Produces deterministic/frozen image artifacts for CI/offline loading without invoking `docker pull`.
- **Risks:**  
  - Explicitly non-general-purpose; ergonomics/features intentionally constrained.  
  - Assumes Docker Hub APIs/media types and can fail on unexpected manifest/layer media types.  
  - Resume behavior is limited (`curl -C` note/workaround), making large downloads brittle.
- **Study notes:** Strong learning reference for registry pull flow, manifest negotiation, and conversion to legacy `repositories`/`manifest.json` formats.

## `sources/virtualization-containers/moby/contrib/nuke-graph-directory.sh`
- **Purpose:** Safer destroyer for old Docker graph dirs (e.g., `/var/lib/docker`) than naive `rm -rf`; unmounts nested mounts and deletes btrfs subvolumes first.
- **Important symbols/config:**  
  - Requires root; resolves canonical path via `readlink -f`.  
  - 10-second safety pause before destructive actions.  
  - `dir_in_dir` guard for mount/subpath checks from `/proc/self/mountinfo`.  
  - Optional btrfs cleanup detects subvolumes by inode `256`, deletes deepest first.
- **Dependencies:** `awk`, `readlink`, `umount`, `find`, `stat`, optional `btrfs`, `bash` with `dotglob`.
- **Integration role:** Cleanup/reset utility for damaged or legacy Docker state directories.
- **Risks:**  
  - Highly destructive by design; wrong `dir` value can cause severe data loss.  
  - Mount parsing and forced unmount behavior may vary across environments.  
  - Btrfs detection heuristic may miss edge layouts.
- **Study notes:** Good pattern for teardown ordering: unmount first, remove subvolumes second, then filesystem deletion.

