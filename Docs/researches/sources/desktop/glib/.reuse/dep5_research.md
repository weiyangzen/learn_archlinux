# Research: sources/desktop/glib/.reuse/dep5

Source group: `group-009732-86c4c7c67828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/.reuse/dep5`

**Purpose**
- REUSE/DEP5 copyright manifest for GLib, mapping file globs to copyright ownership and license terms.
- Documents exceptions where per-file headers are intentionally omitted to avoid test breakage or upstream divergence.

**Important Symbols / Configuration**
- Header metadata:
  - `Format`: Debian machine-readable copyright format 1.0
  - `Upstream-Name`: `GLib`
  - `Upstream-Contact` and `Source`: GNOME GitLab URLs
- Key `Files:` blocks and licenses:
  - Test data globs (`fuzzing/*`, `gio/tests/*`, `glib/tests/*`) → `CC0-1.0`
  - `.gitignore` files → `CC0-1.0`
  - `po/*.po` translations → `LGPL-2.1-or-later`
  - `subprojects/*.wrap` (wrapdb) → `CC0-1.0`
  - `docs/reference/glib/file-name-encodings*.odg` with named authors → `CC0-1.0`
  - Copylib imports:
    - `girepository/cmph/*` → `LGPL-2.1-only or MPL-1.1`
    - `glib/gnulib/*` → `LGPL-2.1-or-later`
    - `glib/libcharset/*` → `LGPL-2.1-or-later`

**Dependencies**
- Depends on REUSE/DEP5 interpretation by compliance tooling.
- References external provenance docs (`README-CMPH-IMPORT.txt`, `glib/gnulib/README`, `glib/libcharset/README`) for imported copylibs.

**Integration Role**
- Central license-compliance index for files that are hard to annotate in-place.
- Helps packaging/audit pipelines classify licensing of tests, generated/simple files, and vendored copylibs without modifying upstream-imported content.

**Risks**
- Glob drift: newly added files may fall outside declared patterns and become unclassified.
- License nuance risk in mixed-license block (`LGPL-2.1-only or MPL-1.1`) if downstream assumes a single license.
- Upstream sync risk: copylib directories can change; manifest may lag unless updated with imports.
- “Too simple to be copyrightable” assumptions may be jurisdiction-sensitive.

**Study Notes**
- DEP5 structure here is exception-driven: most blocks justify why headers are not embedded.
- Distinguish policy categories:
  - Non-copyrightable/simple artifacts (`CC0-1.0`)
  - Multi-author project-contributed translations (`LGPL-2.1-or-later`)
  - Vendored/imported code preserving upstream licensing/provenance.
- If extending this file, keep rationale comments aligned with each `Files:` block to preserve audit traceability.

