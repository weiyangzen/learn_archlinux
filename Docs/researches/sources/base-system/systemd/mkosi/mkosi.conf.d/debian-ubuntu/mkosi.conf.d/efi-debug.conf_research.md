# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/debian-ubuntu/mkosi.conf.d/efi-debug.conf

Source group: `group-008474-bdc8ae9dc4dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `debug.conf`
**Purpose**
- Conditionally adds Debian/Ubuntu `-dbgsym` debug symbol packages when `WITH_DEBUG=1` is set in the environment.

**Important symbols/config**
- `[Match] Environment=WITH_DEBUG=1` gates activation.
- `[Content] VolatilePackages=` lists many systemd-related debug packages (`systemd-dbgsym`, `libsystemd0-dbgsym`, `udev-dbgsym`, etc.).

**Dependencies**
- Requires distro debug symbol repositories/package availability for the listed `-dbgsym` names.
- Tied to systemd package naming in Debian/Ubuntu ecosystems.

**Integration role**
- Supports debug/test images by adding symbols without making them baseline package dependencies.
- `VolatilePackages` implies optional/non-fatal behavior if unavailable (exact mkosi handling depends on global config).

**Risks**
- Package name drift across releases can cause partial symbol coverage.
- Large debug package set increases image size and pull time.

**Study notes**
- Confirm how `VolatilePackages` failure is handled in this repo’s mkosi version.
- Cross-check whether all listed `-dbgsym` packages still exist for each targeted release.

---

### `efi-debug.conf`
**Purpose**
- Adds UEFI-specific debug symbols for boot components when debug mode is enabled.

**Important symbols/config**
- Two match constraints: `Environment=WITH_DEBUG=1` and `Architecture=uefi`.
- `VolatilePackages=systemd-boot-dbgsym`.

**Dependencies**
- Requires UEFI build target and availability of `systemd-boot-dbgsym`.

**Integration role**
- Complements `debug.conf` with firmware/bootloader-level symbols, but only on UEFI images.

**Risks**
- If `systemd-boot-dbgsym` is missing in a release, debug completeness drops for boot troubleshooting.

**Study notes**
- Verify whether mkosi combines multiple `[Match]` sections as logical AND in this config format/version.

---

### `efi.conf`
**Purpose**
- Installs required UEFI boot/signing packages for Debian/Ubuntu UEFI images.

**Important symbols/config**
- `[Match] Architecture=uefi`.
- `[Content] Packages=` includes `sbsigntool`, `systemd-boot`, `systemd-boot-efi`.
- Comment notes `sbsigntool` exists only on UEFI architectures.

**Dependencies**
- UEFI-targeted distro repositories providing the three packages.

**Integration role**
- Establishes bootloader and signing toolchain needed for UEFI-capable artifacts.

**Risks**
- Secure Boot/signing workflows can break if package versions change behavior.
- Architecture mismatch would skip this file and produce non-UEFI-ready images.

**Study notes**
- Check where signing keys/workflow are defined; this file only adds tooling/packages.

---

### `isc-dhcp.conf`
**Purpose**
- Adds ISC DHCP server package for specific Debian/Ubuntu releases.

**Important symbols/config**
- `[TriggerMatch]` for:
  - Debian: `bullseye`, `bookworm`, `trixie`
  - Ubuntu: `jammy`, `noble`, `questing`
- `[Content] Packages=isc-dhcp-server`.

**Dependencies**
- Release-specific package availability in those distro channels.

**Integration role**
- Ensures test/build environments on listed releases include DHCP server functionality.

**Risks**
- Hardcoded release list can go stale and silently omit newer releases.
- Behavior differs from `Match`; trigger semantics should be verified against mkosi docs.

**Study notes**
- Compare with other package gating files to understand when repo prefers `TriggerMatch` vs `Match`.

---

### `knot.conf`
**Purpose**
- Adds `knot-keymgr` for newer/non-listed releases, noted as needed for `TEST-75-RESOLVED`.

**Important symbols/config**
- Debian trigger excludes known releases via negation (`!bullseye`, `!bookworm`, `!trixie`, plus `!oldstable`, `!stable` temporary guards).
- Ubuntu trigger excludes `!jammy`, `!noble`, `!plucky`, `!questing`.
- Separate trigger enables on `Distribution=kali`.
- `[Content] Packages=knot-keymgr`.
- Inline TODO comments indicate temporary compatibility gates tied to distro codenames (“Duke”, “Forky”).

**Dependencies**
- Availability of `knot-keymgr` in targeted repos.
- Test suite dependency (`TEST-75-RESOLVED`).

**Integration role**
- Forward-compat gating: enables new dependency where expected to exist, avoids older releases.

**Risks**
- Negation-based release logic is easy to misread and fragile as new releases appear.
- TODO cleanup debt can leave overly broad/overly narrow matching.

**Study notes**
- Track TODO removal conditions in release upgrade cycles.
- Validate this logic against current distro naming policy to avoid accidental package omission.

---

### `network.conf`
**Purpose**
- Enables network access during build when `NO_BUILD=1` is set.

**Important symbols/config**
- `[Match] Environment=NO_BUILD=1`.
- `[Build] WithNetwork=yes`.

**Dependencies**
- Depends on build invocations setting `NO_BUILD=1`.
- Relies on mkosi build-network behavior in this repository’s toolchain.

**Integration role**
- Overrides/ensures network availability for a specific build mode/CI path.

**Risks**
- Environment variable naming is counterintuitive (`NO_BUILD` enabling network), which may cause misuse.
- Network-enabled builds can reduce reproducibility and increase external dependency surface.

**Study notes**
- Trace where `NO_BUILD` is set in scripts/CI to confirm intent and execution path.
- Check whether this is a legacy compatibility switch or actively used flow.

