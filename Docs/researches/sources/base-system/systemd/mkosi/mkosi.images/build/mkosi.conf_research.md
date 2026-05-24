# Research: sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf

Source group: `group-008505-b6ed2c8f6d84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf`

### Purpose
Defines a minimal mkosi image profile for a `build` image, focused on installing toolchain/debug utilities and producing no distributable image artifact.

### Important Symbols / Configuration
- `[Include]`
  - `Include=%D/mkosi/mkosi.pkgenv`: imports shared package/environment settings from a mkosi-provided path (`%D` expansion), likely centralizing distro/package manager defaults.
- `[Content]`
  - `Packages=` list:
    - `clang`
    - `lld`
    - `llvm`
    - `strace`
  - Establishes a build/debug-capable environment (LLVM toolchain + syscall tracing).
- `[Output]`
  - `Format=none`: disables normal image output generation; suggests this config is for intermediate/build-time use.

### Dependencies
- External tool: `mkosi` and its config parser.
- Included config file: `mkosi.pkgenv` must exist and be valid.
- Package availability in the selected distro repo (resolved via included package environment).

### Integration Role
- Acts as a specialized image definition under `mkosi.images/build/`.
- Likely used by systemd’s mkosi pipeline to create a build container/rootfs with LLVM tooling for compilation, testing, or instrumentation tasks.
- Relies on shared package environment setup rather than duplicating distro logic locally.

### Risks / Caveats
- `Format=none` can confuse users expecting an image artifact.
- Hard dependency on `mkosi.pkgenv` path and `%D` expansion behavior.
- Package names are distro-sensitive; portability depends on `mkosi.pkgenv` selecting compatible repos.
- No version pinning; toolchain behavior may vary over time.

### Study Notes
- Verify how `%D` is defined in this repo’s mkosi invocation.
- Trace where this `build` profile is referenced in CI/build scripts.
- Compare with sibling `mkosi.images/*/mkosi.conf` files to understand profile layering and intended lifecycle (build vs runtime images).

