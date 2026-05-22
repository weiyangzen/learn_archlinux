# Research: sources/arch-packaging/packages/openssh/LICENSES/0BSD.txt

## Purpose
This file provides the 0BSD-style license text used in the Arch Linux OpenSSH packaging subtree. It grants broad rights (use, copy, modify, distribute) and includes a full warranty and liability disclaimer.

## Important Symbols / Config
- File path: `sources/arch-packaging/packages/openssh/LICENSES/0BSD.txt`
- On disk, this entry is a symlink to `../LICENSE`.
- Copyright line: `Copyright Arch Linux Contributors`
- Grant clause: permission without fee for any purpose.
- Disclaimer clause: software provided "AS IS" with no warranty; excludes liability for damages.

## Dependencies
- Legal/packaging dependency: consumed by package metadata and compliance tooling that expects a 0BSD license artifact in `LICENSES/`.
- Filesystem dependency: relies on the target file `sources/arch-packaging/packages/openssh/LICENSE` because `0BSD.txt` is a symlink.

## Integration Role
- Acts as a canonical license reference within the package source tree.
- Supports distribution and auditing workflows where license files are enumerated from `LICENSES/`.
- The symlink setup helps avoid duplicate legal text while still satisfying expected filename conventions.

## Risks
- Symlink fragility: if `../LICENSE` is moved/renamed, this path breaks and license checks may fail.
- Text drift risk: if the linked target is edited incorrectly, legal terms may no longer match intended 0BSD wording.
- Encoding/quote style differences (smart quotes in “AS IS”) could affect strict text-matching tools.

## Study Notes
- File size observed: 646 bytes.
- Content matches short permissive 0BSD-style grant + disclaimer pattern.
- In repository maintenance, verify both symlink validity and exact license text when updating packaging assets.
