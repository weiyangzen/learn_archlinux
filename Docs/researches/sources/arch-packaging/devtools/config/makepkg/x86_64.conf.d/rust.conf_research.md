# Research: sources/arch-packaging/devtools/config/makepkg/x86_64.conf.d/rust.conf

## Purpose
This snippet defines default Rust compiler flags for Arch `makepkg` on `x86_64`, loaded from `/etc/makepkg.conf.d/rust.conf`. It sets baseline behavior for Rust package builds and debug builds.

## Important symbols and config
- `RUSTFLAGS="-C force-frame-pointers=yes"`: enforces frame pointers in generated Rust code.
- `DEBUG_RUSTFLAGS="-C debuginfo=2"`: enables typical debug symbol level for debug builds.
- `#!/hint/bash` + `shellcheck disable=2034`: identifies sourced shell config where variable assignment is the point.

## Dependencies
- Consumed by Arch packaging tooling via `makepkg` config include mechanism.
- Expects `rustc` support for `-C` codegen flags used here.
- Downstream build scripts/cargo invocations must respect environment-provided rust flags for full effect.

## Integration role
Acts as the Rust-language counterpart to other `makepkg.conf.d` language snippets in `devtools`, ensuring reproducible baseline observability (stack traces/profiling friendliness) and debug symbol defaults.

## Risks and caveats
- Forced frame pointers may impose small runtime overhead in some workloads.
- Some packages may override or append flags, producing divergent behavior from this baseline.
- If build systems sanitize environment flags, intended defaults may be partially bypassed.

## Study notes
- Configuration is intentionally narrow: one production flag and one debug flag.
- The chosen defaults prioritize debuggability and diagnostics over absolute codegen minimalism.
- Structure and comments are parallel to other language snippets, aiding maintainability.
