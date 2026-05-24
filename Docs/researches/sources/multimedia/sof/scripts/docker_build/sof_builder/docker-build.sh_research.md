# Research: sources/multimedia/sof/scripts/docker_build/sof_builder/docker-build.sh

Source group: `group-025705-e59c6753b439`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/multimedia/sof/scripts/docker_build/sof_builder/Dockerfile](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/scripts/docker_build/sof_builder/Dockerfile)

- **Purpose**: Builds a reproducible Ubuntu 22.04 container image for Sound Open Firmware (SOF) development, including toolchains and runtime dependencies needed to compile firmware across multiple Xtensa targets.
- **Important symbols/configuration**:
  - `ARG UID=1999`: container user ID (overridden at build time by host UID via wrapper script).
  - `ARG host_http_proxy`, `ARG host_https_proxy` + `ENV http_proxy/https_proxy`: proxy passthrough for network-restricted environments.
  - `ARG CLONE_DEFAULTS="--depth 5"`: shallow git clones for faster image builds.
  - Creates `sof` user with passwordless sudo; sets `HOME=/home/sof`.
  - Builds ToT `alsa-lib` and `alsa-utils` from `thesofproject` repos; `alsa-lib` uses `--libdir=/usr/lib/x86_64-linux-gnu/` to avoid Ubuntu library path mismatch.
  - Builds cross-compilers from `xtensa-overlay` + `crosstool-ng` branches `sof-gcc10.2` / `sof-gcc10x`.
  - Xtensa arch loop: `byt hsw apl cnl imx imx8m imx8ulp rn rmb vangogh mt8186 mt8195 mt8188`.
  - `gl_cv_func_getcwd_path_max=yes ./ct-ng build`: workaround for path recursion issue in configure.
  - Exports many `PATH` entries for produced toolchains, including `xtensa-mt8196-elf` (even though mt8196 is not built in loops shown).
  - Builds/installs `newlib-xtensa` for the same arch loop into `/home/sof/work/xtensa-root`.
  - Logs recent git commits to `$SOF_WORK/sof_docker_hash.txt`, then deletes source repos to shrink final image.
- **Dependencies**:
  - System packages: gcc/build tools, autotools, cmake, ninja, python3, pyelftools, ncurses/ssl/glib dev libs, etc.
  - External git repos: `alsa-lib`, `alsa-utils`, `xtensa-overlay`, `crosstool-ng`, `newlib-xtensa`.
  - Assumes outbound network access and working git remotes/branches.
- **Integration role**:
  - Core build environment for SOF developers/CI-like local workflows.
  - Pairs with runtime volume mount (`/home/sof/work/sof.git`) so host source tree is built inside prepared toolchain image.
- **Risks / fragility**:
  - Floating repo heads + shallow clones hurt reproducibility over time.
  - Passwordless sudo and hardcoded password are unsafe outside trusted local use.
  - `REPOS` loop has known whitespace bug (`FIXME` in file).
  - Long build time and high image size due to full cross-toolchain matrix.
  - PATH includes `xtensa-mt8196-elf` without corresponding build in visible loops, potential stale/unused entry.
- **Study notes**:
  - Understand this Dockerfile as staged bootstrap: host tools → ALSA user-space tooling → cross GCC toolchains → newlib → cleanup/hash audit.
  - If debugging firmware build issues, first verify the `ct-ng` config files and the arch loop alignment with expected platforms.

## FILE: [sources/multimedia/sof/scripts/docker_build/sof_builder/docker-build.sh](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/scripts/docker_build/sof_builder/docker-build.sh)

- **Purpose**: Thin convenience wrapper around `docker build` for the SOF builder image.
- **Important symbols/configuration**:
  - Passes `UID=$(id -u)` so container `sof` user matches host UID.
  - Forwards `http_proxy` and `https_proxy` environment variables into Docker build args.
  - Tags image as `sof`.
- **Dependencies**:
  - `bash`, `docker` CLI/daemon.
  - Expects Dockerfile in current directory (`-t sof .`).
- **Integration role**:
  - Standard entrypoint script for developers to build the image consistently without remembering full CLI flags.
- **Risks / fragility**:
  - No `set -euo pipefail`; failures may be less explicit in more complex future edits.
  - Depends on caller’s current working directory being the Dockerfile directory.
  - Proxy args may be empty or incorrect if host env vars are unset/misconfigured.
- **Study notes**:
  - Script intentionally minimal; behavior is almost entirely controlled by Dockerfile build args and current shell environment.

