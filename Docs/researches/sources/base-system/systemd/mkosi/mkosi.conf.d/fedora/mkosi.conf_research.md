# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/fedora/mkosi.conf

Source group: `group-008476-a59332365aa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.conf.d/fedora/mkosi.conf`

**Purpose**
- Fedora-specific mkosi override used when `Distribution=fedora`.
- Pins the image build to `Release=rawhide`, so this config targets Fedora’s rolling development branch.
- Extends build content with packages needed for systemd development/testing environments.

**Important Symbols / Configuration**
- `[Match] Distribution=fedora`: activates this fragment only for Fedora builds.
- `[Distribution] Release=rawhide`: selects Rawhide package set (latest, unstable).
- `[Content] Packages=` list:
  - `btrfs-progs`
  - `dhcp-server`
  - `dnf5`
  - `kernel-modules-extra`
  - `kernel-modules-internal`
  - `rpmautospec`
  - `scsi-target-utils`
  - `util-linux-script`
- Inline note ties `kernel-modules-*` to `systemd-networkd-tests.py` needs (`netdevsim`, `sch_*` modules).

**Dependencies**
- Depends on Fedora repositories for Rawhide and listed RPMs.
- Implicit dependency on mkosi’s config-merge behavior (this is a `.conf.d` fragment, not a full standalone config).
- Test dependency linkage to systemd network tests via kernel module availability.

**Integration Role**
- Acts as distro profile specialization under `mkosi.conf.d/fedora/`.
- Supports producing Fedora-based systemd test/build images with required runtime/tools.
- Ensures kernel module coverage for network-related test cases that would otherwise fail in minimal images.

**Risks**
- `rawhide` is volatile: package names, behavior, or dependency resolution can break frequently.
- `kernel-modules-internal` / `kernel-modules-extra` may introduce version coupling with kernel updates.
- Broader package set increases image size and potential attack surface versus minimal builds.

**Study Notes**
- Verify whether all listed packages are strictly required for current CI/test matrix; some may be legacy.
- Cross-check how this fragment is composed with base `mkosi.conf` to understand final package set and overrides.
- If reproducibility matters, evaluate pinning strategy (Rawhide is useful for forward testing, weak for stability).

