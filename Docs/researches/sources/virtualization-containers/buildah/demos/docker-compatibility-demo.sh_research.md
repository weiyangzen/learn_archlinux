# Research: sources/virtualization-containers/buildah/demos/docker-compatibility-demo.sh

Source group: `group-027252-41b41ec7c914`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/demos/README.md`

- **Purpose**: Entry-point documentation for Buildah demo scripts; explains demo goals (tutorial automation + presentation use), prerequisites, and per-script variable customization.
- **Important symbols/config**:
  - Prereqs: `buildah`, `podman`, optional `docker`.
  - Per-demo tunables: `demoimg`, `quayuser`, `myname`, `distro`/`distrorelease`, `pkgmgr`.
  - Registry auth path: `buildah login quay.io` (rootful/rootless variants).
- **Dependencies**: Fedora/RHEL-style package managers (`yum`/`dnf`), Quay.io for push steps, Docker daemon for compatibility demos.
- **Integration role**: Human-facing coordination layer for the shell demos in the same folder.
- **Risks**:
  - Config examples use old distro releases (e.g., `30`), likely stale.
  - Minor naming inconsistency: section title says `docker-bud-demo.sh` while link target is `buildah-bud-demo.sh`.
  - Assumes systemd/docker service management exists.
- **Study notes**:
  - Read this first, then map each variable block to the corresponding script top-of-file defaults.
  - Treat push steps as optional if registry auth is unavailable.

---

### `sources/virtualization-containers/buildah/demos/buildah-bud-demo.sh`

- **Purpose**: Demonstrates Buildah `bud` (Dockerfile-based build), then validates runtime with Podman and Docker daemon image handoff.
- **Important symbols/config**:
  - User-editable vars: `demoimg`, `quayuser`, `myname`, `distro`, `distrorelease`, `pkgmgr`.
  - Generates inline `Dockerfile` using Fedora base + nginx setup.
  - Core commands: `buildah bud`, `buildah images`, `buildah inspect`, `podman push ... docker-daemon:...`, `docker run`.
- **Dependencies**: `buildah`, `podman`, `docker`, `systemctl`, `curl`, `tput`.
- **Integration role**: Bridges OCI-native Buildah/Podman workflow with Docker daemon compatibility in one scripted walkthrough.
- **Risks**:
  - Host port `80` hard-coded; conflicts likely.
  - Cleanup inconsistency: `docker rmi $demoimg` may not match tagged name `$quayuser/$demoimg`.
  - Interactive `read -p` makes it non-automation-friendly.
  - Requires root/systemd privileges for `systemctl restart/stop docker`.
- **Study notes**:
  - Good reference for `podman push` into Docker daemon transport.
  - Inline Dockerfile creation pattern can be reused for disposable demos/tests.

---

### `sources/virtualization-containers/buildah/demos/buildah-scratch-demo.sh`

- **Purpose**: Shows building an image from `scratch`, manually populating rootfs, setting entrypoint/metadata, and pushing to Quay.
- **Important symbols/config**:
  - `is_rootless()` + `exec buildah unshare $0` to handle rootless userspace.
  - Vars: `demoimg`, `quayuser`, `myname`, `distrorelease`, `pkgmgr`.
  - Key flow: `buildah from scratch` → `mount` → package install into `--installroot` → `buildah copy/run/config` → `commit` → `podman run` → `buildah push`.
- **Dependencies**: `buildah`, `podman`, `dnf` or `yum`, `tput`, Quay credentials for final push.
- **Integration role**: Lowest-level demo in the set; teaches filesystem-first image construction rather than Dockerfile flow.
- **Risks**:
  - `yum` branch appears buggy (`---use-host-config` typo, trailing `y` instead of `-y`).
  - Rootless re-exec is required; environments without user namespaces may fail.
  - Interactive prompts and hard-coded release can break unattended runs.
- **Study notes**:
  - Strong example for understanding Buildah object lifecycle (`container` vs `image`).
  - Compare with `bud` demo to understand manual vs Dockerfile-driven builds.

---

### `sources/virtualization-containers/buildah/demos/buildah_multi_stage.sh`

- **Purpose**: Demonstrates multi-stage image construction in two ways: Dockerfile multi-stage via `buildah bud`, and manual stage-by-stage Buildah container assembly.
- **Important symbols/config**:
  - Rootless guard uses `buildah unshare`.
  - Creates `Dockerfile.multi` (Go builder + Alpine runtime), fetches `app.go`, builds image `multifromfile:latest`.
  - Manual path uses `buildah from/mount/run/config/commit` to produce `multifrombuildah:latest`.
- **Dependencies**: `buildah`, `podman`, `curl`, network access (GitHub + base images), `tput`.
- **Integration role**: Advanced educational script showing equivalence between declarative multi-stage Dockerfile and imperative Buildah workflow.
- **Risks**:
  - Uses very old Go image (`golang:1.7.3`), likely unsuitable today.
  - Commented source URL typo (`mutli-stage`), though only comment-level.
  - `cp app.go $buildmnt/go` likely mismatches Dockerfile’s original expected path (`/go/src/...`), potentially brittle.
  - Aggressive cleanup (`buildah rmi -a -f`) can remove unrelated local images.
- **Study notes**:
  - Useful for teaching artifact handoff between build/runtime stages.
  - Review mount path assumptions carefully if adapting script.

---

### `sources/virtualization-containers/buildah/demos/docker-compatibility-demo.sh`

- **Purpose**: Builds nginx image directly with Buildah container primitives, validates in Podman, then transfers to Docker daemon and runs with Docker.
- **Important symbols/config**:
  - User vars: `demoimg`, `quayuser`, `myname`, `distro`, `distrorelease`, `pkgmgr`.
  - Build pipeline: `buildah from` → `buildah run` (update/install) → nginx config edits → `buildah config` metadata → `commit`.
  - Compatibility step: `podman push ... docker-daemon:$quayuser/dockercompatibilitydemo:latest`.
- **Dependencies**: `buildah`, `podman`, `docker`, `systemctl`, `curl`, `tput`.
- **Integration role**: Companion to `buildah-bud-demo.sh`; demonstrates non-Dockerfile Buildah flow plus Docker interoperability.
- **Risks**:
  - Potential command bug: `buildah run $newcontainer -- ${pkgmgr} -y update && ${pkgmgr} -y clean all` runs cleanup on host, not inside container.
  - Port `80` binding and Docker service control require privileges and may clash.
  - Image/tag cleanup mismatch similar to other demo (`docker rmi $demoimg` vs namespaced tag).
  - Interactive prompts block CI usage.
- **Study notes**:
  - Good script to study `buildah config` metadata/entrypoint/port settings.
  - Validate shell operator placement (`&&`) when adapting `buildah run` commands.

