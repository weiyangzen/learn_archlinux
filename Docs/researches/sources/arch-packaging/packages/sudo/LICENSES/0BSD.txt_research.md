# Research: sources/arch-packaging/packages/sudo/LICENSES/0BSD.txt

## Purpose
Provides the 0BSD-style license text for the Arch Linux `sudo` packaging tree. This file records redistribution and warranty terms for the packaged material and fulfills license-presence requirements in the source layout.

## Important Symbols / Config
- File is a symlink: `sources/arch-packaging/packages/sudo/LICENSES/0BSD.txt -> ../LICENSE`.
- Effective content is the standard permissive grant plus full warranty/liability disclaimer.
- Copyright line: `Copyright Arch Linux Contributors`.

## Dependencies
- Depends on target file `sources/arch-packaging/packages/sudo/LICENSES/../LICENSE` for actual content resolution.
- Consumed by packaging/compliance processes that scan `LICENSES/` trees for auditable license artifacts.

## Integration Role
- Acts as license metadata in the Arch package source tree for `sudo`.
- The symlink strategy avoids duplicated text while keeping expected SPDX-like location naming (`0BSD.txt`) in `LICENSES/`.

## Risks
- Symlink fragility: if `../LICENSE` is moved/removed, this path becomes broken while still appearing present by name.
- Encoding/typography drift: text contains curly quotes in `“AS IS”`; tooling with strict ASCII assumptions could mis-handle comparisons.
- Compliance ambiguity: filename implies `0BSD`, while copyright holder and exact text provenance should remain consistent with package metadata.

## Study Notes
- Local metadata observed: 646 bytes, UTF-8 text, symlink entry.
- Content is short and stable; primary verification point for future audits is symlink target integrity.
