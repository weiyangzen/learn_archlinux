# Research: sources/virtualization-containers/libvirt/docs/html/meson.build

Source group: `group-029547-91f7ae34f661`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/docs/html/index.rst`
**Purpose**
- Top-level HTML reference index for libvirt API docs, organized by API domain and special driver/admin APIs.

**Important symbols / configuration**
- Sphinx/ReST structure: title, `.. contents::`, and section groupings (`Main libvirt APIs`, `Error handling`, `Special specific APIs`).
- Hardcoded link targets like `libvirt-libvirt-domain.html`, `libvirt-virterror.html`, `libvirt-libvirt-qemu.html`.

**Dependencies**
- Depends on generated HTML files existing with exact filenames.
- Consumed via `docs_rst2html5_gen.process('index.rst')` in Meson, then post-processed by XSLT.

**Integration role**
- Human-facing landing page that ties together API reference pages produced from XML + XSLT.
- Acts as the navigation contract between doc generation outputs and published site layout.

**Risks**
- Link drift: if generated output names change in build scripts, this index can silently go stale.
- Coverage drift: newly added API groups may be generated but not listed here (or listed but not generated).

**Study notes**
- Keep this file aligned with Meson `output:` lists for API HTML pages.
- Treat it as canonical navigation, not source of API content.

---

## `sources/virtualization-containers/libvirt/docs/html/meson.build`
**Purpose**
- Defines HTML documentation build/install pipeline for libvirt API reference and site pages.

**Important symbols / configuration**
- `index_api_gen` `custom_target(...)`: generates core API HTML from `newapi_xsl + docs_api_xml`.
- Loop over `['admin','lxc','qemu']`: generates driver/admin-specific API pages from per-driver XML variables.
- `docs_html_gen`, `docs_html_dep`, `docs_html_paths`: accumulate generated files/dependencies for install and validation.
- `html_xslt_gen` entry for `index.rst`: `docs_rst2html5_gen` output is transformed by `site_xsl`.
- XSLT params include `builddir`, `timestamp`, `href_base`, and edit URL base (`.../blob/master/`).
- Optional test `check-html` uses `xmllint --nonet --noout` against generated API HTML paths.

**Dependencies**
- Toolchain: `xsltproc_prog`, `xmllint_prog` (when tests enabled), rst2html generator, XSL files (`newapi_xsl`, `page_xsl`, `site_xsl`), API XML inputs.
- Meson variables from outer scope: `docs_*_api_xml`, `docs_builddir`, `docs_html_dir`, `docs_timestamp`, `tests_enabled`.

**Integration role**
- Bridge from API XML + ReST sources to installable website artifacts (`install_web_files`, `install_web_deps`).
- Ensures docs outputs are both built and staged for web install paths.

**Risks**
- Hardcoded `master` in `edit_href_base` may age badly if default branch changes.
- Reproducibility concerns if `docs_timestamp` is variable per build.
- Sync risk with `index.rst`: filenames must remain consistent across both files.
- Validation scope: `xmllint` checks only `docs_html_paths` (API outputs), not necessarily all XSLT-generated pages.

**Study notes**
- When adding/removing API modules, update both `output:` lists and `index.rst` links.
- Keep `--nonet` usage: good for hermetic/safe doc builds.
- Confirm whether generated `index.html` should also be lint-validated in CI.

