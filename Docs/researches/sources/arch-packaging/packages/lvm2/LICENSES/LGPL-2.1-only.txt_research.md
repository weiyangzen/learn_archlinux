# Research: sources/arch-packaging/packages/lvm2/LICENSES/LGPL-2.1-only.txt

## Purpose
This file contains the full GNU Lesser General Public License v2.1 text. It is included to satisfy redistribution/compliance requirements for components in Arch's `lvm2` packaging context that are licensed under `LGPL-2.1-only`.

## Important symbols / config
- License identity: `GNU LESSER GENERAL PUBLIC LICENSE`, `Version 2.1, February 1999`.
- Scope definitions in Section 0 distinguish:
  - `Library`
  - `work based on the Library`
  - `work that uses the Library`
- Key operational obligations:
  - Sections 1-4: source/object distribution terms.
  - Section 6: linking exception conditions and relinkability requirements.
  - Section 10: automatic pass-through licensing to recipients.
  - Sections 15-16: no-warranty and limitation-of-liability clauses.

## Dependencies
- Aligned with `license=('GPL-2.0-only' 'LGPL-2.1-only')` in `sources/arch-packaging/packages/lvm2/PKGBUILD`.
- Used by license/compliance tooling to validate that required full license text is present for LGPL-labeled deliverables.
- Relevant to downstream redistributors linking against `libdevmapper`/related library artifacts.

## Integration role
- Supplies the authoritative legal text corresponding to SPDX `LGPL-2.1-only` in this package tree.
- Supports legal completeness of source package distribution, especially where library linking rights/obligations must be communicated.

## Risks
- Misinterpreting dynamic vs static linking obligations can create redistribution non-compliance.
- If binary distribution omits relinking materials where required (Section 6 paths), downstream compliance risk increases.
- License-version drift risk: this file is strictly `2.1-only`, not "or later".

## Study notes
- The practical compliance hotspot is Section 6 (how executables linked with the library are shipped).
- For packagers, pairing this file with accurate SPDX identifiers in manifests is essential for automated audits.
