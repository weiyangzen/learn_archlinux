# Research: sources/base-system/sudo/po/sk.po

Source group: `group-008390-2551f9e1c288`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/po/ru.po`
- **Purpose**: Russian gettext catalog for sudo user-facing/runtime messages.
- **Important symbols/config**: Standard PO header (`Project-Id-Version: sudo 1.9.18b1`, `POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-10-08`, `Plural-Forms` for Russian with 3 forms), extensive `c-format` entries, and `#~` obsolete history.
- **Dependencies**: Depends on gettext tooling (`msgfmt`, `msgmerge`) and msgids emitted by sudo sources (`src/*`, `lib/util/*` references).
- **Integration role**: Source-of-truth translation file that should compile to `ru.mo` and ship with locale data.
- **Risks**: Large surface area increases placeholder/terminology drift risk; some wording quality issues are visible; stale `#~` entries can hide churn.
- **Study notes**: Good baseline for current sudo 1.9.18-era strings; use as reference for modern message set when comparing older locales.

## `sources/base-system/sudo/po/sk.mo`
- **Purpose**: Compiled Slovak message catalog (binary `.mo`) for runtime lookup.
- **Important symbols/config**: Embedded metadata shows older lineage (`sudo 1.8.16b1`, 2016 revision, Slovak plural rule with 3 forms).
- **Dependencies**: Generated from a `.po` file via gettext; consumed by libc/gettext at runtime.
- **Integration role**: Runtime artifact, not source-edit target.
- **Risks**: Binary is hard to review/diff; appears older than modern 1.9.18 catalogs, so feature-string coverage likely lags.
- **Study notes**: For changes, edit `sk.po` then regenerate; treat `.mo` as build output.

## `sources/base-system/sudo/po/sk.po`
- **Purpose**: Slovak source translations for sudo.
- **Important symbols/config**: Header pins it to `sudo 1.8.16b1` (2016); includes many msgids from older code paths and several empty `msgstr` entries.
- **Dependencies**: gettext workflow + upstream sudo POT updates.
- **Integration role**: Translator-editable source for producing `sk.mo`.
- **Risks**: Version lag vs newer locales; untranslated strings lead to English fallback; line refs and msgid set are older than current sudo.
- **Study notes**: Needs msgmerge against current POT and translation completion pass before relying on parity with modern locales.

## `sources/base-system/sudo/po/sl.mo`
- **Purpose**: Compiled Slovenian runtime catalog.
- **Important symbols/config**: Embedded metadata indicates `sudo 1.8.7b1` / 2013-era base and older bug-report URL style.
- **Dependencies**: Generated gettext artifact from `sl.po`.
- **Integration role**: Runtime lookup file for Slovenian localization.
- **Risks**: Very old string universe; likely missing many modern sudo messages; binary-only diffs obscure translator intent.
- **Study notes**: Use only as output artifact; modernization requires updating `sl.po` first.

## `sources/base-system/sudo/po/sl.po`
- **Purpose**: Slovenian PO source catalog.
- **Important symbols/config**: Header tied to `sudo 1.8.7b1` (2013), older source layout (`common/*`, older `src/*` set), legacy msgids with newline-terminated option help.
- **Dependencies**: gettext + upstream POT sync.
- **Integration role**: Human-maintained source feeding `sl.mo`.
- **Risks**: Significant age drift; at least one suspicious translation (`"%s is group writable"` mapped to `"%s"`), plus terminology inconsistency risk.
- **Study notes**: High-priority candidate for audit/refresh; run placeholder validation (`%s`, `%d`) when updating.

## `sources/base-system/sudo/po/sq.mo`
- **Purpose**: Compiled Albanian runtime catalog.
- **Important symbols/config**: Metadata indicates `sudo 1.9.12b2` (2022), Albanian plural rule (`nplurals=2; plural=n != 1`); string set appears relatively small/partial.
- **Dependencies**: Built from `sq.po` with gettext.
- **Integration role**: Runtime i18n artifact.
- **Risks**: Partial translation coverage likely causes mixed Albanian/English UX; binary format hides untranslated-state diagnostics.
- **Study notes**: Validate against `sq.po` completion status and regenerate after translation fill-in.

## `sources/base-system/sudo/po/sq.po`
- **Purpose**: Albanian source translations.
- **Important symbols/config**: `sudo 1.9.12b2` base (2022), correct Albanian plural config, many entries still empty while a subset is translated.
- **Dependencies**: gettext toolchain and current sudo POT.
- **Integration role**: Editable localization source for `sq.mo`.
- **Risks**: Incomplete msgstr set; newer sudo features/messages may remain untranslated; consistency issues across translated vs untranslated sections.
- **Study notes**: Run completeness checks (`msgfmt --check`, translation stats) and prioritize high-frequency auth/error paths first.

## `sources/base-system/sudo/po/sr.mo`
- **Purpose**: Compiled Serbian runtime catalog.
- **Important symbols/config**: Metadata aligns with modern `sudo-1.9.18b1` and 2025 revision; rich string inventory includes intercept/approval/audit-era messages.
- **Dependencies**: Generated from `sr.po`; consumed by gettext at runtime.
- **Integration role**: Production runtime localization blob.
- **Risks**: Binary review opacity; translation quality issues from source PO propagate directly.
- **Study notes**: Appears relatively up to date functionally; quality pass should target phrasing/terminology, not just coverage.

## `sources/base-system/sudo/po/sr.po`
- **Purpose**: Serbian PO source catalog for current sudo generation.
- **Important symbols/config**: Header is current (`POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-11-01`), correct 3-form plural logic, broad coverage across modern subsystems (`exec_intercept`, plugins, SELinux/AppArmor, sudoedit).
- **Dependencies**: gettext tooling and upstream msgid stability.
- **Integration role**: Main editable source backing `sr.mo`.
- **Risks**: Some wording/typo quality issues visible (e.g., occasional lexical slips, duplicated meaning in role/type lines); obsolete entries retained at tail.
- **Study notes**: Good functional coverage baseline for 1.9.18; recommend linguistic QA + placeholder-format sanity checks before release.

