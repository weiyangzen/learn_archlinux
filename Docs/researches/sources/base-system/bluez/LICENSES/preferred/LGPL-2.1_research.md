# Research: sources/base-system/bluez/LICENSES/preferred/LGPL-2.1

## Purpose
This file contains GNU LGPL v2.1 legal text and SPDX guidance for BlueZ, providing licensing rules intended for libraries where linking flexibility is required relative to full GPL.

## Important Symbols / Config
- `Valid-License-Identifier: LGPL-2.1`
- `Valid-License-Identifier: LGPL-2.1-or-later`
- `SPDX-URL: https://spdx.org/licenses/LGPL-2.1.html`
- `Usage-Guide` differentiates "2.1 only" vs "2.1 or later" SPDX declarations.
- Contains full LGPL sections 0-16 plus adoption appendix for new libraries.

## Dependencies
- Depends on SPDX interpretation of LGPL variants.
- Normatively coupled to GPL concepts (derivative works, source distribution, patent constraints), with LGPL-specific linking exceptions.

## Integration Role
- Acts as BlueZ's reference for components distributed under LGPL-style obligations.
- Supports compliance workflows where libraries may be linked into proprietary or mixed-license binaries under specific conditions.
- Provides authoritative text for audit, packaging notices, and distribution checklists.

## Risks
- Incorrect application of LGPL vs GPL terms can cause under- or over-enforcement of copyleft obligations.
- "or-later" selection introduces version-flexibility decisions that must align with project policy.
- Any local edits to canonical legal wording can invalidate expected SPDX/legal equivalence.

## Study Notes
- The preamble explains strategic reasons for LGPL use (wider adoption via linking) versus GPL.
- Operationally important section is clause 6 (distribution conditions for linked executables).
