# Research: `sources/arch-packaging/devtools/config/makepkg/conf.d/rust.conf`

## Purpose
Defines Arch `makepkg` Rust-language defaults in a drop-in config (`/etc/makepkg.conf.d/rust.conf`) so Rust packages follow distro packaging policy.

## Important Symbols / Config
- `RUSTFLAGS="-C force-frame-pointers=yes"`:
  - enforces frame pointers in produced binaries for better profiling, stack unwinding reliability, and postmortem diagnostics.
- `DEBUG_RUSTFLAGS="-C debuginfo=2"`:
  - appends debug info generation in debug-oriented builds.
- `# shellcheck disable=2034`: indicates variables are exported for external sourcing/consumption rather than local script execution flow.

## Dependencies
- Consumed by `makepkg`/devtools config loading pipeline.
- Flag meanings depend on `rustc` behavior (`linkman:rustc[1]`).

## Integration Role
- Language-specific config fragment parallel to other `conf.d` files (for example C/Fortran-like counterparts).
- Encodes minimal Rust baseline policy in a centralized maintainable location under Arch packaging devtools sources.

## Risks / Caveats
- Forcing frame pointers can carry a small runtime/performance cost in some workloads.
- If upstream crates or build scripts override `RUSTFLAGS`, effective policy enforcement may vary by package.
- Debug info level 2 increases artifact size during debug builds.

## Study Notes
- Compared with Fortran config, Rust policy here is intentionally compact: only frame-pointer and debug-info defaults are set.
- The small scope suggests Arch keeps Rust baseline conservative and lets package-specific tuning happen closer to PKGBUILDs when required.
