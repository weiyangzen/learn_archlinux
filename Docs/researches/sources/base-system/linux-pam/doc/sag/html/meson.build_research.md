# Research: sources/base-system/linux-pam/doc/sag/html/meson.build

Source group: `group-003699-e612c6911894`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/doc/sag/html/meson.build`

**Purpose**
- Defines Meson build/install logic to transform an XML source (`xml`) into chunked HTML documentation for the linux-pam SAG docs.
- Ensures generated docs are installed and tagged as documentation artifacts.

**Important symbols / configuration**
- `custom_target('html', ...)`:
  - `input: xml`, `output: name + '.html'` (both `xml` and `name` are expected to be defined in surrounding Meson scope).
  - Runs `prog_xsltproc` with DocBook/XSL-style params.
- Key XSLT parameters:
  - `base.dir = meson.current_build_dir()`
  - `root.filename = name`
  - `use.id.as.filename = 1` (stable chunk file naming by IDs)
  - `chunk.first.sections = 1` (split early sections into chunks)
  - `section.autolabel = 1`
  - `section.label.includes.component.label = 1`
  - `toc.max.depth = toc_max_depth`
  - `chunker.output.encoding = UTF-8`
- Install behavior:
  - `install: true`, `install_dir: htmldir`, `install_tag: 'doc'`.
- Post-install step:
  - `meson.add_install_script(install_html, meson.current_build_dir(), htmldir, html, install_tag: 'doc')`.

**Dependencies**
- Build toolchain: Meson.
- External processor: `xsltproc` wrapper/program (`prog_xsltproc`).
- Stylesheet variable: `html_stylesheet`.
- Install helper script/program: `install_html`.
- Additional config variables from parent build files: `xml`, `name`, `toc_max_depth`, `htmldir`.

**Integration role**
- Acts as the HTML output stage in the doc pipeline under `doc/sag/html`.
- Couples content transformation (`custom_target`) with packaging/install-time finalization (`add_install_script`) for doc deployment.

**Risks / caveats**
- This file assumes multiple symbols are pre-defined externally; missing definitions will break configuration.
- `--nonet` forbids network fetches, so all XIncludes/stylesheets must be locally available.
- Chunking + ID-based filenames can change output layout/paths if XML IDs change.
- Post-install script behavior is opaque here; failures there may leave partial doc installs.

**Study notes**
- Trace where `xml`, `name`, `html_stylesheet`, `install_html`, and `toc_max_depth` are set to understand full doc build behavior.
- Inspect the install script implementation to see what extra file moves/symlink/index handling it performs.
- If reproducing output differences, focus first on XSL params that affect chunking/labels/TOC depth.

