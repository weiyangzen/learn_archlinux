# Research: sources/desktop/qtbase/src/3rdparty/iaccessible2/REUSE.toml

Source group: `group-013994-7f99b8fcc8e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/iaccessible2/REUSE.toml`

### Purpose
Defines REUSE-compliant licensing metadata for the bundled `iaccessible2` third-party subtree in QtBase, so files can inherit SPDX copyright and license information consistently.

### Important Symbols / Configuration
- `version = 1`: REUSE spec file format version.
- `[[annotations]]`: Declares an annotation block.
- `path = ["**"]`: Applies to all files under this directory tree.
- `precedence = "closest"`: Nearest matching annotation wins if multiple apply.
- `SPDX-FileCopyrightText`:
  - Sun Microsystems (2000, 2006)
  - IBM Corporation (2006)
  - Linux Foundation (2007, 2010, 2012, 2013), including trademark notice text.
- `SPDX-License-Identifier = "BSD-3-Clause"`: Declares BSD 3-Clause license for annotated scope.

### Dependencies
- Depends on REUSE/SPDX tooling conventions (e.g., scanners that parse `REUSE.toml`).
- No runtime/code dependency; compliance metadata only.

### Integration Role
- Supports repository-wide license auditing and legal traceability for the `3rdparty/iaccessible2` import.
- Ensures files without per-file SPDX headers still resolve to a declared license/copyright.

### Risks / Caveats
- `path = ["**"]` is broad: if mixed-license files are later added, this could over-apply BSD-3-Clause unless overridden by closer annotations.
- Trademark sentence is embedded in copyright text; tooling/users must treat it as notice text, not license terms.
- Staleness risk if upstream licensing changes and this file is not updated.

### Study Notes
- Verify whether sibling or nested `REUSE.toml` / SPDX headers override this block via `precedence = "closest"`.
- Cross-check with top-level `LICENSES/` and third-party attribution docs to confirm consistency.

