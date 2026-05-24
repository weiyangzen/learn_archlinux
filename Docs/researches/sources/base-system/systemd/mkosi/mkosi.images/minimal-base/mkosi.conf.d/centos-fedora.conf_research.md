# Research: sources/base-system/systemd/mkosi/mkosi.images/minimal-base/mkosi.conf.d/centos-fedora.conf

Source group: `group-008523-17dfc5449542`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `arch.conf`
**Purpose**  
Arch-specific overlay for the `minimal-base` mkosi image: adds baseline runtime tools, runs Arch prepare hook, and aggressively trims files to keep image small.

**Important symbols/configuration**  
- `[Match] Distribution=arch`: applies only to Arch builds.  
- `PrepareScripts=%D/.../arch/systemd.prepare`: distribution-specific pre-build customization hook.  
- `Packages=`: `coreutils`, `inetutils`, `iproute`, `nmap`.  
- `VolatilePackages=systemd-libs`: marks systemd runtime libs as volatile content in image composition.  
- `RemoveFiles=`: removes GCC runtime language libs not desired, static libs (`/usr/lib/*.a`), headers, locale/timezone/i18n/hwdata/etc.

**Dependencies**  
- Depends on mkosi’s distribution matching and script execution behavior.  
- Relies on Arch package layout (notably unsplit `gcc-libs`).

**Integration role**  
- Implements “minimal” policy specifically for Arch where package splitting differs from other distros.

**Risks**  
- Over-pruning can break binaries if removed libs are indirectly needed.  
- Removing `/usr/share/zoneinfo/*` and locales may affect time/localization-sensitive behavior.  
- Wildcard removals can become stale if package layout changes.

**Study notes**  
- Verify downstream tests don’t rely on timezone/locale data.  
- Confirm whether `nmap` is required fully or only `ncat` equivalent is needed.

---

## `build.conf`
**Purpose**  
Conditionally adds a build-image dependency unless explicitly disabled.

**Important symbols/configuration**  
- `[Match] Environment=!NO_BUILD=1`: active unless env var `NO_BUILD=1`.  
- `[Config] Dependencies=build`: pulls in `build` image/config dependency.

**Dependencies**  
- Depends on mkosi environment matching and dependency graph resolution.

**Integration role**  
- Controls whether `minimal-base` composition includes build-image coupling.

**Risks**  
- Behavior can be surprising if environment variable is unset/mis-set in CI.  
- Hidden dependency edges may complicate debugging image contents.

**Study notes**  
- Track where `NO_BUILD` is set in pipelines/scripts to understand default path.

---

## `centos-fedora.conf`
**Purpose**  
Shared RPM-family config for CentOS/Fedora minimal-base image content.

**Important symbols/configuration**  
- `[Match] Distribution=|centos` and `|fedora`: multi-distro match form.  
- `PrepareScripts=%D/.../centos-fedora/systemd.prepare`.  
- `Packages=`: runtime toolset (`coreutils`, `hostname`, `iproute`, `iproute-tc`, `nmap-ncat`).  
- `VolatilePackages=systemd-libs`.

**Dependencies**  
- Depends on RPM package naming (`iproute-tc`, `nmap-ncat`) and distro prepare script.

**Integration role**  
- Normalizes equivalent tool availability across CentOS/Fedora within one config.

**Risks**  
- Package naming/version drift between CentOS and Fedora may break one side.  
- `systemd-libs` volatility assumptions may not hold for all image consumers.

**Study notes**  
- Compare with Debian/OpenSUSE variants to map cross-distro “capability parity” (hostname, routing, ncat).

---

## `debian-ubuntu.conf`
**Purpose**  
Shared Debian-family config for Debian/Ubuntu minimal-base images.

**Important symbols/configuration**  
- `[Match] Distribution=|debian` and `|ubuntu`.  
- `PrepareScripts=%D/.../debian-ubuntu/systemd.prepare`.  
- `Packages=`: `bsdextrautils`, `hostname`, `iproute2`, `mount`, `ncat`.  
- `VolatilePackages=`: `libsystemd0`, `libudev1`.

**Dependencies**  
- Depends on Debian/Ubuntu package names and prepare hook behavior.

**Integration role**  
- Provides family-wide baseline package set and volatile systemd/udev runtime libs.

**Risks**  
- Package split differences between Debian and Ubuntu can introduce drift.  
- Marking core libs volatile may affect reproducibility/debugging if not understood.

**Study notes**  
- Check why `mount` is explicit here but not in other distro configs (implicit dependency differences).

---

## `debian.conf`
**Purpose**  
Debian-only additive override on top of shared Debian/Ubuntu config.

**Important symbols/configuration**  
- `[Match] Distribution=debian`.  
- Adds `Packages=coreutils`.

**Dependencies**  
- Relies on config layering/merge order with `debian-ubuntu.conf`.

**Integration role**  
- Fixes Debian-specific package baseline gap (likely package dependency differences vs Ubuntu).

**Risks**  
- If layering order changes, this additive package might not apply as intended.  
- Could mask upstream packaging changes by forcing explicit inclusion.

**Study notes**  
- Confirm mkosi merge semantics (append/override) for repeated `Packages=` across multiple matched files.

---

## `opensuse.conf`
**Purpose**  
OpenSUSE-specific minimal-base profile with explicit utility set and minimal pattern package.

**Important symbols/configuration**  
- `[Match] Distribution=opensuse`.  
- `PrepareScripts=%D/.../opensuse/systemd.prepare`.  
- `Packages=` includes core utilities plus `patterns-base-minimal_base`, `ncat`, `libcap-progs`, `xz`.  
- `VolatilePackages=`: `libsystemd0`, `libudev1`.

**Dependencies**  
- Depends on OpenSUSE pattern system (`patterns-base-minimal_base`) and package names.

**Integration role**  
- Establishes OpenSUSE baseline via both explicit tools and distro-native minimal pattern.

**Risks**  
- Pattern package can pull changing transitive dependencies, reducing strict minimality/reproducibility.  
- Mixing explicit packages with pattern defaults may duplicate or conflict over time.

**Study notes**  
- Review what `patterns-base-minimal_base` currently pulls; that likely dominates footprint and behavior.

