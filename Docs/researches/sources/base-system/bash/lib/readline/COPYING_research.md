# Research: sources/base-system/bash/lib/readline/COPYING

## Purpose
Contains the full GNU General Public License v3 text used to license the bundled Readline sources in this tree. It is the legal baseline for redistribution/modification terms.

## Important Symbols / Config
- No code symbols; this is policy/legal text.
- Key legal sections present: definitions, source/object conveyance rules, anti-circumvention clause, patent clauses, warranty disclaimer, liability limitation.

## Dependencies
- Referenced by all GPL-licensed source headers in this directory (they point readers to this license text).
- Operationally tied to project distribution/release packaging, not runtime.

## Integration Role
Acts as compliance anchor for the Readline subtree included inside Bash sources. Build/install scripts and downstream distributors rely on it for licensing obligations.

## Risks
- If removed or altered in distribution artifacts, compliance and redistribution risk becomes high.
- Contributors may misread obligations around object-code distribution and corresponding source if this file is omitted from release bundles.

## Study Notes
- Version is GPLv3 (June 29, 2007), not LGPL.
- Includes explicit "How to apply" appendix and strong no-warranty terms.
- Patent and anti-Tivoization sections are relevant when shipping binaries in constrained devices.
