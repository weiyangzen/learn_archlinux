# Research: sources/base-system/bluez/LICENSES/preferred/GPL-2.0

## Purpose
This file provides GNU GPL v2 reference text for BlueZ license management, including both SPDX variants (`-only` and `-or-later`) and usage instructions for choosing the correct source header tag.

## Important Symbols / Config
- `Valid-License-Identifier: GPL-2.0`
- `Valid-License-Identifier: GPL-2.0-only`
- `Valid-License-Identifier: GPL-2.0-or-later`
- `SPDX-URL: https://spdx.org/licenses/GPL-2.0.html`
- `Usage-Guide` gives explicit SPDX tag choices depending on "only" vs "or later" intent.
- Includes full GPLv2 terms plus "How to Apply These Terms to Your New Programs" appendix.

## Dependencies
- Depends on SPDX schema and downstream tooling interpreting GPL selector variants correctly.
- Legally references Free Software Foundation stewardship/versioning behavior.

## Integration Role
- Canonical GPLv2 legal source for BlueZ's licensing corpus.
- Enables consistent notice generation and license audit mapping in packaging/release workflows.
- Informs whether components can be redistributed under strict copyleft constraints.

## Risks
- Source integrity issue detected: literal text `1:w` appears inside the license body (line 187 in this workspace copy). This is atypical for canonical GPL text and may indicate accidental editor artifact insertion.
- Mislabeling between `GPL-2.0-only` and `GPL-2.0-or-later` can produce materially different downstream licensing obligations.
- License text drift versus SPDX canonical content can trigger compliance disputes.

## Study Notes
- File is predominantly standard GPLv2 text with metadata preamble.
- Practical focus for reviewers: confirm artifact-free canonical wording and correct SPDX selector usage in source headers.
