# Research: sources/base-system/coreutils/po/POTFILES.in

Source group: `group-001152-e65b73775adc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/coreutils/po/POTFILES.in](/home/sansha/Github/learn_archlinux/sources/base-system/coreutils/po/POTFILES.in)

**Purpose**
- Defines the gettext extraction manifest: the set of source/header files scanned for translatable strings to build/update Coreutils `.pot`/`.po` catalogs.
- Acts as i18n coverage control for both `lib/` helpers and `src/` command implementations.

**Important symbols / configuration**
- Pure manifest format: one path per line, comments with `#`.
- Two notable comment blocks:
  - “These are nominally temporary...” for many `lib/*` entries.
  - “Package source files” for `src/*` command files.
- No code symbols/functions are defined here; the key configuration is inclusion scope (which files are extracted).

**Dependencies**
- Consumed by gettext tooling (typically `xgettext` via autotools/po rules).
- Indirectly coupled to project layout (`lib/`, `src/`) and build/i18n scripts in `po/`.

**Integration role**
- Central bridge between source tree and localization pipeline.
- Determines which user-facing diagnostics/help strings can appear in translation catalogs.
- Broad command coverage here suggests repository-wide localization intent, not per-command opt-in.

**Risks**
- Drift risk: new source files with translatable strings may be missed if not added.
- False/legacy inclusions can add extraction noise and translator burden.
- Header inclusion (`*.h`) may be necessary but can also produce duplicates or unexpected string contexts if unmanaged.

**Study notes**
- Treat this as an authoritative i18n scope file, not implementation logic.
- For deeper traceability, next checks are the po build rules and generated POT to verify extraction completeness and stale entries.

