# Research: `sources/arch-packaging/pacman/doc/makepkg.conf.5.asciidoc`

## Purpose
Configuration reference for makepkg’s global and per-user settings controlling download agents, toolchain flags, build env, packaging behavior, compression, and privilege elevation.

## Important Symbols / Config
- File precedence: system config + `makepkg.conf.d/*.conf` + user overrides (`$XDG_CONFIG_HOME/...` then `~/.makepkg.conf`)
- Download/VCS tooling: `DLAGENTS`, `VCSCLIENTS`
- Compiler/linker tuning: `CFLAGS`, `CXXFLAGS`, `CPPFLAGS`, `LDFLAGS`, `LTOFLAGS`, debug flags
- Build behavior arrays: `BUILDENV`, `OPTIONS`, `INTEGRITY_CHECK`
- Packaging paths: `PKGDEST`, `SRCDEST`, `SRCPKGDEST`, `LOGDEST`, `BUILDDIR`
- Compression commands/exts: `COMPRESS*`, `PKGEXT`, `SRCEXT`
- Privileged pacman execution wrapper: `PACMAN_AUTH`

## Dependencies
- Consumed by `makepkg`; values can be overridden by `makepkg` CLI/env vars.
- References `PKGBUILD(5)` semantics for option parity.

## Integration Role
Primary policy layer for package build defaults across developers and CI systems.

## Risks
- Misconfigured flags/options can silently produce nonstandard or broken packages.
- Mutually incompatible caching/distributed compile options (e.g., `sccache` with `distcc`/`ccache`).

## Study Notes
- Configuration is sourced shell; syntactic errors or unsafe edits have immediate runtime impact.
