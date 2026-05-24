# Research: sources/virtualization-containers/libvirt/docs/go/libvirtxml.rst

Source group: `group-029546-c9706215a7bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/docs/go/libvirt.rst`

**Purpose**
- Landing doc page for the Go API package `libvirt.org/go/libvirt`.
- Communicates migration from legacy package path to Go modules + semver without API behavior change.

**Important symbols / configuration**
- RST meta `:go-import:` declares canonical import path and VCS source:
  `libvirt.org/go/libvirt git https://gitlab.com/libvirt/libvirt-go-module.git`.
- States binding model: CGo wrapper over native libvirt API with near 1:1 concept mapping.
- Canonical references:
  native libvirt API docs for behavior and `pkg.go.dev/libvirt.org/go/libvirt` for Go-specific details.

**Dependencies**
- Conceptual dependency on native libvirt C API and CGo toolchain.
- Documentation dependency on external links (Go, CGo, semver, Go modules, pkg.go.dev, GitLab).

**Integration role**
- Part of generated Go docs set (paired with `libvirtxml.rst` and wired by `docs/go/meson.build`).
- Serves as migration/signpost doc for consumers updating import paths.

**Risks**
- Drift risk if “fully compatible” claim diverges from real module behavior.
- External URL/link rot risk.
- Reader confusion if native API docs and Go-specific docs diverge in examples or edge-case semantics.

**Study notes**
- Treat this as a high-level compatibility/migration statement, not an API reference.
- Verify package evolution and tags in the linked module repo when doing version-sensitive work.

---

## FILE: `sources/virtualization-containers/libvirt/docs/go/libvirtxml.rst`

**Purpose**
- Landing doc page for `libvirt.org/go/libvirtxml`, focused on XML marshal/unmarshal structs used by libvirt APIs.
- Announces replacement of legacy `libvirt.org/libvirt-go-xml` with module/semver-based path.

**Important symbols / configuration**
- RST meta `:go-import:`:
  `libvirt.org/go/libvirtxml git https://gitlab.com/libvirt/libvirt-go-xml-module.git`.
- Scope definition: annotated Go struct types for parsing and formatting libvirt XML documents.
- Points to `pkg.go.dev/libvirt.org/go/libvirtxml` for Go-specific behavior.

**Dependencies**
- Depends on libvirt XML schema/domain concepts (indirectly via struct definitions).
- External documentation links (Go, semver, Go modules, pkg.go.dev, GitLab).

**Integration role**
- Companion page to `libvirt.rst` in Go docs section.
- Helps users split concerns: runtime API bindings (`libvirt`) vs XML document modeling (`libvirtxml`).

**Risks**
- Compatibility claim can become stale if XML structs lag schema changes.
- Ambiguity risk: “original package compatibility” may hide subtle tag/field behavior changes across versions.

**Study notes**
- Use this page as entry-point context; rely on package docs/source for exact struct/tag behavior.
- In research, cross-check XML schema evolution against module release versions.

---

## FILE: `sources/virtualization-containers/libvirt/docs/go/meson.build`

**Purpose**
- Build/install script for Go documentation pages under libvirt docs.
- Converts RST sources to HTML, then applies shared XSLT post-processing and installs output.

**Important symbols / configuration**
- `docs_go_files = ['libvirt', 'libvirtxml']` defines source list.
- `docs_rst2html5_gen.process(rst_file)` performs RST→HTML intermediate generation.
- `html_xslt_gen` map entries carry per-page metadata (`name`, `file`, `source`, `href_base`).
- XSLT `custom_target` parameters:
  `pagesrc`, `builddir`, `timestamp`, `link_href_base`, `asset_href_base`, `edit_href_base`, `--nonet`, `site_xsl`.
- Install path: `html_xslt_gen_install_dir = docs_html_dir / 'go'`.
- Explicit maintenance warning: keep XSLT block in sync with `docs/meson.build`.

**Dependencies**
- Meson build system primitives (`foreach`, `custom_target`).
- Toolchain vars expected from parent build context:
  `docs_rst2html5_gen`, `xsltproc_prog`, `site_xsl`, `page_xsl`, `docs_timestamp`, `docs_html_dir`.
- External network-independent XSLT execution via `xsltproc --nonet`.

**Integration role**
- Integrates Go docs into the broader docs pipeline and web install artifacts:
  appends to `install_web_deps` and `install_web_files`.
- Uses shared XSLT conventions to keep page chrome/metadata consistent with rest of site.

**Risks**
- Sync risk with duplicated XSLT logic in `docs/meson.build` (explicitly called out).
- Adding a new Go doc requires updating `docs_go_files`; omission silently excludes pages.
- Hardcoded `edit_href_base` to GitLab master path may become stale if default branch/path changes.

**Study notes**
- For doc additions, follow existing list-driven pattern and verify install registration.
- If refactoring docs build, centralize duplicated XSLT block to reduce drift risk.

