# Research: sources/multimedia/libcamera/Documentation/feature_requirements.rst

Source group: `group-025340-38563ef30e9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/Documentation/Doxyfile-common.in`
- **Purpose:** Shared Doxygen base template for both public/internal API docs.
- **Important symbols/config:** `PROJECT_*`, `OUTPUT_DIRECTORY`, `STRIP_FROM_PATH`, C++ mapping (`EXTENSION_MAPPING h=C++`), strict warnings (`WARN_AS_ERROR=@WARN_AS_ERROR@`), macro expansion (`MACRO_EXPANSION`, `EXPAND_ONLY_PREDEF`), Graphviz (`HAVE_DOT=YES`), custom aliases (`context`, `threadbound`, `threadsafe`).
- **Dependencies:** Doxygen 1.9.5+ behavior, build-time substitution (`@...@` vars), generated headers in `@TOP_BUILDDIR@`, CSS assets (`doxygen-awesome-css`), Graphviz `dot`.
- **Integration role:** Central doc policy file included by `Doxyfile-public.in` and `Doxyfile-internal.in`; enforces consistent filtering, styling, and preprocessing.
- **Risks:** Exclusion patterns are fragile to path/layout changes; `EXCLUDE_SYMBOLS` with globs (`std::*`, `*::details`) may hide useful API accidentally; placeholder substitution failures can break docs silently.
- **Study notes:** This file defines “what counts as documented source” and heavily shapes API surface visibility.

### `sources/multimedia/libcamera/Documentation/Doxyfile-internal.in`
- **Purpose:** Internal API Doxygen profile.
- **Important symbols/config:** `INTERNAL_DOCS=YES`, `ENABLED_SECTIONS=internal`, `HIDE_UNDOC_* = NO`, wide `INPUT` (includes source + generated headers), targeted `EXCLUDE`, `HTML_OUTPUT=internal-api`, internal tagfile path.
- **Dependencies:** Includes `Doxyfile-common`; depends on Meson-generated docs include path and build tree artifacts.
- **Integration role:** Produces internal API docs and `tagfile.xml` consumed by Sphinx doxylink.
- **Risks:** Explicit `EXCLUDE` list can drift as files move; internal-only docs may unintentionally expose unstable internals if sections/tags are misused.
- **Study notes:** Good source for understanding intended internal/public boundary.

### `sources/multimedia/libcamera/Documentation/Doxyfile-public.in`
- **Purpose:** Public API Doxygen profile.
- **Important symbols/config:** `HIDE_UNDOC_* = YES`, `INTERNAL_DOCS=NO`, dynamic `INPUT` via `${inputs}`, explicit base-class exclusions, `PREDEFINED += __DOXYGEN_PUBLIC__`, `HTML_OUTPUT=public-api`.
- **Dependencies:** Includes `Doxyfile-common`; `${inputs}` is generated externally (via script/build rules).
- **Integration role:** Generates clean public API docs and tagfile for cross-linking from Sphinx.
- **Risks:** Missing/incorrect `${inputs}` yields incomplete public docs; heavy exclusion list may suppress necessary API context.
- **Study notes:** Public docs are intentionally curated rather than “all headers under include/”.

### `sources/multimedia/libcamera/Documentation/binning.svg`
- **Purpose:** Visual explainer for sensor binning behavior used in docs.
- **Important symbols/config:** Large Inkscape-authored SVG with repeated colored pixel blocks (`rect`), many arrow markers, and flow arrows (`path`) indicating readout/subsampling relationships.
- **Dependencies:** Rendered by Sphinx from reStructuredText figure includes.
- **Integration role:** Referenced in `camera-sensor-model.rst` to explain binning conceptually.
- **Risks:** Extremely verbose/generated XML is hard to review/maintain manually; many duplicated marker definitions increase size and merge conflict risk.
- **Study notes:** Treat as generated design asset; edit in Inkscape source workflow, not by hand.

### `sources/multimedia/libcamera/Documentation/camera-sensor-model.rst`
- **Purpose:** Defines libcamera’s abstract camera sensor model and parameterization for sensor configuration.
- **Important symbols/config:** Glossary terms (pixel array, analog crop, binning/skipping, digital crop), pipeline sequence, formulas for downscaling and frame rate, CSI-2 pixel-rate formula.
- **Dependencies:** Figures `sensor_model.svg`, `binning.svg`, `skipping.svg`; conceptual alignment with MIPI CCS spec section cited.
- **Integration role:** Developer-facing model linking app-level config concepts to `CameraSensor`/`SensorConfiguration`.
- **Risks:** Some terminology/typos (`visibile`, analogue/analog mix) and formula interpretation details may cause ambiguity; model may diverge from sensor-specific implementation nuances.
- **Study notes:** Core conceptual document for mapping controls to hardware behavior; verify formulas against implementation and spec when debugging timing/resolution issues.

### `sources/multimedia/libcamera/Documentation/code-of-conduct.rst`
- **Purpose:** Community behavior policy (Contributor Covenant v1.4 adaptation).
- **Important symbols/config:** Pledge/standards/scope/enforcement sections; enforcement contacts and email.
- **Dependencies:** External Contributor Covenant text and FAQ links.
- **Integration role:** Referenced from contribution docs and project governance materials.
- **Risks:** Contact details can become stale; policy version may lag modern covenant revisions.
- **Study notes:** Non-code but operationally critical for contribution workflow and moderation.

### `sources/multimedia/libcamera/Documentation/coding-style.rst`
- **Purpose:** Authoritative coding and documentation style policy for libcamera C++ codebase.
- **Important symbols/config:** Linux kernel style + selected Google C++ guide rules, naming conventions, include ordering (11-group hierarchy), C++20 caveats, ownership model (`unique_ptr`/`shared_ptr` rules), error-handling strategy, Doxygen doc rules, tooling (`clang-format`, `utils/checkstyle.py`, hooks).
- **Dependencies:** `.clang-format`, `utils/checkstyle.py`, git hooks, external style references (kernel, Google, Chromium ownership rules).
- **Integration role:** Governs review expectations and code acceptance quality bar.
- **Risks:** Large policy surface can be inconsistently applied; style/tooling false positives acknowledged; mixed-source style rules may create interpretation conflicts.
- **Study notes:** Key reference for patch preparation; include-order and ownership sections are especially actionable for avoiding review churn.

### `sources/multimedia/libcamera/Documentation/conf.py.in`
- **Purpose:** Sphinx build configuration template.
- **Important symbols/config:** Extensions (`sphinx.ext.graphviz`, `sphinxcontrib.doxylink`), `graphviz_output_format='svg'`, doxylink tagfile mappings (`doxy-pub`, `doxy-int`), `sphinx_book_theme`, logo path, default light mode context.
- **Dependencies:** Sphinx + listed extensions, generated Doxygen tagfiles, build-time path substitution (`@TOP_BUILDDIR@`, `@CURRENT_SRCDIR@`).
- **Integration role:** Bridges narrative Sphinx docs with Doxygen API docs via cross-links.
- **Risks:** Missing tagfiles/extensions breaks cross-reference resolution; template variables must be substituted correctly by build system.
- **Study notes:** This is the doc-site assembly point tying all documentation systems together.

### `sources/multimedia/libcamera/Documentation/contributing.rst`
- **Purpose:** Contributor onboarding and process guide.
- **Important symbols/config:** Communication channels (mailing list, IRC/Matrix), source and CI locations, issue tracker, patch submission expectations, commit message guidance, DCO requirement with full text.
- **Dependencies:** References `code-of-conduct` and `coding-style`; external links for git-send-email and semver.
- **Integration role:** Entry document for human process around technical contributions.
- **Risks:** External service URLs/processes may change; release policy statements can age.
- **Study notes:** Essential for understanding why project uses mailing-list patch flow and sign-off requirements.

### `sources/multimedia/libcamera/Documentation/feature_requirements.rst`
- **Purpose:** Product-level requirement specification for library capabilities.
- **Important symbols/config:** Requirements for enumeration/hotplug, multi-device/stream behavior, per-frame controls, capability discovery, 3A architecture and sandboxing, V4L2 compatibility via `LD_PRELOAD`, Android HAL v3 compatibility targets.
- **Dependencies:** Assumes Linux camera stack realities (kernel drivers, firmware, IPC, CSI pipelines).
- **Integration role:** High-level north-star for architecture and feature prioritization.
- **Risks:** Some requirements are broad and may be interpreted variably; document includes future-facing and optional (“may”) items that can blur implementation scope.
- **Study notes:** Useful to classify whether code changes are bug fixes vs capability gaps vs roadmap work.

### `sources/multimedia/libcamera/Documentation/gen-doxyfile.py`
- **Purpose:** Generates Doxyfile content from a template plus dynamic input path list.
- **Important symbols/config:** CLI args `-o`, `template`, `inputs*`; uses `string.Template.substitute` and inserts `${inputs}` as escaped multiline list with fixed indentation.
- **Dependencies:** Python 3 stdlib (`argparse`, `os`, `string`, `sys`); build system invokes it.
- **Integration role:** Feeds `Doxyfile-public.in` (and potentially similar templates) with resolved source inputs.
- **Risks:** `substitute()` is strict and throws if template placeholders are missing; fixed 25-space indent is formatting-coupled; no explicit error handling beyond default exceptions.
- **Study notes:** Small but critical glue script in doc generation pipeline.

### `sources/multimedia/libcamera/Documentation/getting-started.rst`
- **Purpose:** Sphinx page that reuses “Getting Started” section from project `README.rst`.
- **Important symbols/config:** `.. include:: ../README.rst` with `:start-after:` and `:end-before:` markers.
- **Dependencies:** Marker comments in `README.rst` must remain stable.
- **Integration role:** Prevents duplication between README and docs site.
- **Risks:** If markers are renamed/removed, build or content extraction breaks.
- **Study notes:** Good DRY pattern; requires disciplined README marker maintenance.

### `sources/multimedia/libcamera/Documentation/index.rst`
- **Purpose:** Main Sphinx documentation index and navigation map.
- **Important symbols/config:** Includes `introduction.rst`; defines three toctrees (“For Users”, “For Developers”, “For System Integrators”) and entry order.
- **Dependencies:** All referenced pages must exist (including generated API indices).
- **Integration role:** Top-level information architecture for docs site.
- **Risks:** Broken links/toctree references can fail builds or hide sections from nav.
- **Study notes:** Fast way to understand project documentation taxonomy and audience split.

### `sources/multimedia/libcamera/Documentation/install-doxygen.sh`
- **Purpose:** Post-install rearrangement script for Doxygen outputs.
- **Important symbols/config:** Uses `MESON_INSTALL_DESTDIR_PREFIX`, first arg as doc subdir, remaining args as API doc dirs; removes `html/<dir>` then moves `<dir>` under `html/`.
- **Dependencies:** Meson install environment and expected Doxygen output layout.
- **Integration role:** Normalizes installation tree so generated public/internal API docs land under final HTML root.
- **Risks:** Uses `rm -r` without safety checks; absent dirs can error; spaces in dir names are not robustly handled; no `set -e`/trap for partial failures.
- **Study notes:** Deployment-time glue; worth hardening if packaging failures appear.

