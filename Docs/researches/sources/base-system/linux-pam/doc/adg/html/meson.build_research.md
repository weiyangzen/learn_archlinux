# Research: sources/base-system/linux-pam/doc/adg/html/meson.build

Source group: `group-003694-fc250037f180`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/doc/adg/html/meson.build`

### Purpose
Defines Meson build/install logic for generating chunked HTML documentation from XML (likely DocBook-style) using `xsltproc`, then running a post-install helper script.

### Important symbols and configuration
- `custom_target('html')`:
  - `input: xml`
  - `output: name + '.html'`
  - `command`: invokes `prog_xsltproc` with:
    - `--nonet` (no network fetches)
    - `--xinclude` (process XInclude)
    - XSLT string params:
      - `base.dir = meson.current_build_dir()`
      - `root.filename = name`
      - `use.id.as.filename = 1`
      - `chunk.first.sections = 1`
      - `section.autolabel = 1`
      - `section.label.includes.component.label = 1`
      - `toc.max.depth = toc_max_depth`
      - `chunker.output.encoding = UTF-8`
    - `html_stylesheet`
    - `@INPUT@`
  - `install: true`, `install_dir: htmldir`, `install_tag: 'doc'`
- `meson.add_install_script(...)`:
  - Runs `install_html` with args:
    - build dir
    - `htmldir`
    - `html` target output
  - tagged as `doc`.

### Dependencies
- Build-time variables/tools defined elsewhere:
  - `xml`, `name`, `prog_xsltproc`, `toc_max_depth`, `html_stylesheet`, `htmldir`, `install_html`.
- External tool dependency: `xsltproc`.

### Integration role
- Part of Linux-PAM documentation pipeline (`doc/adg/html`).
- Produces installable HTML artifacts and adds a custom install step, likely to move/copy chunked outputs beyond Meson’s default single-output install behavior.

### Risks / caveats
- Reliance on externally defined variables; misconfiguration upstream breaks target.
- Chunked output behavior may produce multiple files while target declares one primary output (`name + '.html'`), so install correctness depends on `install_html` script.
- `--nonet` improves reproducibility/security but fails if stylesheet/XML expects remote resources.
- Output path uses current build dir; path assumptions in `install_html` must match.

### Study notes
- Follow where `xml`, `name`, `html_stylesheet`, and `install_html` are set to understand full doc generation flow.
- Inspect `install_html` script to confirm how chunked pages/assets are collected and installed.
- Compare with sibling doc format build files (e.g., man/pdf) for consistency in install-tagging and reproducibility controls.

