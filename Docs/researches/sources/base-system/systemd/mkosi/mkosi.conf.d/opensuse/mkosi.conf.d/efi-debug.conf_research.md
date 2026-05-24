# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/opensuse/mkosi.conf.d/efi-debug.conf

Source group: `group-008479-a939b1a88efc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `debug.conf`  
**File:** `sources/base-system/systemd/mkosi/mkosi.conf.d/opensuse/mkosi.conf.d/debug.conf`

- **Purpose:** Adds openSUSE debuginfo/debugsource packages for systemd-related components when debug builds are requested.
- **Key symbols/config:**
  - `[Match] Environment=WITH_DEBUG=1` gates activation on a build-time environment flag.
  - `[Content] VolatilePackages=` lists debug packages such as `systemd-debuginfo`, `systemd-debugsource`, `libsystemd0-debuginfo`, `udev-debuginfo`, etc.
- **Dependencies:** Assumes openSUSE package naming/repositories provide these `*-debuginfo` and `*-debugsource` artifacts.
- **Integration role:** Drop-in profile for mkosi image builds; enriches images with symbol-rich binaries/sources for debugging without being unconditional.
- **Risks:**
  - Package name drift across distro versions can break build resolution.
  - Debug packages can significantly increase image size and download/build time.
  - If debug repos are unavailable, this config may cause build failures.
- **Study notes:** `VolatilePackages` suggests these are intended as conditional/non-baseline content for specialized debug runs.

---

## `efi-debug.conf`  
**File:** `sources/base-system/systemd/mkosi/mkosi.conf.d/opensuse/mkosi.conf.d/efi-debug.conf`

- **Purpose:** Adds EFI-specific debug package(s) for systemd boot components.
- **Key symbols/config:**
  - `[Match] Environment=WITH_DEBUG=1`
  - `[Match] Architecture=uefi`
  - `[Content] VolatilePackages= systemd-boot-debuginfo`
- **Dependencies:** Requires `systemd-boot-debuginfo` in openSUSE repos and a mkosi build context where `Architecture=uefi` is meaningful.
- **Integration role:** Narrow extension of debug coverage for UEFI images only, complementing general debug config.
- **Risks:**
  - If `Architecture=uefi` matching semantics are misread or changed, this may not trigger as intended.
  - Missing EFI debuginfo package leads to build fragility in debug+UEFI pipelines.
- **Study notes:** This file is a specialization layer: base debug set plus EFI-only debug payload.

---

## `efi.conf`  
**File:** `sources/base-system/systemd/mkosi/mkosi.conf.d/opensuse/mkosi.conf.d/efi.conf`

- **Purpose:** Enables EFI boot support packages for UEFI-targeted mkosi images.
- **Key symbols/config:**
  - `[Match] Architecture=uefi`
  - `[Content] VolatilePackages= systemd-boot`
  - `[Content] Packages= sbsigntools`
- **Dependencies:** Depends on openSUSE packages `systemd-boot` and `sbsigntools`.
- **Integration role:** Core UEFI profile fragment: installs bootloader (`systemd-boot`) and signing tooling (`sbsigntools`) for EFI-capable builds.
- **Risks:**
  - Package availability/version differences across openSUSE variants can affect reproducibility.
  - Inclusion of signing tools may introduce extra maintenance/security surface if not needed by all consumers.
- **Study notes:** Distinguishes between always-needed UEFI package set (`Packages`) and volatile/conditional boot payload (`VolatilePackages`) within mkosi content composition.

