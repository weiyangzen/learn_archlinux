# Research: sources/multimedia/sof/scripts/docker_build/zephyr_lite/Dockerfile

Source group: `group-025707-055e46448621`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/scripts/docker_build/zephyr_lite/Dockerfile`

**Purpose**
- Builds a smaller Zephyr-capable container for SOF workflows by starting from `zephyr-build`, pruning unused SDK toolchains, then copying only selected filesystem trees into a fresh `ubuntu:24.04` image.

**Important symbols / configuration**
- Multi-stage images:
  - `FROM ghcr.io/zephyrproject-rtos/zephyr-build:v0.29.0 as base`
  - `FROM ubuntu:24.04 as zephyr-lite`
- Aggressive pruning in `base`:
  - Deletes `/opt/fvps` and many architecture toolchains under `/opt/toolchains/zephyr-sdk-1.0.0/gnu`.
- Cross-stage copies:
  - `COPY --from=base /opt /opt`
  - `COPY --from=base /usr /usr`
  - `COPY --from=base /home /home`
  - `COPY --from=base /etc/ssl /etc/ssl`
- Runtime user model:
  - Creates `user`, adds to `dialout,sudo`, fixes ownership for `/home/user` and `/opt/python`.
- Python/tooling:
  - Uses `/opt/python/venv/bin/pip` to install `cmake>=3.21` and `jsonschema`.
- Zephyr env:
  - `PATH=/opt/python/venv/bin/:$PATH`
  - `ZEPHYR_SDK_INSTALL_DIR=/opt/toolchains/zephyr-sdk-1.0.0`
  - `ZSDK_VERSION=1.0.0`
  - `ZEPHYR_TOOLCHAIN_VARIANT=zephyr`

**Dependencies**
- External images: Zephyr project build image and Ubuntu 24.04.
- Assumed inherited layout from `zephyr-build`: `/opt/python/venv`, SDK at `/opt/toolchains/zephyr-sdk-1.0.0`, usable binaries/libs under `/usr`.
- Python packages from PyPI (`cmake`, `jsonschema`).

**Integration role**
- Provides a reproducible build/runtime container for Zephyr-related SOF tasks with reduced footprint versus full `zephyr-build`.
- Encodes expected SDK/toolchain location and environment for downstream scripts/CI steps.

**Risks / fragility**
- Hard-coded SDK path/version (`1.0.0`) may break if base image layout changes.
- Copying full `/usr` and `/home` from another distro image into Ubuntu can create ABI/package drift and hard-to-debug runtime mismatches.
- Pruning with wildcard deletions is brittle if directory names change.
- Adding `sudo` in build container may be unnecessary attack surface depending on CI policy.
- `cmake>=3.21` is unpinned (non-reproducible over time).

**Study notes**
- Validate who consumes this image (CI job names/scripts) and whether they rely on removed toolchains.
- Check whether digest-pinning base images is required for reproducibility.
- Compare resulting image size and tool availability against full `zephyr-build` to ensure no hidden regressions.


