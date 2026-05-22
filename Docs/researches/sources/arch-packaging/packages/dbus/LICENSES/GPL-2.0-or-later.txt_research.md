# Research: sources/arch-packaging/packages/dbus/LICENSES/GPL-2.0-or-later.txt

## Purpose
Contains the GNU General Public License version 2 text, used for `GPL-2.0-or-later` licensing in the dbus package license set.

## Important Symbols / Config
- Header marker: `GNU GENERAL PUBLIC LICENSE Version 2, June 1991`.
- Core compliance sections:
  - Sections 1-3: conditions for source/object distribution.
  - Section 2(b): derivative works must be licensed as a whole under GPL terms.
  - Section 3: source-offer and corresponding source requirements.
  - Section 4: automatic termination on non-compliant copying/modification/distribution.
  - Sections 11-12: no warranty and limitation of liability.
- File naming includes `-or-later`, but embedded text is GPLv2 body; "or later" interpretation comes from project notices, not from modified license body text.

## Dependencies
- Legal dependency for GPL-governed package content.
- Interfaces with packaging metadata and downstream redistribution policies.

## Integration Role
- Canonical legal text in the dbus `LICENSES` bundle for redistribution/auditing.
- Supports tooling that validates inclusion of full GPL terms with shipped artifacts.

## Risks
- Misalignment risk if package metadata says `GPL-2.0-or-later` but component notices are actually `GPL-2.0-only`.
- Operational risk for redistributors if Section 3 source obligations are not met.

## Study Notes
- Standard unmodified GPLv2 text with "How to Apply" appendix included.
- Strong copyleft and source-delivery conditions are the major practical constraints.
