# Group Research: group-000450-5845ce4a14ce (worker slot 31)

## Scope summary
This group covers two legal license source files under `sources/arch-packaging/packages/iptables/LICENSES/`. The set represents packaging-time compliance assets rather than executable code: one permissive 0BSD reference (implemented via symlink) and one full copyleft GPL-2.0-only reference.

## Group-level integration notes
- These files support redistribution/compliance obligations in Arch packaging flows.
- Mixed-license presence suggests package content may include components under different upstream licensing terms.
- Reliability of license discovery depends on path stability, filename conventions, and intact canonical text.

## Per-file docs written
- `Docs/researches/sources/arch-packaging/packages/iptables/LICENSES/0BSD.txt_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/LICENSES/GPL-2.0-only.txt_research.md`

## Risks observed across group
- Symlink-based license path can break silently if target changes.
- Editing canonical license text introduces legal/compliance risk.
- SPDX filename/content mismatches can confuse automated scanners.
