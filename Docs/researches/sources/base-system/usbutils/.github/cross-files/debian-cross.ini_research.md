# Research: sources/base-system/usbutils/.github/cross-files/debian-cross.ini

Source group: `group-009209-2cfd3c11e393`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/usbutils/.github/cross-files/arch-cross.ini`

**Purpose**
- Meson cross file for building `usbutils` targeting 32-bit x86 (`i686`) on Linux in an Arch-like environment.

**Important symbols/config**
- `[binaries]`
- `c = ['gcc', '-m32']`: uses native `gcc` with multilib flag instead of a prefixed cross-compiler binary.
- `pkgconfig = 'i686-pc-linux-gnu-pkg-config'`: forces target-arch pkg-config resolution.
- `[host_machine]`
- `system = 'linux'`, `cpu_family = 'x86'`, `cpu = 'i686'`, `endian = 'little'`: defines Meson host/target machine metadata.

**Dependencies**
- Host must provide multilib-capable `gcc` (`-m32` works).
- Requires `i686-pc-linux-gnu-pkg-config` wrapper and matching 32-bit dev packages.

**Integration role**
- Likely consumed by CI/build scripts under `.github` to validate i686 compatibility on Arch toolchains.

**Risks**
- `gcc -m32` can fail if 32-bit libc/start files are missing.
- Triplet mismatch risk (`i686-pc-linux-gnu` vs distro-installed naming).
- Wrong pkg-config path can silently link host (64-bit) libs.

**Study notes**
- Distinct from Debian/Ubuntu files by using `gcc -m32` rather than `i686-linux-gnu-gcc`.
- Confirms project maintains explicit 32-bit build coverage path.

---

## `sources/base-system/usbutils/.github/cross-files/debian-cross.ini`

**Purpose**
- Meson cross config for i686 Linux builds in Debian-style environments.

**Important symbols/config**
- `[binaries]`
- `c = 'i686-linux-gnu-gcc'`: explicit cross-compiler binary.
- `pkgconfig = 'i686-linux-gnu-pkg-config'`: target-specific pkg-config wrapper.
- `[host_machine]` values match i686 little-endian Linux target.

**Dependencies**
- Requires Debian cross toolchain packages that provide `i686-linux-gnu-gcc` and matching pkg-config wrapper.
- Requires target-arch development libraries.

**Integration role**
- CI portability layer for Debian-family cross builds, separate from Arch multilib strategy.

**Risks**
- Missing cross toolchain binaries causes immediate configure failure.
- If wrapper/toolchain versions drift, dependency detection or ABI consistency can break.

**Study notes**
- Functionally equivalent target definition to Ubuntu file; difference is likely organizational/runner-specific usage.
- Cleaner separation than `-m32` approach because toolchain prefix is explicit.

---

## `sources/base-system/usbutils/.github/cross-files/ubuntu-cross.ini`

**Purpose**
- Meson i686 cross-build config for Ubuntu-style CI/runtime environments.

**Important symbols/config**
- Same structure/values as Debian file:
- `c = 'i686-linux-gnu-gcc'`
- `pkgconfig = 'i686-linux-gnu-pkg-config'`
- host machine set to Linux, x86/i686, little-endian.

**Dependencies**
- Ubuntu cross-compiler and target pkg-config wrapper availability.
- Appropriate i686 sysroot/libs.

**Integration role**
- Ubuntu-specific CI cross-file, likely selected by workflow matrix entry tied to Ubuntu runners.

**Risks**
- Duplication with Debian file can drift over time if edited independently.
- Cross toolchain package availability may vary by Ubuntu release.

**Study notes**
- Current content is identical to Debian cross file; candidate for consolidation if CI tooling allows shared reference.
- Keeps target contract explicit and easy to audit for 32-bit support.

