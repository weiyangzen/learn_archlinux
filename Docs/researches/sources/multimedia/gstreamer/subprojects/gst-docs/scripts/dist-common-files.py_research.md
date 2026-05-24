# Research: sources/multimedia/gstreamer/subprojects/gst-docs/scripts/dist-common-files.py

Source group: `group-023955-a5b328647aaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/scripts/RELEASE_README.md`

**Purpose**
- Release-facing README for packaged GStreamer docs artifacts.
- Explains what gets shipped (`html/`, `devhelp/`), storage tradeoffs, and licensing split by content type.

**Important content/config**
- Installation expectation for devhelp docs: `/usr/share/gtk-doc/html/GStreamer-@GST_API_VERSION@/`.
- Packager guidance: `search/` directories are optional and can be removed to reduce unpacked size.
- Licensing matrix is explicit and mixed:
  - Tutorial code: BSD-2 / MIT / LGPL-2.1+ (choice)
  - App manual + plugin writer guide: OPL 1.0
  - Tutorials text: CC-BY-SA-4.0
  - API/design docs: LGPL-2.1+

**Dependencies**
- Conceptual dependency on `devhelp` ecosystem and distro packaging conventions.

**Integration role**
- Operational policy doc for release/packaging pipelines, especially distro maintainers.

**Risks**
- Disk-usage guidance is discretionary; inconsistent packager choices can change offline UX (search visibility).
- Mixed licensing requires downstream packagers to preserve correct license files and notices.

**Study notes**
- Treat as policy/input for packaging scripts and release QA checklists, not as executable logic.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/scripts/dist-common-files.py`

**Purpose**
- Meson dist helper that stages shared release metadata into `MESON_DIST_ROOT`.

**Important symbols/config**
- Inputs: env vars `MESON_DIST_ROOT`, `MESON_BUILD_ROOT`, `MESON_SOURCE_ROOT`, `PWD`; argv `project_version`.
- `major_minor` derived from version for release-notes path selection.
- Module detection via basename of `MESON_SOURCE_ROOT`.
- Special-case modules with custom README: `gst-docs`, `gst-python`, `gstreamer-sharp`.
- Validates release notes:
  - Must contain `### <project_version>`
  - For non-`.0` releases, “The latest … <project_version>” line must exist.
- Generates `RELEASE` from template and rewrites first line based on module.

**Dependencies**
- Python stdlib (`os`, `shutil`, `tempfile`, `sys`; `subprocess` imported but unused).
- Repository layout assumptions: `../../README.md`, `../../release-notes/<major_minor>/...`.

**Integration role**
- Runs during Meson `dist`/release packaging to enforce release-note hygiene and stage canonical files.

**Risks**
- Hard path assumptions break if repo layout changes.
- Uses `assert` for template sanity; optimized Python (`-O`) would skip this check.
- Unused vars/imports (`build_root`, `pwd`, `tmpdir`, `subprocess`) suggest maintenance drift.

**Study notes**
- This script acts as a release gate, not just copier; failures intentionally stop dist creation.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/scripts/gen-changelog.py`

**Purpose**
- Generates GNU-style `ChangeLog` from git history across monorepo and pre-monorepo eras.

**Important symbols/config**
- CLI: `gen-changelog.py GSTREAMER-MODULE [START-TAG] [HEAD-TAG]`.
- `changelog_starts`: hardcoded pre-monorepo anchor commits per module.
- `release_refs`: commit-hash → version map used to inject `=== release X ===` markers.
- Two tag population paths:
  - Monorepo subproject tags (`1.*`, >= `1.19.2`).
  - Pre-monorepo module-prefixed tags (`<module>-*` or core tags).
- Uses `git log` with formatted commit separators and name-only file lists.
- Writes to `MESON_DIST_ROOT/ChangeLog` when dist env exists, else stdout fd.

**Dependencies**
- Python stdlib + `git` CLI availability.
- Requires valid `MESON_SOURCE_ROOT` checkout with expected tag scheme.

**Integration role**
- Release/distribution artifact generation for historical changelog continuity across repo migration boundary.

**Risks**
- Assumes specific tag formats and monorepo transition version (`1.19.2`).
- `job, = [...]`-style unpacking patterns elsewhere not used here, but this script still has brittle assumptions (e.g., module known, tags present).
- Potentially expensive on large histories; relies on `--since` start-tag date heuristics to avoid merged-branch noise.

**Study notes**
- Key logic is boundary handling: post-monorepo path-filtered logs + pre-monorepo root logs stitched together.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/scripts/generate_sitemap.py`

**Purpose**
- Builds/extends sitemap input for documentation by appending library/plugin JSON entries.

**Important symbols/config**
- Args:
  - `--input-sitemap`, `--output-sitemap`, `--markdown-index`
  - `--libs`, `--plugins`
  - `--plugin-configs`, `--lib-configs` (JSON lists)
- `os.pathsep` splitting for `libs/plugins` lists.
- Adds sections:
  - `libs.md` with nested lib json names
  - `gst-index` with nested plugin json names
- Prepends `markdown_index` content to final sitemap body.

**Dependencies**
- Python stdlib only (`argparse`, `json`, `pathlib`, `os`).
- Expects valid JSON config files and non-null `--plugins` string.

**Integration role**
- Build-time sitemap composition for docs navigation/index generation.

**Risks**
- `plugins = plugins.replace(...)` will crash if `--plugins` omitted (`None`).
- Minimal validation/sanitization; empty entries only partially filtered.
- Naming logic auto-appends `.json`, which may hide input mistakes.

**Study notes**
- Functionality is simple but argument null-handling asymmetry (`libs` safe, `plugins` not) is notable.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/scripts/release.py`

**Purpose**
- Produces `gstreamer-docs-<version>.tar.xz` and enforces symbol index update policy across major/minor docs versions.

**Important symbols/config**
- Args: `files`, `version`, `builddir`.
- `OrderedSet` custom implementation used for deterministic union of symbol indices.
- Symbol version gate:
  - Reads `symbols/symbols_version.txt`.
  - If major.minor changed, merges current `symbol_index.json` with build-generated one, writes updates, prints “commit these files”, exits `1`.
- Archive filtering removes duplicate devhelp search/font assets from tar.
- Adds license files and `README.md` into release tarball.

**Dependencies**
- Python stdlib (`tarfile`, `json`, filesystem ops).
- Repository path expectations for symbols and licenses.
- Build output expectation: `hotdoc-private-GStreamer/symbol_index.json`.

**Integration role**
- Final packaging step for docs release, with an intentional manual checkpoint for symbol index lifecycle management.

**Risks**
- Exits non-zero on symbol-version transitions by design; CI/release automation must account for this workflow.
- Custom `OrderedSet` could be replaced by modern stdlib patterns, but currently embedded and critical to merge behavior.
- Tar filter logic is path-fragile if output layout changes.

**Study notes**
- Script combines policy enforcement and artifact production; treat first-run failure on new major.minor as expected behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/scripts/rust_doc_unifier.py`

**Purpose**
- Integrates external Rust API docs into hotdoc-generated GStreamer docs, harmonizing nav/resources/language UX and sitemap behavior.

**Important symbols/config**
- Artifact retrieval:
  - `get_documentation_artifact_url()` queries GitLab pipelines/jobs (`documentation` default; main uses `gstreamer/gstreamer-rs`, job `pages`).
  - Downloads `rustdocs.zip`, extracts (skipping `html.gz`), moves `public` → `<docs>/rust`.
- Structural transforms:
  - Converts rustdoc pages to include hotdoc navbar/resources.
  - Removes native rustdoc toolbar (`remove_rustdoc_settings`).
  - Injects Rust language-menu script and version metadata (`hotdoc-rust-info` meta).
  - Adjusts relative URLs with `?gi-language=rust`.
- Asset integration:
  - Copies local `assets` into docs `assets/rustdoc`.
  - Patches `sitemap-rs-fixer.js` with crate list/renames from stable docs.
  - Appends fixer scripts to `hotdoc-sitemap.html`.
- Parallel processing:
  - `multiprocessing.Pool` over all html files excluding assets and sitemap.

**Dependencies**
- Third-party: `bs4` (BeautifulSoup), `python-gitlab`.
- Stdlib: multiprocessing, pathlib, zip handling, urllib download.
- Network access to `gitlab.freedesktop.org`.
- Assumes specific docs layout (`rust/stable/latest`, `index.html`, hotdoc structures).

**Integration role**
- Post-generation docs unification pipeline step enabling cross-language docs cohesion (C/Python/JS/Rust) in one site.

**Risks**
- Multiple brittle assumptions:
  - GitLab job selection uses single-item unpack (`job, = [...]`) and may fail if 0 or >1 matches.
  - `assert latest_file.exists` uses method object, not call (`exists()`), weakening check.
  - `add_rust_api_menu` removes script from local list, not DOM (`existing_scripts.remove`), likely ineffective.
- Heavy HTML rewriting can break if upstream hotdoc/rustdoc DOM changes.
- Parallel rewrite complexity increases failure surface; failures are counted but processing continues.

**Study notes**
- This is the most complex script in the set: network fetch + filesystem re-layout + DOM surgery + multiprocessing.
- Best read in phases: download/extract, asset prep, per-file transforms, sitemap patching.

