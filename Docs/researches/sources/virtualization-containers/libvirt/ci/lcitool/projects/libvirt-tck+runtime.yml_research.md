# Research: sources/virtualization-containers/libvirt/ci/lcitool/projects/libvirt-tck+runtime.yml

Source group: `group-029533-45bbd29e1879`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/ci/lcitool/projects/libvirt+dist.yml`
- **Purpose**: Defines a minimal LCITOOL project profile that installs only `libvirt`, likely for distro/integration scenarios where dependencies are resolved by the distro package itself.
- **Important symbols/configuration**: Single top-level `packages` key with one item: `libvirt`.
- **Dependencies**: Indirect/transitive only; relies on package manager metadata from `libvirt`.
- **Integration role**: Acts as a lightweight CI environment descriptor, probably used for “install packaged libvirt and test” style jobs rather than source builds.
- **Risks**: Very low explicit pinning; behavior can vary across distros/releases as `libvirt` package contents and subdeps change.
- **Study notes**: Compare this profile with build-oriented profiles to understand CI matrix intent (runtime/package validation vs source compilation).

### `sources/virtualization-containers/libvirt/ci/lcitool/projects/libvirt+minimal.yml`
- **Purpose**: Defines a stripped-down source-build environment for libvirt CI.
- **Important symbols/configuration**: `packages` includes core toolchain (`gcc`, `cpp`, `make`, `meson`, `ninja`, `pkg-config`), base libs (`glib2`, `gnutls`, `libxml2`, `libnl*`, `libtirpc`, `libc`), and doc/build helpers (`python3-docutils`, `xmllint`, `xsltproc`).
- **Dependencies**: Focuses on compile-time essentials and minimal runtime linkage; avoids many optional feature backends.
- **Integration role**: Likely used to validate that libvirt can build with a low-feature baseline and catch accidental dependency creep.
- **Risks**: Missing optional deps can hide feature-specific regressions; package-name portability (`gettext-native`, `xmllint`) may differ between distributions.
- **Study notes**: Useful reference set for identifying “hard” vs “optional” libvirt dependencies in CI policy.

### `sources/virtualization-containers/libvirt/ci/lcitool/projects/libvirt-tck+runtime.yml`
- **Purpose**: Runtime/test profile for libvirt TCK-style execution, heavily Perl-oriented.
- **Important symbols/configuration**: `packages` includes many Perl testing/TAP/XML/network modules, plus `libguestfs-tools`, `rpmbuild`, `tcpdump`, and `bc`.
- **Dependencies**: Strong dependency on Perl testing ecosystem (`Test::*`, `TAP::*`, XML tooling modules), and on guest/packet tooling for integration checks.
- **Integration role**: Supports test harness/reporting execution rather than compilation; likely paired with prebuilt libvirt artifacts.
- **Risks**: High package-fragmentation risk across distros (Perl module naming/availability); runtime tooling (e.g., `tcpdump`) may require elevated permissions in CI.
- **Study notes**: Trace which TCK scripts consume each Perl module to reduce overprovisioning and stabilize cross-distro compatibility.

### `sources/virtualization-containers/libvirt/ci/lcitool/projects/libvirt.yml`
- **Purpose**: Full-featured primary CI project definition for libvirt development/build/test.
- **Important symbols/configuration**: Large `packages` set spanning:
  - Build/lint tools (`meson`, `ninja`, `clang`, `flake8`, `black`, `codespell`)
  - Core and optional virtualization/storage/network/security deps (`qemu-img`, `xen`, `libiscsi`, `libnbd`, `librbd`, `glusterfs`, `sanlock`, `firewalld-filesystem`, `apparmor`, `libselinux`)
  - Packaging/debug tooling (`rpmbuild`, `systemtap`, `dtrace`, `dwarves`, `wireshark`)
- **Dependencies**: Broad optional-feature surface indicates CI coverage for many libvirt drivers/backends and QA checks.
- **Integration role**: Likely the default “max coverage” environment in CI matrix, used to compile with extensive feature enablement and run broad validation.
- **Risks**: Largest maintenance burden (distro drift, renamed packages, optional component churn); failures may come from environment breakage rather than source regressions.
- **Study notes**: Group packages by feature domain (network, storage, hypervisor, security, tooling) to map CI failures back to subsystems faster.

