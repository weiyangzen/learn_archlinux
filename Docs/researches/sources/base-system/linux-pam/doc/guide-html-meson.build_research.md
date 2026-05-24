# Research: sources/base-system/linux-pam/doc/guide-html-meson.build

Source group: `group-003692-3a5ac8e32be6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/doc/custom-man.xsl.in`

- **Purpose:** XSLT template used to build a customized manpage stylesheet wrapper for Linux-PAM docs.
- **Important symbols/config:**
  - `<xsl:import href="MAN_STYLESHEET"/>` is a placeholder token later replaced with the actual man stylesheet path.
  - Param `vendordir` is externally supplied.
  - `man.string.subst.map.local.pre` injects a string substitution mapping `%vendordir% -> {$vendordir}`.
- **Dependencies:** DocBook/XSL processing (`xsltproc` downstream), namespace `http://docbook.sf.net/xmlns/string.subst/1.0`.
- **Integration role:** Consumed via build-time generation (`custom-man.xsl` from `.in`) so manpage output can embed distro/vendor-specific directory paths.
- **Risks:**
  - If `vendordir` is unset/empty, output may contain blank or incorrect paths.
  - Placeholder replacement for `MAN_STYLESHEET` is string-based; malformed or unexpected path content could break import resolution.
- **Study notes:** Confirm where `%vendordir%` appears in man source templates and how `vendordir` is defined in top-level Meson options.

---

### `sources/base-system/linux-pam/doc/guide-html-meson.build`

- **Purpose:** Defines HTML chunked-doc generation and installation for a guide using Meson `custom_target`.
- **Important symbols/config:**
  - Runs `xsltproc` with `--xinclude`, `--nonet`.
  - Key DocBook params: `base.dir`, `root.filename`, `use.id.as.filename=1`, `chunk.first.sections=1`, section auto-labeling, `toc.max.depth`, UTF-8 output.
  - Installs generated HTML via `meson.add_install_script(install_html, ...)`.
- **Dependencies:** `prog_xsltproc`, `html_stylesheet`, variables `xml/name/toc_max_depth/htmldir`, and shell installer script.
- **Integration role:** Produces distributable multi-page HTML documentation and ensures all chunk files are copied at install time.
- **Risks:**
  - Chunked output may create multiple `.html` files; installation correctness relies on `install-html.sh` wildcard behavior.
  - `--nonet` hard-fails on missing local resources if stylesheet includes external references.
- **Study notes:** Compare with non-chunk HTML path in `guide-meson.build`; verify which guide subdirs include this file and whether both paths are used.

---

### `sources/base-system/linux-pam/doc/guide-meson.build`

- **Purpose:** Core per-guide build pipeline: validate XML, produce text docs, optional PDF, and include HTML sub-build.
- **Important symbols/config:**
  - `guide` derived from source dir name, uppercased; `name = 'Linux-PAM_' + guide`.
  - `toc_max_depth` special-case: `SAG` gets `2`, others `3`.
  - Validation step: `xmllint --relaxng docbook_rng --xinclude --nonet --noent --noout`.
  - TXT path: XML -> HTML-like intermediate via `txt_stylesheet` -> browser conversion with `redir_exe`.
  - PDF path gated by `if prog_fop.found()`: XML -> `.fop` via `pdf_stylesheet`, then Apache FOP to `.pdf`.
  - `subdir('html')` delegates chunked HTML generation.
- **Dependencies:** `fs`, `prog_xmllint`, `docbook_rng`, `prog_xsltproc`, `redir_exe`, `browser`, `prog_fop`, and stylesheets (`txt_stylesheet`, `pdf_stylesheet`).
- **Integration role:** Main documentation build orchestrator for each guide directory (`sag`, `adg`, `mwg`) with install tagging `doc`.
- **Risks:**
  - `run_command(..., check: true)` makes XML validity a hard gate; strict but can block builds on minor markup issues.
  - Uses `--noent` (entity expansion), which can magnify malformed entity problems.
  - TXT generation depends on a browser executable; portability can vary across build environments.
  - PDF generation is optional; doc outputs differ depending on `fop` availability.
- **Study notes:** Trace where `txt_stylesheet/pdf_stylesheet/browser` are defined; verify deterministic outputs across CI environments.

---

### `sources/base-system/linux-pam/doc/index.html`

- **Purpose:** Static landing page linking Linux-PAM guides.
- **Important symbols/config:**
  - Links to `Linux-PAM_SAG.html`, `Linux-PAM_MWG.html`, `Linux-PAM_ADG.html`.
  - Pure static HTML, minimal structure.
- **Dependencies:** Assumes corresponding HTML guide files exist at the same installed location.
- **Integration role:** Installed as top-level doc index (`install_data` in doc `meson.build`), likely entry point for offline docs.
- **Risks:**
  - Uses old-style HTML (unclosed `<p>`, `<center>`), which still renders but is non-modern.
  - Hardcoded filenames can drift if naming conventions change in build scripts.
- **Study notes:** Validate that generated files are single-page vs chunked and that link targets are still accurate with current build configuration.

---

### `sources/base-system/linux-pam/doc/install-html.sh`

- **Purpose:** Install helper for copying all generated `.html` files into Meson install destination.
- **Important symbols/config:**
  - `#!/bin/sh -eu` enforces fail-fast.
  - Computes `MESON_INSTALL_DESTDIR` by stripping prefix: `${MESON_INSTALL_DESTDIR_PREFIX%$MESON_INSTALL_PREFIX}`.
  - Copies `*.html` from build dir to destination via `install -p -m644 -t "$dest"`.
- **Dependencies:** POSIX shell, environment vars from Meson install context, GNU/compatible `install`.
- **Integration role:** Invoked by `meson.add_install_script` to handle multi-file chunked HTML install not covered by single-output target install.
- **Risks:**
  - `*.html` glob fails if no matches under `set -e` semantics in some shells/environments.
  - Path manipulation relies on expected Meson env var values; unusual prefix combinations could miscompute destination.
- **Study notes:** Check Meson version guarantees for these env vars and behavior on BSD/macOS `install` implementations if portability matters.

---

### `sources/base-system/linux-pam/doc/meson.build`

- **Purpose:** Documentation subtree entrypoint: generates customized man stylesheet, installs doc index, and dispatches to doc subdirectories.
- **Important symbols/config:**
  - `custom_target('custom-man.xsl', ...)` uses `sed` to replace `MAN_STYLESHEET` token in `custom-man.xsl.in`.
  - `install_data('index.html', install_dir: htmldir, install_tag: 'doc')`.
  - Exposes `install_html = files('install-html.sh')` for downstream use.
  - Includes subdirs: `man`, `specs`, `sag`, `adg`, `mwg`.
- **Dependencies:** `redir_exe`, `sed`, variable `man_stylesheet`, and Meson subdir structure.
- **Integration role:** Central composition point for the Linux-PAM documentation build/install graph.
- **Risks:**
  - Sed replacement is unescaped string concatenation; unusual characters in `man_stylesheet` path could break substitution.
  - Build assumes all listed subdirectories exist and define compatible Meson fragments.
- **Study notes:** Inspect `doc/man/meson.build` to confirm `custom_man_xsl` consumption path and whether generated file is dependency-wired correctly.

