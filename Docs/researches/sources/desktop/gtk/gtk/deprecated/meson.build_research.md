# Research: sources/desktop/gtk/gtk/deprecated/meson.build

Source group: `group-010582-9c622a24aa44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/deprecated/meson.build`

**Purpose**
- Defines two Meson list variables that enumerate GTK deprecated API artifacts:
- `gtk_deprecated_sources`: deprecated `.c` implementation files to compile.
- `gtk_deprecated_headers`: deprecated public/internal `.h` files to expose/install/include in build wiring elsewhere.

**Important Symbols / Configuration**
- `gtk_deprecated_sources` is a curated allowlist of legacy widget/model/rendering code (AppChooser, CellRenderer stack, TreeView stack, shortcuts UI, status/style APIs, etc.).
- `gtk_deprecated_headers` is the corresponding deprecated header surface; includes some dialog/widget headers whose `.c` files are not listed here (likely built in other units or header-only API exposure from this file’s perspective).
- Paths are relative and consistently rooted at `deprecated/`, signaling directory-scoped grouping rather than discovery-by-glob.

**Dependencies (Observed/Implied)**
- Meson build graph depends on these variables being consumed by a parent `meson.build` for target source aggregation and header installation/export.
- File-level dependency is naming/consistency with actual files under `deprecated/` and with any deprecation macro/version policy defined elsewhere in GTK build scripts.

**Integration Role**
- Acts as the manifest boundary for deprecated GTK subsystem compilation.
- Centralizes legacy API inclusion so maintainers can prune or retain deprecations intentionally during release transitions.
- Supports reproducible builds by explicit listing instead of filesystem globbing.

**Risks**
- Source/header drift risk: files can be added/removed in `deprecated/` without updating these arrays.
- Asymmetry risk: headers present without matching sources (or vice versa) can be valid but may hide stale API exposure or dead code if not periodically audited.
- High maintenance surface: long static lists increase merge-conflict probability and accidental omissions during deprecation/removal work.

**Study Notes**
- Cross-check where these variables are consumed (parent `gtk/meson.build`) to confirm compile/install behavior.
- Audit list parity against on-disk `deprecated/` contents and deprecation version guards.
- For migration analysis, cluster entries by subsystem (`Tree*`, `Cell*`, chooser/dialog families) to map legacy feature areas and replacement paths.

