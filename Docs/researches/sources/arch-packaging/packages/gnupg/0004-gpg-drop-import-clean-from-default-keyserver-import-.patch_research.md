# Research: sources/arch-packaging/packages/gnupg/0004-gpg-drop-import-clean-from-default-keyserver-import-.patch

## Purpose
Stop keyserver imports from implicitly performing `import-clean`, preserving additive key retrieval semantics.

## Important Symbols/Config
- Removes `IMPORT_CLEAN` from `opt.keyserver_options.import_options` defaults in `g10/gpg.c`.
- Updates docs in `doc/gpg.texi` default keyserver option list.

## Dependencies
- Keyserver option handling and import cleaning logic.

## Integration Role
Prevents unexpected deletion of locally-held certificate material during key fetch.

## Risks
- Keyrings may retain more stale/duplicate data unless user explicitly opts into cleaning.

## Study Notes
- Motivated by user-surprise bug (`GnuPG-Bug-Id: 4628`).
