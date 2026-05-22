# Research: sources/arch-packaging/packages/iptables/LICENSES/0BSD.txt

## Purpose
Provides the Zero-Clause BSD (0BSD) license text used in the `iptables` Arch packaging tree for permissive redistribution of covered content.

## Important symbols/config
- Legal grant: unconditional permission to `use, copy, modify, and/or distribute` with or without fee.
- Warranty/liability disclaimer: software is provided `AS IS`; excludes implied warranties and consequential liability.
- Copyright holder line: `Copyright Arch Linux Contributors`.

## Dependencies
- Filesystem dependency: this path is a symlink (`0BSD.txt -> ../LICENSE`) rather than a standalone file.
- Process dependency: packaging/compliance tooling that scans `LICENSES/` relies on this canonical path resolving correctly.

## Integration role
- Acts as one licensing unit inside a multi-license directory (`LICENSES/`) alongside GPL-2.0 text.
- Supports SPDX-style packaging conventions where individual license texts are shipped and discoverable per package source tree.

## Risks
- Symlink fragility: if `../LICENSE` moves or is removed, this path breaks and compliance checks can fail.
- Subtle compliance drift if upstream canonical `../LICENSE` changes without review.

## Study notes
- File metadata: UTF-8 text, 12 lines, 646 bytes.
- This is legal reference content (not executable/config code), but it is operationally relevant to distribution policy and audit tooling.
