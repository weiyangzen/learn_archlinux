# Research: sources/base-system/bluez/LICENSES/preferred/BSD-2-Clause

## Purpose
This file provides the canonical BSD 2-Clause license template used by the BlueZ license inventory, including SPDX mapping metadata and a boilerplate text body for redistribution conditions and warranty disclaimer.

## Important Symbols / Config
- `Valid-License-Identifier: BSD-2-Clause`
- `SPDX-URL: https://spdx.org/licenses/BSD-2-Clause.html`
- `Usage-Guide` explicitly prescribes `SPDX-License-Identifier: BSD-2-Clause` in source comments.
- Placeholder fields in license body: `<year>` and `<owner>`.

## Dependencies
- Depends on SPDX naming conventions for automated license scanning and compliance tooling.
- Semantically aligned with BSD legal text expected by downstream distribution packaging/compliance processes.

## Integration Role
- Serves as one of BlueZ's preferred license text references under `LICENSES/preferred/`.
- Supports SPDX-first licensing workflows in source files and distribution metadata.
- Used as a static compliance artifact rather than executable code.

## Risks
- Placeholder tokens (`<year>`, `<owner>`) can create compliance ambiguity if copied without replacement in custom licensing contexts.
- Any accidental edits to canonical wording can break legal consistency with SPDX-recognized text.

## Study Notes
- Structure is metadata header plus full legal text; no project-specific clauses were added.
- The file is concise and suitable for quick validation in license-audit pipelines.
