# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/centos/mkosi.conf

Source group: `group-008469-bbc6e9735bc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.conf.d/centos/mkosi.conf`

### Purpose
CentOS-specific `mkosi` override that defines how systemd’s base-system image build should behave when target distribution is CentOS.

### Important symbols / configuration
- `[Match] Distribution=centos`
  - Activates this fragment only for CentOS builds.
- `[Distribution]`
  - `Release=10`: pins CentOS major release used for image generation.
  - `Repositories=epel`: enables EPEL repo during package resolution.
- `[Build] Environment`
  - `SYSTEMD_REPART_OVERRIDE_FSTYPE_ROOT=ext4`: forces root filesystem type to `ext4`.
  - Inline rationale documents why:
    - `btrfs` not supported by CentOS in this context.
    - `xfs` rejected due to duplicate UUID mount failures in parallel tests.
- `[Content] Packages`
  - `dnf`: package manager required in image.
  - `kernel-modules`: explicitly needed for squashfs support.

### Dependencies
- `mkosi` config parser and section semantics.
- CentOS 10 package repos plus EPEL availability.
- `systemd-repart` honoring `SYSTEMD_REPART_OVERRIDE_FSTYPE_ROOT`.
- `kernel-modules` package providing squashfs-capable modules.

### Integration role
This file is a distro-override fragment in `mkosi.conf.d`; it adapts a generic image/test pipeline to CentOS constraints so CI/image builds remain reliable under parallel test execution.

### Risks / caveats
- Hard pin to `Release=10` may age out or break if CentOS/EPEL metadata changes.
- EPEL dependency introduces external repo volatility and potential package drift.
- Forced `ext4` may hide issues that would appear on other filesystems in production.
- Commented rationale is operationally important; if behavior changes upstream (xfs/btrfs), config may become stale.

### Study notes
- Cross-check sibling distro fragments to understand baseline vs override pattern.
- Verify where `SYSTEMD_REPART_OVERRIDE_FSTYPE_ROOT` is consumed in build scripts/tests.
- Track whether squashfs is strictly needed in all CentOS test paths or only specific scenarios.

