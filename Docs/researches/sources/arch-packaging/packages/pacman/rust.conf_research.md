# Research: sources/arch-packaging/packages/pacman/rust.conf

## Purpose
Language-specific makepkg drop-in defining baseline Rust compiler and debug flags for Arch packaging.

## Important Symbols / Config
- `RUSTFLAGS="-C force-frame-pointers=yes"` enforces frame pointers for profiling/debugability.
- `DEBUG_RUSTFLAGS="-C debuginfo=2"` adds symbol-rich debug info.

## Dependencies
- Consumed by makepkg when sourced from `/etc/makepkg.conf.d/rust.conf`.
- Requires rustc support for the specified `-C` codegen options.

## Integration Role
Aligns Rust package builds with distro debugging/observability standards.

## Risks
- Extra debug/frame-pointer settings can increase binary size or slightly impact performance.
- Toolchain behavior changes across rustc versions may alter effective outcomes.

## Study Notes
- Minimal config by design; complements global C/C++ flags in `makepkg.conf` rather than replacing them.
