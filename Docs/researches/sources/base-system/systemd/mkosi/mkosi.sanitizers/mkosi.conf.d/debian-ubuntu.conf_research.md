# Research: sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.conf.d/debian-ubuntu.conf

Source group: `group-008542-0922e138c301`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `arch.conf` (`sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.conf.d/arch.conf`)

**Purpose**
- Adds sanitizer runtime support for Arch-based mkosi sanitizer images when LLVM toolchain mode is enabled.

**Important symbols / configuration**
- `[Match]`
  - `Distribution=arch`: applies only to Arch builds.
  - `Environment=LLVM=1`: gates this fragment to LLVM-enabled runs.
- `[Content]`
  - `Packages= compiler-rt`: installs LLVM compiler runtime package.

**Dependencies**
- Relies on mkosi config layering and its `Match` semantics.
- Depends on Arch package naming (`compiler-rt`) being valid/available.

**Integration role**
- Distribution-specific override in `mkosi.sanitizers` profile to ensure sanitizer runtime bits are present under LLVM builds.

**Risks**
- Tight coupling to distro package name; package rename/split would break sanitizer setup.
- If `LLVM=1` is not set, this fragment is skipped, potentially surprising if sanitizers are expected implicitly.

**Study notes**
- This file is minimal and clean: one distro + one package.
- Compare with other distro fragments to understand package-name divergence strategy.

---

## `debian-ubuntu.conf` (`sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.conf.d/debian-ubuntu.conf`)

**Purpose**
- Supplies sanitizer runtime package for Debian/Ubuntu LLVM sanitizer builds.

**Important symbols / configuration**
- Header TODO references: `https://bugzilla.suse.com/show_bug.cgi?id=1225784` (temporary workaround intent).
- `[Match]`
  - `Distribution=|debian`
  - `Distribution=|ubuntu`
  - `Environment=LLVM=1`
- `[Content]`
  - `Packages= libclang-rt-dev`

**Dependencies**
- mkosi matching behavior for multi-distribution matching via repeated `Distribution=` entries.
- Debian/Ubuntu package `libclang-rt-dev`.

**Integration role**
- Unified fragment for both Debian and Ubuntu in sanitizer profile, avoiding duplicate per-distro files.

**Risks**
- TODO suggests technical debt: behavior may be workaround-driven and should be revisited when upstream issue is resolved.
- Package naming/version policy differences between Debian/Ubuntu releases may affect reproducibility.

**Study notes**
- The `|` prefix in distribution values is notable and should be verified against mkosi match syntax in core docs/code.
- Shared file indicates these distros currently need identical sanitizer runtime handling.

---

## `opensuse.conf` (`sources/base-system/systemd/mkosi/mkosi.sanitizers/mkosi.conf.d/opensuse.conf`)

**Purpose**
- Ensures OpenSUSE LLVM sanitizer builds include needed clang tooling/runtime via package installation.

**Important symbols / configuration**
- Same TODO bug reference as Debian/Ubuntu file (`1225784`), implying workaround linkage.
- `[Match]`
  - `Distribution=opensuse`
  - `Environment=LLVM=1`
- `[Content]`
  - `Packages= clang`

**Dependencies**
- mkosi distro/environment matching.
- OpenSUSE package availability for `clang`.

**Integration role**
- OpenSUSE-specific sanitizer config fragment in mkosi’s distro-split package mapping.

**Risks**
- Installing `clang` (broader toolchain package) instead of a narrow runtime package may increase image size/surface area.
- TODO indicates future cleanup/removal path; stale workaround risk if not tracked.

**Study notes**
- Contrast with Arch/Debian runtime-focused package names: OpenSUSE workaround appears coarser-grained.
- Same bug reference across non-SUSE distro file suggests cross-distro workaround history worth tracing in related commits.

