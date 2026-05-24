# Research: sources/graphics/wayland/doc/meson.build

Source group: `group-022242-2899257adada`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland/doc/meson.build`

### Purpose
Top-level Meson logic for building Wayland documentation. It gates docs build behind `-Dlibraries=true`, validates required documentation toolchain versions, checks DocBook manpage stylesheet availability, defines install/output paths, then dispatches to doc submodules (`doxygen`, `publican`, `book`).

### Important Symbols / Configuration
- `get_option('libraries')`: hard prerequisite for docs; fails early if false.
- Tool discovery:
  - `dot = find_program('dot')`
  - `doxygen = find_program('doxygen')`
  - `xsltproc = find_program('xsltproc')`
  - `xmlto = find_program('xmlto')`
  - `mdbook = find_program('mdbook')`
- Version checks:
  - Doxygen must be `>= 1.6.0` (`doxygen --version`)
  - Graphviz Dot must be `>= 2.26.0` (`dot -V`, parsed from `stderr`)
- External stylesheet check:
  - `manpage_xsl = 'http://docbook.sourceforge.net/release/xsl/current/manpages/docbook.xsl'`
  - Verified via `xsltproc --nonet ...`; nonzero exit triggers error.
- Path config:
  - `publican_install_prefix = <prefix>/<datadir>/doc/<project>/Wayland/en-US`
  - `publican_html_dir = 'html'`

### Dependencies
Build-time tools: Graphviz (`dot`), Doxygen, `xsltproc`, `xmlto`, `mdbook`.  
Also relies on DocBook XSL manpages stylesheet being locally resolvable by `xsltproc --nonet` (no network fetch).

### Integration Role
Acts as the documentation orchestration entrypoint in Meson:
- Enforces global build option consistency (`documentation` effectively depends on `libraries`).
- Performs environment/toolchain sanity checks before deeper doc targets run.
- Hands off to specialized subdirectories:
  - `subdir('doxygen')` (API docs)
  - `subdir('publican')` (Publican-based docs/manpages)
  - `subdir('book')` (mdBook content)

### Risks
- Fragile parsing of `dot -V` output (`split('version')[1]`) may break on format/localization changes.
- Uses HTTP URL for stylesheet identity; with `--nonet`, success depends on local catalog/package mapping, which may confuse builders.
- Strict hard-fail behavior means docs build is sensitive to missing tools even if only a subset of docs is needed.
- `xmlto` and `mdbook` are required via `find_program` here, so absence blocks all doc build paths.

### Study Notes
- Check where `-Ddocumentation` is defined and how this file is conditionally entered.
- Inspect downstream `doxygen/`, `publican/`, and `book/` Meson files to map which tool is actually used by each target.
- Verify distro packaging expectations for DocBook XSL catalogs (why `--nonet` check is sufficient).

