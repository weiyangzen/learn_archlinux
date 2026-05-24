# Research: sources/desktop/gtk/docs/reference/meson.build

Source group: `group-010413-0c6a6af1971f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/docs/reference/README.md`

### Purpose
Contributor guide for GTK documentation in `docs/reference`, covering both:
- API reference generated from source-code doc comments
- Freestanding Markdown chapters for conceptual docs

It explains authoring syntax/style and how `gi-docgen` + introspection metadata produce cross-linked HTML docs.

### Important Symbols / Configuration
- Link references:
  - `[contributing] -> ../../CONTRIBUTING.md`
  - `[gi-docgen] -> gi-docgen project`
  - `[coding] -> ../CODING-STYLE.md`
  - `[gi-annotations] -> GI annotations docs`
- Canonical doc-comment patterns shown for:
  - Functions (`gtk_foo_set_bar`)
  - Types (`GtkFoo`)
  - Signals (`GtkFoo::signal-name`)
  - Properties (`GtkFoo:property-name`)
  - Actions (`GtkFoo|action-name`)
- Style rules that matter for tooling correctness:
  - Argument names must match declaration/definition/docs
  - First method arg should be `self` (new code)
  - Explicit ownership/nullability/direction annotations
  - Explicit stanzas for signals/properties even if introspectable

### Dependencies
- `gi-docgen` for documentation generation
- GObject Introspection annotations consumed by bindings/doc tools
- GTK build/docs tree conventions (chapter sources in `docs/reference/gtk`)

### Integration Role
Acts as the policy/spec for doc contributions, aligning contributor behavior with:
- GTK coding/documentation conventions
- Machine-readable GI metadata requirements
- Build-time doc generation expectations

### Risks
- Incorrect or missing annotations can break language-binding expectations and doc quality.
- Naming mismatches between code and doc stanzas can create invalid/ambiguous docs.
- Documentation examples include minor textual/syntax issues (e.g., typo in prose, suspicious `/**c` in Actions example) that may confuse contributors if copied verbatim.

### Study Notes
- This file is normative process guidance, not build logic.
- Most “correctness” guidance here is about interoperability with introspection/doc tooling, not prose style alone.
- Follow linked upstream references for full rule surface (`CONTRIBUTING`, GNOME doc guidelines, GI annotations).


## `sources/desktop/gtk/docs/reference/meson.build`

### Purpose
Top-level Meson entry for GTK reference docs build orchestration.

### Important Symbols / Configuration
- `toml_conf = configuration_data()` + `toml_conf.set('version', meson.project_version())`
  - Prepares versioned config payload (likely consumed by subdir doc generation steps).
- `gidocgen = find_program('gi-docgen', required: get_option('documentation'), native: true)`
  - Resolves `gi-docgen` only when docs are requested.
- `gidocgen_common_args`:
  - `--quiet`
  - `--no-namespace-dir`
  - plus `--fatal-warnings` when `werror` is enabled.
- `docs_dir = gtk_datadir / 'doc'`
  - Output/docs install root.
- Guard:
  - if `documentation` enabled but `build_gir` disabled -> hard error (`API reference requires introspection.`)
- Delegation:
  - `subdir('gdk')`, `subdir('gsk')`, `subdir('gtk')`

### Dependencies
- Meson options: `documentation`, `werror`
- Introspection pipeline: `build_gir`
- External tool: `gi-docgen`
- Downstream per-namespace Meson files in `gdk/gsk/gtk`

### Integration Role
Central gatekeeper for whether and how API docs are built; enforces that doc generation is coupled to introspection and propagates common `gi-docgen` behavior to component doc builds.

### Risks
- Enabling docs without GIR support fails the build (intentional but can surprise packagers/CI configs).
- `--fatal-warnings` under `werror` can turn doc-quality warnings into hard CI failures.
- Missing `gi-docgen` on native build machine blocks doc builds when `documentation=true`.

### Study Notes
- This file defines policy and shared setup; real generation commands likely live in the `gdk/gsk/gtk` subdir Meson files.
- Useful entry point for diagnosing “docs not building” in CI: check `documentation`, `build_gir`, `werror`, and `gi-docgen` availability first.

