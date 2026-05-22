# Research: sources/base-system/bluez/LICENSES/dual/Apache-2.0

## Purpose
Provides the repository’s canonical Apache License 2.0 text under `LICENSES/dual/`, plus SPDX-oriented usage guidance for when this license may be referenced in source headers.

## Important Symbols / Config
- `Valid-License-Identifier: Apache-2.0`: Declares the SPDX token backed by this file.
- `SPDX-URL: https://spdx.org/licenses/Apache-2.0.html`: External SPDX reference URI.
- `Usage-Guide`: Project compliance constraints:
  - Do not use Apache-2.0 alone for GPL-2.0 compatibility cases.
  - Only use in dual-license contexts with a GPL-2.0-compatible alternative.
  - Dual expression must use `OR`.
  - Header tag format: `SPDX-License-Identifier: Apache-2.0` (as part of dual expression when applicable).
- `License-Text`: Full Apache License 2.0 legal terms (Sections 1-9).

## Dependencies
- Depends on SPDX identifier conventions for license scanners and policy tooling.
- Depends on contributor adherence to repository licensing rules.
- No runtime/build dependency.

## Integration Role
- Legal artifact consumed by compliance workflows and by maintainers selecting SPDX headers.
- Supports dual-license declaration patterns in BlueZ source files.
- Lives in `LICENSES/dual/`, signaling intended use with alternative license options.

## Risks
- Compliance risk if contributors use `Apache-2.0` without the required dual-license `OR` expression.
- Policy drift risk if file guidance and repository-wide licensing rules diverge.
- Scan/reporting risk if SPDX headers in code do not match this documented usage model.

## Study Notes
- Operationally, the short `Usage-Guide` block is the key project-specific content.
- The remainder is standard Apache-2.0 text and should remain verbatim for tooling/legal consistency.
