# Research: sources/arch-packaging/devtools/config/makepkg/x86_64_v3.conf.d/rust.conf

## Purpose
Defines Makepkg Rust-language compiler defaults for the `x86_64_v3` devtools profile, with emphasis on stack trace/debuggability via frame pointers and dedicated debug flags.

## Important Symbols / Config
- `RUSTFLAGS="-C force-frame-pointers=yes"`:
  - Forces frame pointers in generated code, improving profiler and unwinder fidelity.
- `DEBUG_RUSTFLAGS="-C debuginfo=2"`:
  - Adds typical Rust debug information level for debug-oriented builds.
- Header hints:
  - `#!/hint/bash` and `shellcheck disable=2034` indicate variable-only config sourcing behavior.

## Dependencies
- Consumed by Arch makepkg config ingestion from `/etc/makepkg.conf.d/...`.
- Relies on `rustc` understanding `-C` codegen flags.
- Effective behavior depends on how package build scripts/environment propagate `RUSTFLAGS` and `DEBUG_RUSTFLAGS`.

## Integration Role
Provides Rust-specific policy in a split configuration model (per-language files) for devtools profile builds. It complements global makepkg settings by adding language-targeted defaults rather than duplicating full toolchain config.

## Risks
- Forcing frame pointers can have runtime overhead in compute-sensitive binaries.
- Only frame-pointer policy is declared in `RUSTFLAGS`; missing explicit hardening/perf knobs here means reliance on other config layers for broader policy.
- If upstream build systems override `RUSTFLAGS`, expected diagnostics/profiling quality may not hold.

## Study Notes
- Compared with the Fortran companion file, this Rust file is intentionally narrower, likely because many Rust defaults and security behaviors are managed elsewhere in the toolchain/config stack.
- The file shows clear separation between baseline runtime policy (`RUSTFLAGS`) and debug augmentation (`DEBUG_RUSTFLAGS`), which is useful for reproducible profile toggling.
