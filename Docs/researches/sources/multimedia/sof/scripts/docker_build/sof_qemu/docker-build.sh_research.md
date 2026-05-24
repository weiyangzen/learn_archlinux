# Research: sources/multimedia/sof/scripts/docker_build/sof_qemu/docker-build.sh

Source group: `group-025706-6c7fe11918d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/scripts/docker_build/sof_qemu/Dockerfile`

**Purpose**
- Builds a Ubuntu 20.04-based container image that compiles and hosts SOF’s Xtensa-targeted QEMU (`xtensa-softmmu`) for use from the SOF repo workflow.

**Important symbols / configuration**
- `FROM ubuntu:20.04`: fixed base distro/version.
- `ARG UID=1000`: host user ID mapping for container user `sof`.
- `ARG host_http_proxy`, `ARG host_https_proxy` + `ENV http_proxy/https_proxy`: forwards host proxy settings into build.
- `ARG DEBIAN_FRONTEND=noninteractive`: suppresses interactive apt prompts.
- Toolchain deps installed via `apt-get` (build tools, git, flex/bison, glib/pixman dev, etc.).
- User setup: creates `sof` user, sets password (`sof:test0000`), grants `sudo`.
- Source config:
  - `ARG GITHUB_SOF=https://github.com/thesofproject`
  - `ARG SOF_REPO=$GITHUB_SOF/qemu.git`
  - `ARG CLONE_DEFAULTS="--depth 5"`
  - clones branch `sof-v4.2`
- QEMU build config:
  - rewrites `.gitmodules` URLs from `git://` to `https://github.com/qemu`
  - `./configure --target-list=xtensa-softmmu --enable-coroutine-pool`
  - `make`
- `WORKDIR /home/sof/qemu/`

**Dependencies**
- Docker build environment.
- Ubuntu apt repositories (network access).
- GitHub availability for `thesofproject/qemu.git` and submodules.
- Compiler/build stack from installed packages.

**Integration role**
- Foundation image for SOF script-driven QEMU runs (referenced by comments and paired `docker-build.sh`).
- Prepares mount point `/home/sof/sof.git` for host SOF tree bind-mount usage.

**Risks**
- Hardcoded password in image (`sof:test0000`) is insecure if reused outside local/dev contexts.
- Base image and QEMU branch are pinned to older versions (`ubuntu:20.04`, `sof-v4.2`) with potential security/compatibility drift.
- `python` package naming may break on newer repos where Python 2 packages are removed.
- No apt cache cleanup; larger image size.
- Build assumes network/proxy correctness and submodule URL rewrite sufficiency.

**Study notes**
- The image compiles QEMU from source inside the container rather than installing distro packages, likely to ensure SOF-specific branch/features.
- Proxy ARG→ENV wiring is build-time convenience for restricted networks.
- `.gitmodules` rewrite indicates historical reliability issues with `git://` in some environments.

---

## `sources/multimedia/sof/scripts/docker_build/sof_qemu/docker-build.sh`

**Purpose**
- Convenience wrapper to build the `sofqemu` image with host-specific UID and proxy arguments.

**Important symbols / configuration**
- `docker build ... -t sofqemu .`
- `--build-arg UID=$(id -u)`: aligns container `sof` UID with invoking host user.
- `--build-arg host_http_proxy="$http_proxy"` and `host_https_proxy="$https_proxy"`: passes current shell proxy env values into Docker build args.

**Dependencies**
- `bash`, `docker`, and accessible Docker daemon.
- Host env vars `http_proxy`/`https_proxy` (optional but expected in proxied networks).

**Integration role**
- Primary entrypoint for developers to build the QEMU image from this directory, matching Dockerfile ARG contract.

**Risks**
- No validation/error handling for missing Docker daemon, failed build, or unset proxies.
- Depends on lowercase proxy variable names specifically; uppercase variants (`HTTP_PROXY`) are not referenced.

**Study notes**
- Script is intentionally minimal; behavior is entirely delegated to Dockerfile logic.
- UID forwarding is key for avoiding permission mismatches when mounting host directories into container runs.

