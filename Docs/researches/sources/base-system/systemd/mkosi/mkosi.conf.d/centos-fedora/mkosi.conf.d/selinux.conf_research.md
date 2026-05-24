# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf.d/selinux.conf

Source group: `group-008471-b8c03ddc3767`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `debug.conf`  
**Path:** `sources/base-system/systemd/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf.d/debug.conf`

- **Purpose:** Conditionally adds systemd debug artifacts for CentOS/Fedora mkosi builds when debug mode is enabled.
- **Important symbols/config:**
  - `[Match] Environment=WITH_DEBUG=1` gates this fragment on an environment variable.
  - `[Content] VolatilePackages=` lists `*-debuginfo` and `*-debugsource` packages for core systemd components.
- **Dependencies:** Relies on distro debug repositories/metadata providing the listed `debuginfo/debugsource` RPMs.
- **Integration role:** Acts as an optional diagnostics layer in image composition; useful for symbolized crashes, deeper tracing, and source-level analysis in built images.
- **Risks:** Package naming/repo availability differences across distro versions can break resolution; enabling this likely increases build time and image size.
- **Study notes:** “VolatilePackages” suggests non-baseline/debug-only inclusion; check higher-level mkosi policy for how volatile content is treated in final artifacts.

### `efi.conf`  
**Path:** `sources/base-system/systemd/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf.d/efi.conf`

- **Purpose:** Adds UEFI-specific tooling/packages for mkosi builds targeting EFI.
- **Important symbols/config:**
  - `[Match] Architecture=uefi` restricts activation to UEFI-targeted builds.
  - `[Content] Packages=sbsigntools` adds secure-boot signing utilities.
  - `[Content] VolatilePackages=systemd-boot` adds bootloader package in volatile set.
- **Dependencies:** Requires availability of `sbsigntools` and `systemd-boot` packages in the configured repos.
- **Integration role:** Supplies boot/signing capabilities needed for EFI images, complementing architecture-specific image assembly.
- **Risks:** Tight coupling to EFI match key; if architecture matching is misconfigured, required boot tooling may be omitted.
- **Study notes:** Distinction between `Packages` and `VolatilePackages` is important for persistence/reproducibility expectations of boot components.

### `selinux.conf`  
**Path:** `sources/base-system/systemd/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf.d/selinux.conf`

- **Purpose:** Adds SELinux policy/tooling packages for CentOS/Fedora images.
- **Important symbols/config:**
  - Comment notes incompatibility of `libselinux` with `/usr-only` images.
  - `[Content] Packages=` includes `selinux-policy`, `selinux-policy-targeted`, `setools-console`.
- **Dependencies:** Depends on SELinux userspace/policy stack and compatible filesystem/image layout.
- **Integration role:** Provides mandatory policy content plus analysis utilities (`setools-console`) for SELinux-enabled images.
- **Risks:** Fragment has no `[Match]` guard in-file; if applied to `/usr-only` builds despite the warning comment, build/runtime issues are likely.
- **Study notes:** The comment implies guarding may occur elsewhere (profile selection, higher-priority fragment, or build matrix logic); verify upstream composition rules to confirm how `/usr-only` builds avoid this file.

