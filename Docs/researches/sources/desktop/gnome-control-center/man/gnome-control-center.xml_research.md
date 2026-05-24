# Research: sources/desktop/gnome-control-center/man/gnome-control-center.xml

Source group: `group-010016-082f2b998655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/man/gnome-control-center.xml`

- **Purpose**: DocBook manpage source for `gnome-control-center(1)`; defines CLI usage, panel entrypoints, options, exit status, and related tools.
- **Important symbols/config**:
  - Command synopsis: `gnome-control-center [OPTION...] [PANEL] [ARG...]`.
  - Panel routing contract: panel name as positional argument, optional extra args for panel-specific targets.
  - Notable panel-specific args:
    - `keyboard`: `typing` / `shortcuts`.
    - `network`: `create-wifi`, `connect-hidden-wifi`, `connect-3g`, `connect-8021x-wifi`, `show-device`, with device object path like `/org/freedesktop/NetworkManager/Devices/0` for some modes.
  - Global options: `--help`, `--version`, `--verbose`, `--list`, `--search <term>`.
- **Dependencies**:
  - Documentation format dependency: DocBook 4.5 DTD.
  - Functional/runtime references: GNOME Settings panels; mentions `gsettings(1)` and `gnome-tweak-tool` as alternative access paths for non-exposed settings.
- **Integration role**:
  - Acts as the canonical user-facing interface spec for control-center invocation.
  - Feeds the manpage build pipeline (converted to `.1` via Meson + xsltproc in sibling `meson.build`).
- **Risks / drift points**:
  - Panel list and sub-arguments can go stale as GNOME panels evolve.
  - Legacy wording/tool naming risk (`gnome-tweak-tool` naming may not match current packaging in some distros).
  - Minor text quality issues (e.g., “and name.” in privacy paragraph) suggest doc maintenance debt.
- **Study notes**:
  - Treat this file as CLI contract documentation, not implementation.
  - For behavior validation, cross-check with actual panel IDs exported by current build and `--list` output.

### `sources/desktop/gnome-control-center/man/meson.build`

- **Purpose**: Builds and installs the generated `gnome-control-center.1` manpage from DocBook XML during Meson build.
- **Important symbols/config**:
  - `xsltproc = find_program('xsltproc', required: false)` + `assert(...)`: explicit hard requirement for doc build.
  - `xsltproc_cmd`: conversion command using DocBook manpage XSL with quiet/suppression params.
  - `output = meson.project_name() + '.1'`: output naming tied to project name.
  - `custom_target(...)`: transforms `<project>.xml` into `<project>.1` and installs to `join_paths(control_center_mandir, 'man1')`.
- **Dependencies**:
  - Build tool: `xsltproc`.
  - Stylesheet source: `http://docbook.sourceforge.net/release/xsl/current/manpages/docbook.xsl`.
  - Meson variables from parent scope: `control_center_mandir`, `meson.project_name()`.
- **Integration role**:
  - Connects documentation source to install artifact in standard man section 1.
  - Ensures docs ship with package installs when build includes docs.
- **Risks / drift points**:
  - Potential reproducibility fragility: stylesheet referenced by URL while `--nonet` is enabled (relies on local XML catalog/package mapping).
  - Hard assert can fail builds in environments missing `xsltproc`.
  - Output/input both tied to project name; project rename impacts man filename and input expectations.
- **Study notes**:
  - Verify distro build environment provides DocBook XSL catalogs compatible with `--nonet`.
  - Check top-level Meson options for doc toggles; this snippet alone enforces requirement once entered.

