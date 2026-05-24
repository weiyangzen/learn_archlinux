# Research: sources/graphics/xserver/doc/dtrace/Xserver-DTrace.xml

Source group: `group-022349-ea63d81bdb71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/doc/dtrace/.gitignore`

**Purpose**
- Ignores generated documentation artifacts in this subdirectory so only source inputs stay versioned.

**Important symbols/configuration**
- Patterns: `*.html`, `*.pdf`, `*.ps`, `*.txt`, `*.db`.
- Covers outputs produced by DocBook toolchain targets (HTML/PDF/PS and cross-reference DB files).

**Dependencies**
- Indirectly tied to whatever build rules emit these extensions (see `meson.build` in same directory).

**Integration role**
- Keeps doc build outputs out of Git status/diffs during local builds and CI artifact generation.

**Risks**
- Broad `*.txt` could hide intentionally added hand-written text files in this directory.
- Broad `*.db` could hide non-generated DB-like files if later introduced.

**Study notes**
- Cross-check ignored extensions against Meson targets to ensure ignore list matches actual generated outputs and does not overreach.

---

### `sources/graphics/xserver/doc/dtrace/Xserver-DTrace.xml`

**Purpose**
- Authoritative DocBook documentation for the X server’s DTrace/SystemTap USDT provider: probe catalog, argument semantics, and usage examples.

**Important symbols/configuration**
- DocBook article ID: `Xserver-DTrace`; release string uses entity `&xserver.version;`.
- External entity include: `/xserver/doc/xml/xserver.ent`.
- Core probe groups documented:
  - Request: `request-start`, `request-done`
  - Event: `send-event`
  - Client lifecycle: `client-connect`, `client-auth`, `client-disconnect`
  - Resource lifecycle: `resource-alloc`, `resource-free`
  - Input API: `input-event`
- Argument typing/decoding guidance:
  - Strings via `copyinstr()`
  - Pointer buffers via `copyin()`
  - Protocol decode references to `X11/Xproto.h` and extension headers.
- Includes runnable DTrace/SystemTap script examples and expected output samples.

**Dependencies**
- DocBook XML 4.3 DTD and X.Org doc entity file.
- Runtime observability stack assumptions in examples:
  - DTrace USDT provider naming (`Xserver*`, `Xserver$1`)
  - SystemTap marker consumption.
- Protocol header references from `xorgproto` for request/event decoding.

**Integration role**
- Serves as developer/operator-facing contract for probe names and arg layout.
- Supports generated installed docs (HTML/PDF/PS) used by downstream packagers and users.
- Complements source-level instrumentation by documenting stable observability surface.

**Risks**
- Potential doc/code drift: probe names/arg ordering/types may diverge from instrumentation implementation over time.
- Platform-specific details (Solaris zones, macOS versions, older URLs) may age and confuse current Linux-centric users.
- Example scripts depend on correct pointer/string handling; misuse can yield invalid or unsafe tracing output.

**Study notes**
- Verify current probe definitions in source (`include/dix`/USDT provider files) against this table for drift.
- Validate whether all listed probes are still emitted in modern Xorg builds.
- If updating docs, prioritize canonical links (some `dtrace.org`/historic URLs may be stale).

---

### `sources/graphics/xserver/doc/dtrace/meson.build`

**Purpose**
- Meson rules to build and install DTrace documentation from `Xserver-DTrace.xml` into multiple formats and generated cross-reference DBs.

**Important symbols/configuration**
- Build gate: `if build_docs`; PDF/PS gated by `if build_docs_pdf`.
- Base doc stem: `basename = 'Xserver-DTrace'`.
- HTML target via `xmlto` + stylesheet `xorg-xhtml.xsl`, format `xhtml-nochunks`.
- PDF/PS loop via `xmlto` + `xorg-fo.xsl`, `--with-fop` for each format.
- OLink DB generation loop (`.html.db`, `.pdf.db`) via `xsltproc` with:
  - `collect.xref.targets=only`
  - `olink.base.uri=basename.format`
- Install location/tag:
  - `get_option('datadir') / 'doc/xorg-server'`
  - `install_tag: 'doc'`
- Uses shared search flags and doc paths:
  - `docs_xmlto_search_flags`, `docs_xslt_search_flags`
  - `doc_stylesheet_srcdir`, `doc_sgml_path`.

**Dependencies**
- Toolchain binaries: `xmlto`, `xsltproc`, and FO backend (`fop`) for PDF/PS path.
- X.Org stylesheet and SGML/DocBook database assets referenced via Meson variables.
- Meson options `build_docs`, `build_docs_pdf`, and standard `datadir`.

**Integration role**
- Hooks this doc into the repository-wide docs build/install pipeline.
- Produces both human-readable docs and `.db` target databases for inter-document linking in X.Org doc ecosystem.

**Risks**
- Missing external tools/stylesheets cause build failures when docs are enabled.
- Database file naming/URI params must stay aligned with actual installed filenames or cross-doc links break.
- Absolute/packaging path assumptions in referenced DB docs (`masterdb.*.xml`) can fail in atypical build environments.

**Study notes**
- Check top-level Meson config for where `xmlto/xsltproc` and doc path vars are discovered/validated.
- Confirm whether `build_docs` defaults differ across distro builds; this affects whether docs are continuously validated in CI.
- Validate generated `.db` files are still consumed by current X.Org doc linking flow.

