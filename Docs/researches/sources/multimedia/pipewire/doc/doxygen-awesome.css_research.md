# Research: sources/multimedia/pipewire/doc/doxygen-awesome.css

Source group: `group-025521-0611a1cc5650`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/doc/Doxyfile.in`
- **Purpose:** Doxygen template (`configure_file` target) that defines PipeWire docs generation behavior for HTML + manpages.
- **Important config/symbols:** `INPUT=@inputs@`, `FILTER_PATTERNS` for `.c/.h/.md`, `EXTRACT_ALL/STATIC=YES`, `GENERATE_MAN=YES`, `LAYOUT_FILE=@layout@`, `HTML_EXTRA_STYLESHEET=@cssfiles@`, `PREDEFINED` macro list to stabilize parsing.
- **Dependencies:** Doxygen, optional Graphviz `dot` (`HAVE_DOT`), external filter scripts injected by Meson.
- **Integration role:** Central contract between Meson (`doc/meson.build`) and Doxygen runtime; all docs scope, parsing, and rendering knobs terminate here.
- **Risks:** `EXTRACT_ALL=YES` can leak internal API surface into docs if filters/grouping are incomplete; heavy macro preprocessing can silently skew parsed signatures.
- **Study notes:** Check generated `build/.../doc/Doxyfile` first when docs output looks wrong; this template is source-of-truth for effective options.

### `sources/multimedia/pipewire/doc/DoxygenLayout.xml`
- **Purpose:** Customizes Doxygen HTML nav/tab/page layout.
- **Important config/symbols:** `navindex` tabs (Pages, API Reference, Files, Examples), custom user tab “PipeWire Versions” with versioned docs links, graph visibility mostly disabled.
- **Dependencies:** Doxygen layout schema; referenced via `LAYOUT_FILE` in `Doxyfile`.
- **Integration role:** Shapes UX/information architecture of generated site independent of API extraction.
- **Risks:** If Doxygen layout schema changes, elements may be ignored or rendered unexpectedly; duplicated “API Reference” naming across tab types may confuse users.
- **Study notes:** When sidebar/top-nav ordering feels wrong, inspect this file before touching source annotations.

### `sources/multimedia/pipewire/doc/custom.css`
- **Purpose:** PipeWire-specific style overrides layered on top of `doxygen-awesome.css`.
- **Important config/symbols:** Theme color override (`#729fcf`), heading sizing in `.textblock`, nav arrow visibility, word-break behavior for multicol/toc lists.
- **Dependencies:** Doxygen HTML class/id structure and CSS variables exposed by `doxygen-awesome.css`.
- **Integration role:** Final branding/readability pass; loaded after base theme via `HTML_EXTRA_STYLESHEET`.
- **Risks:** Selector drift against future Doxygen HTML changes; light-scheme-only code color overrides can diverge from dark theme quality.
- **Study notes:** Keep this file minimal and intentional; broad selectors here can unexpectedly override base theme behavior.

### `sources/multimedia/pipewire/doc/doxygen-awesome.css`
- **Purpose:** Vendored full UI theme for Doxygen output (layout, typography, components, dark mode, responsive behavior).
- **Important config/symbols:** Extensive CSS variable system (`--primary-color`, spacing, fonts, fragment colors), dark-mode branches, mobile breakpoints, component-specific styling (nav tree, search, memitems, toc, tables, fragments).
- **Dependencies:** Doxygen-generated DOM conventions across multiple versions; optional JS features (dark-mode toggle, copy buttons, tab UI).
- **Integration role:** Primary presentation layer for docs site; `custom.css` only tweaks it.
- **Risks:** Very large, version-sensitive stylesheet; upgrades can regress compatibility with current Doxygen output; contains modern selectors (`:has`) with browser support considerations.
- **Study notes:** Treat as third-party asset; prefer local overrides in `custom.css` over deep edits unless syncing upstream intentionally.

### `sources/multimedia/pipewire/doc/examples.dox.in`
- **Purpose:** Template for a generated examples index page.
- **Important config/symbols:** `@example_ref@` and `@example_doxygen@` placeholders substituted by Meson.
- **Dependencies:** `configure_file` data assembled in `doc/meson.build` from tutorial/example source lists.
- **Integration role:** Bridges source example files into navigable Doxygen page content.
- **Risks:** Placeholder content quality depends entirely on Meson-generated lists/order; missing snippets produce broken refs.
- **Study notes:** For example ordering/content changes, edit Meson list generation, not this template body.

### `sources/multimedia/pipewire/doc/input-filter-h.sh`
- **Purpose:** Header-file Doxygen input filter to improve macro/callback documentation and grouping.
- **Important config/symbols:** Injects synthetic `\file` block and derived `\ingroup`; annotates `*_method`/`*_method_[rvs]` macros with `\copydoc` + `\sa`; strips troublesome SPA attribute macros; emits `\struct` for opaque structs.
- **Dependencies:** Bash + `sed` + `sort` + `uniq`; invoked via `FILTER_PATTERNS` for `*.h`.
- **Integration role:** Critical parse-normalization layer so C macro-heavy APIs appear as coherent docs.
- **Risks:** Regex-based rewriting is fragile; subtle macro pattern changes can silently degrade docs or produce wrong cross-links.
- **Study notes:** When callback macro docs break, validate this filter output directly on affected headers before changing Doxygen settings.

### `sources/multimedia/pipewire/doc/input-filter-md.py`
- **Purpose:** Markdown Doxygen preprocessor adding custom indexing syntax and section reference expansion.
- **Important config/symbols:** Custom directives `@PAR@`, `@IDX@`, `@SECREF@`; `index_key()` normalization; `--index` mode writes `BUILD_DIR/index.json`.
- **Dependencies:** Python3 stdlib (`re`, `json`, `os`); requires `BUILD_DIR` env.
- **Integration role:** Enables cross-page curated index/ref lists beyond stock Markdown+Doxygen behavior.
- **Risks:** Two-phase dependency on generated `index.json`; missing/stale index causes unresolved section refs; key collisions resolved heuristically and may produce ambiguous labels.
- **Study notes:** Understand both flows: `--index` aggregation step and per-file transform step; many ref issues come from index generation inputs.

### `sources/multimedia/pipewire/doc/input-filter.py`
- **Purpose:** C-file Doxygen filter to suppress noisy symbols and inject derived Pulseaudio module option docs.
- **Important config/symbols:** Removes `#define` lines; replaces `@pulse_module_options@` from parsed `pulse_module_options` string; normalizes heading level for `module-*.c`; prepends `/** \privatesection */`.
- **Dependencies:** Python3 stdlib (`re`, `os`, `sys`); applied to `*.c` via Doxygen filter pattern.
- **Integration role:** Keeps implementation docs private by default while still extracting selected structured module docs.
- **Risks:** Regex parsing of C string literals is narrow; unconventional formatting can break option extraction silently.
- **Study notes:** Good target for unit-like golden tests (input C -> filtered output) because behavior is pattern-sensitive.

### `sources/multimedia/pipewire/doc/man-fixup.py`
- **Purpose:** Post-processes Doxygen-generated manpages to fix naming, headers, sections, and key token rendering.
- **Important config/symbols:** Fallback man filename resolution for older Doxygen naming; rewrites `.TH`, `.SH NAME`, optional `.SH DESCRIPTION`; uppercases `.SH` titles; maps `PW_KEY_*`/`SPA_KEY_*` macros to dotted runtime keys.
- **Dependencies:** Python3 stdlib + subprocess `ls`; invoked per manpage by Meson custom targets.
- **Integration role:** Normalizes raw Doxygen man output into install-quality pages with consistent PipeWire metadata.
- **Risks:** Regex-based nroff rewriting can mis-handle edge-case page content; broad `PW_KEY_*` substitution may affect literal examples unexpectedly.
- **Study notes:** If installed manpage formatting regresses, inspect this script output before blaming source markdown.

### `sources/multimedia/pipewire/doc/meson.build`
- **Purpose:** Full docs build orchestration: Doxygen config generation, index generation, HTML docs target, and manpage fixup/install targets.
- **Important config/symbols:** `doxyfile_conf`, `doxygen_env`, optional `dot` detection, curated `extra_docs` ordering, `manpage_docs`, dynamic module manpage list generation, filter script wiring, `index.json` custom target, `pipewire-docs` and per-manpage custom targets.
- **Dependencies:** Meson modules (`fs`), Doxygen, Python, filter scripts, source/header/example lists from broader build context (`pipewire_headers`, `module_sources`, etc.).
- **Integration role:** Single integration hub connecting source inventory, docs preprocessing, theme/layout assets, and installation paths.
- **Risks:** Large implicit coupling to upstream variable lists and file naming conventions; wrong list membership/order directly changes published docs navigation; docs env path overrides (`doc-prefix-value`, `doc-sysconfdir-value`) can desync examples from runtime defaults.
- **Study notes:** Start debugging docs pipeline here: verify generated `Doxyfile`, `index.json`, then `pipewire-docs` target inputs/outputs.

### `sources/multimedia/pipewire/doc/tree.dox`
- **Purpose:** Defines high-level Doxygen group/page ordering for sidebar/API taxonomy.
- **Important config/symbols:** Top-level groups (`api_pw_core`, `api_pw_impl`, `api_pw_util`, `api_pw_ext`, `api_spa`, plus `pw_stream`, `pw_filter`), many `\addtogroup` entries, and explicit `\page` declarations for major docs sections.
- **Dependencies:** Doxygen grouping tags in headers/sources; this file is intentionally first in `extra_docs` ordering.
- **Integration role:** Canonical structure map that controls how API/doc domains are presented to readers.
- **Risks:** Group name drift against source annotations leads to empty/misplaced sections; ordering assumptions rely on Meson keeping this file first.
- **Study notes:** For navigation taxonomy changes, edit here plus matching `\addtogroup` usage in code/docs; treat as IA backbone rather than content page.

