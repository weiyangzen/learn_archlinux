# Research: sources/security/gnutls/gl/override/doc/gendocs_template.diff

Source group: `group-026620-385f1a1afc48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/gl/override/doc/gendocs_template.diff`

### Purpose
This patch updates the `gendocs_template` HTML template used in GnuTLS docs generation to expose API documentation links in addition to existing manuals/tarballs.

### Important symbols / configuration
- Adds a new paragraph: “There is also an API reference manual:”
- Adds two links under `../reference/`:
  - `HTML API Reference Manual (GTK-DOC)` → `../reference/`
  - `DevHelp API Reference Manual (GTK-DOC)` → `../reference/gnutls.devhelp`
- Existing template placeholder machinery remains unchanged (e.g., `%%SCRIPTURL%%`, `%%SCRIPTNAME%%`, size placeholders), so this is a content-only augmentation.

### Dependencies
- Assumes GTK-DOC artifacts are generated and published at:
  - `../reference/index` (directory landing)
  - `../reference/gnutls.devhelp`
- Depends on doc publishing layout matching these relative paths.

### Integration role
- Acts as an override/customization patch in `gl/override/doc`, likely applied to upstream template during source prep/build packaging.
- Improves discoverability of API docs from the generated project docs landing page.

### Risks
- Broken links if GTK-DOC output is not built, renamed, or installed to a different relative location.
- Patch fragility against upstream template drift (context lines from 2007 CVS revision; may fail or require refresh on newer source trees).

### Study notes
- This is a minimal, low-risk UI/docs linkage patch; no code-path or crypto behavior changes.
- Key validation for maintainers: verify final generated page contains working `../reference/` and `.devhelp` links in packaged docs.

