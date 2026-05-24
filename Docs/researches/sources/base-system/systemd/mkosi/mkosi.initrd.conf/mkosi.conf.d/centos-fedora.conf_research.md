# Research: sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.conf.d/centos-fedora.conf

Source group: `group-008528-dfddd30d5041`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `arch.conf`
**Purpose**
- Arch-specific mkosi fragment for the initrd image definition.
- Injects Arch prepare logic and package set when `Distribution=arch`.

**Important symbols/config**
- `[Match] Distribution=arch` gates this file to Arch builds only.
- `PrepareScripts=%D/mkosi/mkosi.conf.d/arch/systemd.prepare` adds distro-specific pre-build setup.
- `Packages=` includes baseline tools: `btrfs-progs`, `coreutils`, `tpm2-tools`.
- `VolatilePackages=` marks systemd runtime pieces (`systemd`, `systemd-libs`, `systemd-sysvcompat`) as volatile.

**Dependencies & integration role**
- Depends on mkosi `%D` path expansion and external prepare script presence.
- Integrates into the broader initrd config matrix by supplying Arch names for required functionality (filesystem, TPM, systemd userspace).

**Risks**
- Arch package naming/version churn can break reproducibility.
- Missing/changed `systemd.prepare` script path would fail preparation.
- Volatile systemd package selection may change behavior across rebuilds.

**Study notes**
- Compare with other distro files to see how “systemd components” mapping differs by package naming.

---

### `build.conf`
**Purpose**
- Conditionally adds a build-image dependency unless explicitly disabled.

**Important symbols/config**
- `[Match] Environment=!NO_BUILD=1` means this applies when `NO_BUILD` is not `1`.
- `[Config] Dependencies=build` declares dependency on a `build` image/profile.

**Dependencies & integration role**
- Couples initrd build to an upstream `build` dependency in mkosi’s dependency graph.
- Acts as a feature toggle via environment instead of distro matching.

**Risks**
- If `build` dependency target is absent/misnamed, resolution fails.
- Environment-driven behavior can cause non-obvious CI/local differences.

**Study notes**
- Confirm where `build` dependency is defined and how mkosi resolves dependency naming.

---

### `centos-fedora.conf`
**Purpose**
- Shared RPM-family config fragment for CentOS/Fedora initrd builds.

**Important symbols/config**
- `[Match] Distribution=|centos` and `Distribution=|fedora` (pattern-style matching in mkosi).
- `PrepareScripts=.../centos-fedora/systemd.prepare`.
- `Packages=` includes core tools + SELinux/TPM/crypto libs (`coreutils`, `cryptsetup-libs`, `policycoreutils`, `swtpm-tools`, `tpm2-tools`).
- `VolatilePackages=` includes systemd stack, plus:
  - `systemd-container` for import-generator.
  - `systemd-networkd` for network boot.

**Dependencies & integration role**
- Bridges distro-specific package names to shared initrd capabilities (import, network boot, TPM, encryption policy tooling).
- Likely complemented by more specific distro overlays (e.g., Fedora-only file).

**Risks**
- Shared file may diverge from one distro’s package availability.
- Comments indicate functional coupling (import-generator/network boot); removing those packages may silently break boot modes.

**Study notes**
- Validate what mkosi `|` prefix means exactly in distribution matching semantics.

---

### `debian-ubuntu.conf`
**Purpose**
- Shared Debian/Ubuntu initrd fragment with prepare script and package mapping.

**Important symbols/config**
- `[Match] Distribution=|debian` and `Distribution=|ubuntu`.
- `PrepareScripts=.../debian-ubuntu/systemd.prepare`.
- `Packages=`: `btrfs-progs`, `tpm2-tools`, `swtpm-tools`.
- `VolatilePackages=` Debian-style split systemd/udev libs and tools:
  - `libsystemd-shared`, `libsystemd0`, `libudev1`, `systemd`, `udev`
  - `systemd-container` (import-generator), `systemd-cryptsetup`, `systemd-repart`.

**Dependencies & integration role**
- Handles Debian-family package granularity for systemd components required in initrd workflows.
- Supplies features for import, cryptsetup integration, and repart support.

**Risks**
- Fine-grained package split increases break risk from package renames/splits across releases.
- Missing prepare script or package not present in selected suite can break image build.

**Study notes**
- Compare with `debian.conf` override to see additive behavior for pure Debian.

---

### `debian.conf`
**Purpose**
- Debian-only additive fragment.

**Important symbols/config**
- `[Match] Distribution=debian`.
- Adds `coreutils` under `Packages=`.

**Dependencies & integration role**
- Likely complements `debian-ubuntu.conf` for Debian-specific package completeness.

**Risks**
- If matching precedence/merge order is misunderstood, required packages may be unexpectedly omitted/duplicated.

**Study notes**
- Verify mkosi merge/override rules across multiple matching `.conf` fragments.

---

### `fedora.conf`
**Purpose**
- Fedora-only additive fragment.

**Important symbols/config**
- `[Match] Distribution=fedora`.
- Adds `btrfs-progs` in `Packages=`.

**Dependencies & integration role**
- Refines Fedora package set on top of shared `centos-fedora.conf`.

**Risks**
- Potential duplication if also included in shared layers (usually harmless but indicates config drift).
- Fedora package dependency graph changes can alter included tooling indirectly.

**Study notes**
- Check whether CentOS intentionally excludes `btrfs-progs` while Fedora includes it via this overlay.

---

### `opensuse.conf`
**Purpose**
- openSUSE-specific initrd fragment with distro-specific prepare script and package names.

**Important symbols/config**
- `[Match] Distribution=opensuse`.
- `PrepareScripts=.../opensuse/systemd.prepare`.
- `Packages=` includes `btrfs-progs`, `coreutils`, `kmod`, `libcryptsetup12`, `policycoreutils`, `tpm2.0-tools`.
- `VolatilePackages=` includes split systemd/udev libs and services:
  - `libsystemd0`, `libudev1`, `systemd`, `udev`
  - `systemd-container` (import-generator)
  - `systemd-experimental`, `systemd-networkd`.

**Dependencies & integration role**
- Maps openSUSE package naming/versioned libs (e.g., `libcryptsetup12`, `tpm2.0-tools`) to required initrd features.
- Enables container import/network boot/systemd runtime pieces for this distro family.

**Risks**
- Versioned package names (e.g., `libcryptsetup12`) are brittle across distro major updates.
- Inclusion of `systemd-experimental` can increase variance/risk if package contents change.

**Study notes**
- Track whether `systemd-experimental` is mandatory for current initrd feature set or legacy carry-over.

