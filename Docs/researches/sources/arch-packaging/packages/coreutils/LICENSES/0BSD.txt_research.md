# Research: sources/arch-packaging/packages/coreutils/LICENSES/0BSD.txt

## Purpose
This file provides the 0BSD license text associated with the Arch Linux `coreutils` packaging source tree. It is used as legal/provenance material for redistributed packaging artifacts.

## Important Symbols / Config
- No code symbols or runtime configuration are defined.
- Contains standard 0BSD grant and warranty disclaimer language.
- Copyright notice: `Copyright Arch Linux Contributors`.

## Dependencies
- Manifest path `sources/arch-packaging/packages/coreutils/LICENSES/0BSD.txt` is a symlink to `../LICENSE`.
- Effective content source resolves to `sources/arch-packaging/packages/coreutils/LICENSE`.
- Consumed by packaging/compliance workflows that gather license files.

## Integration Role
- Acts as a canonical legal text endpoint under the `LICENSES/` subtree, matching expected directory conventions for license discovery.
- Symlink indirection reduces duplication by reusing the package-level `LICENSE` file while exposing a per-license filename.

## Risks
- Symlink dependency risk: if `../LICENSE` is renamed, moved, or removed, this path becomes broken and downstream compliance tooling may miss license text.
- Content drift risk: edits to the shared target file affect all symlinked references, which can unintentionally alter declared license text across contexts.

## Study Notes
- File type observed as UTF-8 text through the symlinked path.
- `lstat` metadata for this manifest path indicates a symbolic link (`target: ../LICENSE`, link size 10 bytes).
- Resolved text length was 646 bytes, matching manifest expectations for the license content.
