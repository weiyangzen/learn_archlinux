# Research: sources/desktop/gnome-shell/gobject-linter.toml

Source group: `group-010198-24dcb4207f74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/.editorconfig`
- **Purpose:** Repository-wide formatting policy for editors.
- **Important config:** Global `utf-8`, `lf`, spaces, trim trailing whitespace; `indent_size` overridden by file type (`*.js`=4, C headers/sources and most build/UI/shell files=2).
- **Dependencies:** Consumed by EditorConfig-compatible tooling/editors only.
- **Integration role:** Keeps style consistent with GNOME Shell mixed-language tree (C, JS, Meson, XML/UI, shell scripts).
- **Risks:** Auto-format drift if contributors’ editors ignore EditorConfig; mixed indent widths can cause accidental churn when files are misclassified.
- **Study notes:** Aligns with likely coding-style docs; useful baseline before running linters/format-sensitive CI checks.

### `sources/desktop/gnome-shell/.git`
- **Purpose:** Declares this directory as a Git submodule working tree.
- **Important config:** `gitdir: ../../../.git/modules/sources/desktop/gnome-shell`.
- **Dependencies:** Parent repository’s `.git/modules/...` metadata.
- **Integration role:** Binds GNOME Shell source snapshot into a larger mono-repo/research workspace.
- **Risks:** Broken relative path or missing module metadata makes Git operations fail inside submodule.
- **Study notes:** Treat history/state as submodule-managed, not standalone repo state.

### `sources/desktop/gnome-shell/.gitattributes`
- **Purpose:** Git behavior overrides for specific files.
- **Important config:** `package-lock.json -diff` disables textual diff display.
- **Dependencies:** Git attributes engine.
- **Integration role:** Prevents noisy lockfile diffs in reviews.
- **Risks:** Harder to inspect lockfile changes unless explicitly requested with alternate tooling.
- **Study notes:** SPDX headers indicate file metadata licensing is CC0-1.0.

### `sources/desktop/gnome-shell/.gitignore`
- **Purpose:** Excludes generated/build/editor/cache artifacts from version control.
- **Important config:** Ignores local build outputs (`subprojects/*`, `.buildconfig`, `.eslintcache`, `node_modules`, `__pycache__`, swap/backup files).
- **Dependencies:** Git ignore rules.
- **Integration role:** Keeps repo clean during Meson, JS tooling, and subproject workflows.
- **Risks:** Broad ignore patterns can hide unintentionally important files if names overlap.
- **Study notes:** Includes `po/gnome-shell.pot` and workbench paths, signaling translation and input-method tooling generation.

### `sources/desktop/gnome-shell/.gitlab-ci.yml`
- **Purpose:** Full GitLab CI/CD pipeline definition for linting, build, test, docs, packaging, and deploy.
- **Important symbols/config:** Multi-template `include`; staged pipeline (`pre-review`→`deploy`); guard rules in `.pipeline-guard`; canonical image `MUTTER_CI_IMAGE`; artifact path `TARBALL_ARTIFACT_PATH`.
- **Dependencies:** GNOME/freedesktop CI templates, Fedora images, Meson, Mutter checkout/install scripts, GJS/ESLint tools, Coverity upload, Flatpak templates.
- **Integration role:** Enforces commit quality (`ci-fairy`), JS/C style checks, build/test correctness, dist tarballs, docs pages publishing, nightly Flatpak, toolbox image maintenance.
- **Risks:** Template/API drift in external includes; mixed distro versions (`MUTTER_CI_IMAGE` Fedora 44 vs FDO distro 43) can cause subtle mismatches; `allow_failure` jobs may hide regressions; many conditional rules can make pipeline behavior non-obvious.
- **Study notes:** `build` depends on building/installing Mutter first; tests run in fresh Meson dir; dist/docs/pages paths show expected output topology.

### `sources/desktop/gnome-shell/.jscheckignore`
- **Purpose:** Placeholder for syntax-check ignore list.
- **Important config:** Empty file (no ignore patterns).
- **Dependencies:** `gjs-check-syntax` tooling if it reads this file.
- **Integration role:** Currently implies default behavior/no explicit exclusions.
- **Risks:** If checks become too broad, lack of ignores may increase false positives or runtime.
- **Study notes:** CI already scopes JS checks via job scripts and ESLint config, reducing need here.

### `sources/desktop/gnome-shell/COPYING`
- **Purpose:** License text distribution file.
- **Important config:** GNU GPL v2 terms, with “version 2 or later” usage referenced elsewhere.
- **Dependencies:** Legal/compliance process, downstream packagers.
- **Integration role:** Governs redistribution/modification obligations and warranty disclaimer.
- **Risks:** Any mismatch between file headers and declared project licensing can create compliance ambiguity.
- **Study notes:** Core legal reference used by `README.md` license section.

### `sources/desktop/gnome-shell/README.md`
- **Purpose:** Project overview and contributor-facing entrypoint.
- **Important symbols/config:** Support policy (current + previous stable + development series), bug-reporting expectations, extension triage requirement, contribution guidance, docs/API links.
- **Dependencies:** GNOME infrastructure links (GitLab issues/MRs, handbook, Matrix, Discourse, release calendar, API docs).
- **Integration role:** Defines social/process contract around code changes and issue quality; points to build/debug/style docs.
- **Risks:** External links can drift; process text may lag actual maintainer practices.
- **Study notes:** Explicitly discourages issue tracker for general support; design-team alignment required for major UX changes.

### `sources/desktop/gnome-shell/config.h.meson`
- **Purpose:** Template for generated `config.h` feature macros from Meson probes/options.
- **Important symbols/config:** `GETTEXT_PACKAGE`, `VERSION`, `PACKAGE_VERSION`; feature flags like `HAVE_NETWORKMANAGER`, `HAVE_PIPEWIRE`, `HAVE_SYSTEMD`, `HAVE_XWAYLAND`, `HAVE_POLKIT_AUTOCLEANUP`, libc/header capability macros.
- **Dependencies:** Meson `configure_file()` and `configuration_data()` population in `meson.build`.
- **Integration role:** Bridges build-time detection to C preprocessor conditionals in source.
- **Risks:** Duplicate `HAVE_FDWALK` entries and minor comment typo (“fi”) indicate maintenance noise; macro naming must stay synchronized with source guards.
- **Study notes:** Contains both optional integration flags and low-level platform probes.

### `sources/desktop/gnome-shell/eslint.config.js`
- **Purpose:** ESLint flat config for JS code quality and docs snippet linting behavior.
- **Important symbols/config:** Base `eslint-config-gnome` recommended + jsdoc presets; global ignore list (build/docs/src/subprojects); stricter custom rules (`consistent-return`, `prefer-const`, `eqeqeq`, jsdoc requirements).
- **Dependencies:** `@eslint/config-helpers`, `globals`, `eslint-config-gnome`, CI scripts invoking ESLint.
- **Integration role:** Primary JS static-analysis policy for `js/**`, shell tests, unit tests, extensions app subproject, and temporary doc snippets.
- **Risks:** Large ignores (notably `src`) may leave portions unchecked by ESLint; per-path global overrides can mask real issues if paths expand.
- **Study notes:** Distinct globals for GJS/i18n functions and Jasmine indicate mixed runtime/testing environments.

### `sources/desktop/gnome-shell/gnome-shell.doap`
- **Purpose:** DOAP metadata document describing project identity, governance contacts, and endpoints.
- **Important symbols/config:** Project name/description/homepage/support/download/bug DB; languages (`JavaScript`, `C`); listed authors and maintainers.
- **Dependencies:** RDF/DOAP consumers (project directories, metadata harvesters).
- **Integration role:** Public metadata for ecosystem indexing and project discovery.
- **Risks:** Staleness risk for maintainer/contact data and descriptive text.
- **Study notes:** Long description emphasizes building from VCS over tarballs.

### `sources/desktop/gnome-shell/gobject-linter.toml`
- **Purpose:** Configuration for GObject-focused linting conventions.
- **Important symbols/config:** Legacy style for `property_enum_convention` and `property_switch_exhaustiveness`; custom readable/writable flag lists (`ST_PARAM_*`).
- **Dependencies:** GObject linter tool (external to this snippet).
- **Integration role:** Encodes project-specific property API conventions, likely for C object definitions.
- **Risks:** `legacy` mode may preserve historical patterns at cost of stricter modern checks.
- **Study notes:** `ST_PARAM_*` flags imply tight coupling to Shell toolkit property macros.

### `sources/desktop/gnome-shell/meson.build`
- **Purpose:** Top-level build orchestration for GNOME Shell and optional subprojects.
- **Important symbols/config:** Project `version: 50.1`; hard `mutter_api_version = '18'`; dependency version floors (`gio>=2.86`, `gjs>=1.87.1`, `mutter>=50.0`, etc.); option-gated features (`networkmanager`, `camera_monitor`, `systemd`, `extensions_*`, `tests`, `gtk_doc`, `man`).
- **Dependencies:** Meson modules (`fs`, `gnome`, `i18n`), C compiler probes, Mutter ABI packages, GNOME stack libraries, subproject `gvc`, dependency/subproject `libshew`, optional `extensions-tool`/`extensions-app`.
- **Integration role:** Central contract for feature detection, compile flags, generated config header, subdir inclusion (`data/js/src/po/tests/docs`), post-install schema/icon cache updates, dist scripts, and build summaries.
- **Risks:** Tight coupling to Mutter API/versioning can break on mismatch; feature probes and optional paths increase matrix complexity; duplicated `HAVE_FDWALK` set call suggests minor technical debt; many warning-as-error flags may expose toolchain variance issues.
- **Study notes:** Tests only added when both `tests` option and `have_xwayland` are true; portal helper hard-requires NetworkManager; extensions subprojects must version-match main project via `assert`.

### `sources/desktop/gnome-shell/meson.options`
- **Purpose:** Declares configurable Meson build options and defaults.
- **Important symbols/config:** Boolean options with defaults: `camera_monitor=true`, `extensions_tool=true`, `extensions_app=true`, `gtk_doc=false`, `man=true`, `tests=true`, `networkmanager=true`, `portal_helper=true`, `systemd=true`.
- **Dependencies:** Consumed in `meson.build` via `get_option(...)`.
- **Integration role:** Defines supported feature toggles for packagers, CI variants, and developer builds.
- **Risks:** Some defaults imply non-trivial runtime deps (NetworkManager/systemd/PipeWire paths); disabling interdependent options can trigger configured errors (e.g., portal helper without NM).
- **Study notes:** Option surface is small and mostly feature-gating, not performance-tuning.

