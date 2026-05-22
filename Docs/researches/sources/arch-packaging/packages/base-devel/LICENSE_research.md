# Research: sources/arch-packaging/packages/base-devel/LICENSE

## Purpose
Repository-level license grant text for the package content in this directory.

## Important Symbols and Config
- Copyright holder: `Arch Linux Contributors`
- Permission model: permissive grant to use/copy/modify/distribute.
- Warranty disclaimer: software provided "AS IS" with liability exclusion.

## Dependencies
- Interacts with SPDX declarations in `REUSE.toml` (`0BSD`) and metadata in package files.
- Consumed by compliance and redistribution workflows.

## Integration Role
Supplies the legal terms for packaging sources; complements per-file SPDX annotations and supports license scanning tools.

## Risks
- `PKGBUILD`/`.SRCINFO` list `GPL` for package metadata while this file text is permissive (`0BSD` style grant), which can confuse audits if context is not understood.
- Any mismatch between declared SPDX and full license text can create compliance review noise.

## Study Notes
- Text is the canonical short permissive disclaimer format commonly represented as `0BSD`.
- Important to interpret as packaging-repo licensing, not necessarily licensing of every runtime dependency in the meta-package.
