# Research: sources/base-system/linux-pam/doc/mwg/html/meson.build

Source group: `group-003697-df5aad7e31c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/doc/mwg/html/meson.build`

### Purpose
Defines Meson build/install logic to transform DocBook/XML input (`xml`) into chunked HTML documentation for linux-pam’s MWG docs, then install the generated outputs as tagged documentation artifacts.

### Important symbols / configuration
- `custom_target('html' variable assignment)`:
  - `input: xml`: upstream XML source(s) provided by surrounding Meson context.
  - `output: name + '.html'`: entry HTML filename derived from `name`.
  - `command`: runs `prog_xsltproc` with DocBook chunking parameters.
  - `install: true`, `install_dir: htmldir`, `install_tag: 'doc'`: installs generated file(s) as docs.
- XSLT params passed via `--stringparam`:
  - `base.dir = meson.current_build_dir()`: output root in build dir.
  - `root.filename = name`: controls top-level output filename.
  - `use.id.as.filename = 1`: section IDs influence chunk filenames.
  - `chunk.first.sections = 1`: first-level sections chunked separately.
  - `section.autolabel = 1` and `section.label.includes.component.label = 1`: numbered/labeled sections.
  - `toc.max.depth = toc_max_depth`: configurable TOC depth.
  - `chunker.output.encoding = UTF-8`: forced encoding.
- `html_stylesheet`: stylesheet/XSL path injected by parent build files.
- `meson.add_install_script(install_html, ...)`: post-install helper to copy/arrange all chunked HTML outputs (not just root file).

### Dependencies
- Build-time tools/vars expected from parent scope:
  - `prog_xsltproc`, `install_html`, `xml`, `name`, `toc_max_depth`, `html_stylesheet`, `htmldir`.
- Functional dependency on XSLT/DocBook toolchain behavior (`xsltproc` chunking semantics).

### Integration role
- Sits in docs pipeline: converts XML manuals into navigable multi-page HTML.
- `install_tag: 'doc'` lets packaging/install flows include/exclude docs cleanly.
- `add_install_script` likely handles multi-file chunk output that `custom_target` metadata alone may not fully install.

### Risks / caveats
- Hidden coupling to outer Meson definitions; this file is not standalone.
- `--nonet` blocks network fetches: good for reproducibility, but builds fail if stylesheets/entities are not local.
- Chunked output means many files; incorrect `install_html` behavior could miss assets/pages.
- `root.filename` / ID-based filenames may change if source IDs change, affecting downstream links.

### Study notes
- To fully understand install behavior, inspect definition of `install_html` and where `html_stylesheet`/`toc_max_depth` are set.
- Check whether additional resources (CSS/images) are installed elsewhere; this file only shows HTML generation/install hook.

