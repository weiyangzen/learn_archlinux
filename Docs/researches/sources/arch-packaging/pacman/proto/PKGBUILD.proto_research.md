# Research: sources/arch-packaging/pacman/proto/PKGBUILD.proto

## Purpose
Baseline PKGBUILD template for packaging a single, versioned source release into one Arch package.

## Important Symbols and Configuration
- Core identity and release fields: `pkgname`, `pkgver`, `pkgrel`, optional `epoch`.
- Metadata and policy arrays: `arch`, `license`, `groups`, dependencies, options, backup, conflicts/provides/replaces.
- Source/authenticity controls: `source`, `sha256sums`, `validpgpkeys`, `noextract`.
- Optional hooks: `install` scriptlet path and `changelog` path.
- Lifecycle functions: `prepare()`, `build()`, `check()`, `package()` using configure/make/install flow.

## Dependencies
- Generic GNU-style build toolchain assumption (`patch`, `configure`, `make`).
- Execution environment is `makepkg`, which interprets variables/functions and emits package metadata.

## Integration Role
Serves as the canonical starter file for standard Arch packages and as a reference baseline for specialized templates (split or VCS).

## Risks and Footguns
- Placeholder values (`VERSION`, empty arrays) must be replaced; otherwise resulting package is invalid or low quality.
- `sha256sums=()` with empty values is incomplete and fails integrity checks unless populated.
- `prepare()/build()/check()/package()` hardcode a conventional source layout; non-autotools projects require edits.

## Study Notes
- This template demonstrates full PKGBUILD field surface in one location.
- Compare against split/VCS templates to understand what changes for multi-output and live-source packaging models.
