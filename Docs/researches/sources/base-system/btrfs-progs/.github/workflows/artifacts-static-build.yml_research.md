# Research: sources/base-system/btrfs-progs/.github/workflows/artifacts-static-build.yml

## Purpose
Build and publish static `btrfs` binaries for x86_64 and ARM64 on pushes to `master`, with checksums as artifacts.

## Important Symbols/Config
- Workflow name: `Static binaries`.
- Trigger: `push` on `master` only.
- Matrix: `os: ["", "-arm"]` mapped to `ubuntu-24.04` and `ubuntu-24.04-arm`.
- Build flags:
- `EXTRA_CFLAGS='-march=x86-64'` for non-arm matrix item.
- `EXTRA_CFLAGS='-march=armv8-a'` for arm matrix item.
- Targets: `static`, `btrfs.box.static`.
- Post-processing: `strip`, `sha256sum`.
- Artifact naming includes matrix suffix; one artifact name has no space before `}}` in `btrfs.box.static${{ matrix.os}}.sha256`.

## Dependencies
- Actions: `actions/checkout@v6`, `actions/upload-artifact@v7`.
- APT packages: compiler/toolchain and btrfs libs (`liblzo2-dev`, `libzstd-dev`, `libblkid-dev`, `libext2fs-dev`, `libudev-dev`, etc.).
- Project scripts: `./autogen.sh`, `./configure`.

## Integration Role
Supplies portable static binaries and hash files as CI outputs for downstream manual testing, packaging, or release preparation.

## Risks
- Static linking and `-march` choices impact compatibility across older CPUs/distros.
- No runtime test execution here; only build integrity is validated.
- Artifact naming typo/format inconsistency can complicate scripted consumption.

## Study Notes
- This workflow is release-oriented artifact production, not full CI validation.
- It complements broader test workflows by focusing on deliverable binaries.
