# Research: sources/multimedia/gstreamer/subprojects/gst-python/gst-python.doap

Source group: `group-025128-48c0f66a608c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-python/COPYING`

**Purpose**
- Declares project licensing under GNU LGPL 2.1 and defines redistribution/modification terms.
- Serves as the legal baseline for source, binary, and linked-distribution use of `gst-python`.

**Important symbols/configuration**
- License scope pivots on definitions of “Library”, “work based on the Library”, and “work that uses the Library”.
- Key operational clauses: Sections 2 (modifications), 4/6 (object/executable distribution obligations), 8 (termination on violation), 15/16 (no warranty/liability).

**Dependencies**
- Not code-level dependencies; legal dependency for all downstream packaging/distribution workflows.

**Integration role**
- Governs how distros, app vendors, and integrators can ship gst-python and linked executables, including reverse-engineering allowance for debugging modified library behavior (Section 6).

**Risks**
- Compliance risk if distributors ship binaries without required corresponding source/object/relink materials.
- Mixing with incompatible proprietary license terms can block lawful redistribution.

**Study notes**
- For engineering decisions, Section 6 is the most practical part for plugin/app shipping.
- Treat this file as authoritative over README summaries when compliance questions conflict.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-python/README.md`

**Purpose**
- High-level project description and quick-start for build/use.
- Clarifies that gst-python adds Pythonic overrides plus non-introspectable GStreamer fundamental types.

**Important symbols/configuration**
- Core usage path: `import gi`, `gi.require_version('Gst', '1.0')`, then `from gi.repository import GObject, Gst`.
- Notes extra imports (e.g., `GstApp`, `GstVideo`) for library-specific APIs.

**Dependencies**
- Build/runtime prerequisites listed: `gstreamer core`, `gst-plugins-base`, `pygobject`, `glib`.
- Python 3 only.

**Integration role**
- Developer-facing entry point for local builds (`meson`, `ninja`) and runtime behavior of GI overrides.

**Risks**
- README’s dependency list is broad; exact enforced versions/options are in `meson.build`.
- Distro package command (`apt build-dep`) is Debian-specific and not portable.

**Study notes**
- Use this for conceptual orientation; consult Meson files for authoritative build constraints (minimum Python, feature toggles, paths).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-python/gst-python.doap`

**Purpose**
- DOAP/RDF metadata describing project identity, repository, issue tracker, maintainers, and release history.

**Important symbols/configuration**
- Project identifiers: name/shortname/homepage/license/programming-language.
- Large `<release>` history including recent entries (`1.29.1`, `1.28.0`) and legacy `0.10/0.8` series.
- Maintainer records (`Wim Taymans`, `Edward Hervey`).

**Dependencies**
- Consumed by tooling/ecosystem that ingests DOAP metadata (project catalogs, release indexers, archival systems).

**Integration role**
- Non-build metadata artifact; supports discoverability, historical traceability, and external automation around releases.

**Risks**
- Contains stale/legacy URLs (`http` links, old branch names like `master`), and duplicated `1.1.90` release block.
- Metadata drift is possible vs actual build version in `meson.build`.

**Study notes**
- Treat as historical and ecosystem metadata, not as source of truth for current build/runtime constraints.
- Useful for timeline analysis and release cadence research.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-python/meson.build`

**Purpose**
- Primary build orchestration for gst-python: dependency resolution, Python ABI/library detection, config header generation, subdir composition, and dev environment setup.

**Important symbols/configuration**
- Project/versioning: `project(... version: '1.29.1.1')`, `gst_req = '>= major.minor.0'`, `api_version = '@major.0'`.
- Hard dependencies: `gstreamer-1.0`, `gstreamer-base-1.0`, `gstreamer-analytics-1.0`, `gmodule-no-export-2.0`, `pygobject-3.0 >= 3.8`.
- Python gating: rejects Python `<3.0` and `<3.7`; uses `python-exe` option.
- Dynamic Python library resolution logic via `INSTSONAME`/`LDLIBRARY`/fallback naming and platform suffixes (`so/dylib/dll`).
- Config outputs: `config.h` with `PY_LIB_FNAME`, `GST_API_VERSION`, `PLUGINDIR`.
- Feature gating: `plugin` and `tests` options; plugin subdirs skipped for static default library.
- Dev UX: `meson.add_devenv({'PYTHONPATH': meson.current_source_dir()})` enables local override loading.

**Dependencies**
- Meson modules: `python`, `fs`, `pkgconfig`.
- Platform-sensitive dependency behavior (Linux/macOS/Windows; cross-build path shortcut).

**Integration role**
- Connects GI overrides (`subdir('gi')`) with optional plugin components and testsuite.
- Aligns gst-python build to the broader GStreamer version line by deriving required GST ABI from project version.

**Risks**
- Strict version coupling may break when mixing gst-python with mismatched GStreamer branches.
- Python shared-library detection can fail on unusual layouts; runtime loading fallback may defer failure to execution time.
- `gstreamer-analytics-1.0` as required dep can reduce portability on minimal installations.

**Study notes**
- If build fails, inspect computed `pylib_fnames/pylib_locs` and `PY_LIB_FNAME` message output first.
- Verify `default_library` and `plugin` feature state before debugging missing plugin artifacts.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-python/meson.options`

**Purpose**
- Declares user-facing Meson configuration knobs for interpreter/path selection and optional components.

**Important symbols/configuration**
- `pygi-overrides-dir` (custom install target for GI overrides).
- `libpython-dir` (manual hint for Python shared library lookup).
- `python-exe` (active interpreter selector, default `python3`); legacy `python` option deprecated to `python-exe`.
- Feature toggles: `tests` and `plugin` (`feature`, default `auto`).

**Dependencies**
- Consumed directly by `meson.build` to alter dependency discovery and subdir inclusion behavior.

**Integration role**
- Main customization surface for packagers/CI to adapt install locations and enable/disable test/plugin builds.

**Risks**
- Misconfigured `python-exe`/`libpython-dir` can produce ABI mismatches or unresolved runtime loading.
- `auto` feature defaults may vary with environment dependency availability, causing non-reproducible build outputs across machines.

**Study notes**
- For deterministic CI, pin `-Dtests=` and `-Dplugin=` explicitly rather than relying on `auto`.
- Use `-Dpygi-overrides-dir` when packaging into nonstandard Python site paths.

