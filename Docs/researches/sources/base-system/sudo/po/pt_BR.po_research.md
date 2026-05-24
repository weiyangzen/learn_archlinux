# Research: sources/base-system/sudo/po/pt_BR.po

Source group: `group-008389-3a72447bfb67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/po/pt.mo`
- **Purpose**: Compiled gettext catalog for Portuguese (`pt`) used at runtime by `sudo`.
- **Important symbols/config**: Binary includes translated `msgid/msgstr` pairs, metadata headers (`Project-Id-Version: sudo-1.9.18b1`, `Plural-Forms: nplurals=2; plural=(n != 1);`), and many `%` format placeholders.
- **Dependencies**: Generated from `pt.po` via gettext tooling (`msgfmt`); consumed by `sudo`/libintl at runtime.
- **Integration role**: Ships localized CLI/help/errors without requiring source `.po` parsing on target systems.
- **Risks**: Placeholder integrity is critical (`%s`, `%d`, `%zu`, etc.); any mismatch in source `.po` becomes a runtime i18n bug in this binary.
- **Study notes**: Treat as build artifact; review correctness primarily in `pt.po`, then regenerate/validate `.mo`.

## `sources/base-system/sudo/po/pt.po`
- **Purpose**: Source Portuguese translation catalog for `sudo` strings.
- **Important symbols/config**:  
  - Header metadata: `sudo-1.9.18b1`, `POT-Creation-Date: 2025-10-05`, `Plural-Forms: nplurals=2; plural=(n != 1);`.  
  - Strong source mapping (`#: src/...`) gives direct linkage to `sudo` code paths.
- **Dependencies**: Upstream POT template, gettext toolchain, and `sudo` source string IDs.
- **Integration role**: Canonical editable locale source; compiled into `pt.mo` for packaging/runtime.
- **Risks**: Visible quality issues/typos likely user-facing:
  - `cpmando` (for “comando”) appears in policy-related messages.
  - `linna %u` typo.
  - `segurnaça` typo in SELinux context strings.
  - Any format-string drift would be high risk (needs automated `msgfmt -c` checks).
- **Study notes**: Prioritize spell/consistency pass plus format-check CI for this locale.

## `sources/base-system/sudo/po/pt_BR.mo`
- **Purpose**: Compiled Brazilian Portuguese runtime catalog.
- **Important symbols/config**: Binary metadata indicates `Project-Id-Version: sudo 1.9.17rc1`, `Plural-Forms: nplurals=2; plural=(n > 1);`.
- **Dependencies**: Built from `pt_BR.po`; loaded by gettext at runtime.
- **Integration role**: Runtime localization for `pt_BR` users.
- **Risks**: Version appears older than `pt`/`ro` streams (1.9.17rc1 vs 1.9.18b1), suggesting possible untranslated newer strings or drift.
- **Study notes**: Confirm coverage against current POT and rebuild after sync.

## `sources/base-system/sudo/po/pt_BR.po`
- **Purpose**: Source Brazilian Portuguese translations.
- **Important symbols/config**:
  - Header shows `sudo 1.9.17rc1`, `POT-Creation-Date: 2025-06-08`.
  - Plural rule: `nplurals=2; plural=(n > 1);`.
  - Includes translator note about lowercase “opções:” in help output.
- **Dependencies**: gettext/POT updates and upstream sudo msgids.
- **Integration role**: Editable translation source compiled into `pt_BR.mo`.
- **Risks**:
  - Likely lagging template version versus other locales in this batch.
  - Minor wording/grammar rough edges are present; still, main technical risk is placeholder correctness and missing newer msgids.
- **Study notes**: Run merge/update (`msgmerge`) against latest POT, then `msgfmt -c` and fuzzy/untranslated review.

## `sources/base-system/sudo/po/ro.mo`
- **Purpose**: Compiled Romanian runtime catalog.
- **Important symbols/config**: Contains `sudo 1.9.18b1` metadata and Romanian plural rule (`nplurals=3; ...`).
- **Dependencies**: Built from `ro.po` and consumed by gettext runtime.
- **Integration role**: Enables Romanian CLI/help/errors in packaged `sudo`.
- **Risks**: Any source placeholder mismatch propagates into this binary; Romanian has many `%`-formatted diagnostics.
- **Study notes**: Validate against `ro.po` with strict format checks before release.

## `sources/base-system/sudo/po/ro.po`
- **Purpose**: Source Romanian translation catalog with substantial translator commentary/history.
- **Important symbols/config**:
  - Header: `sudo 1.9.18b1`, `POT-Creation-Date: 2025-10-05`.
  - Plural rule: `nplurals=3; plural=(n==1 ? 0 : (n==0 || (n%100 > 0 && n%100 < 20)) ? 1 : 2);`.
  - Rich inline notes explain translation choices.
- **Dependencies**: Upstream POT, gettext toolchain, sudo source references.
- **Integration role**: Primary editable Romanian source; compiled to `ro.mo`.
- **Risks**:
  - **High**: `msgid "unable to get group list"` maps to `msgstr "nu se poate obține lista de grup %s"` (extra `%s` placeholder not in source), which can cause format-check/runtime issues.
  - Some stylistic/terminology inconsistencies due to heavy manual edits/comments.
- **Study notes**: Fix placeholder parity first, then run automated validation and a focused terminology consistency pass.

## `sources/base-system/sudo/po/ru.mo`
- **Purpose**: Compiled Russian runtime catalog.
- **Important symbols/config**: Metadata shows `sudo 1.9.18b1`, Russian plural rule (`nplurals=3; ...`), and full translated runtime strings.
- **Dependencies**: Generated from a corresponding `ru.po` (not included in this work item) and used by gettext at runtime.
- **Integration role**: Runtime localization artifact for Russian users.
- **Risks**: Without the `.po` in this item, source-level review is limited; `.mo` correctness depends on upstream `.po` placeholder and translation quality.
- **Study notes**: Pair this artifact review with `ru.po` source validation in a follow-up chunk (especially format specifier parity and stale/fuzzy entries).

