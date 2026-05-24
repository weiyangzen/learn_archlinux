# Research: sources/input/xkeyboard-config/po/POTFILES.skip

Source group: `group-022813-20db4405fc0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/po/LINGUAS`
- **Purpose:** Master locale list for gettext processing in `po/`; determines which language `.po` catalogs are part of translation workflows.
- **Important symbols/config:** One locale code per line (`af`, `ar`, `pt_BR`, `zh_CN`, etc.); includes both language-only and region-specific tags.
- **Dependencies:** Consumed by autotools/gettext tooling (`intltool`/`msgfmt` style pipelines) during update/build/install of translations.
- **Integration role:** Acts as inclusion gate; if a `.po` exists but locale is absent here, it is typically skipped from standard translation targets.
- **Risks:** List/catalog drift (locale listed but missing file, or file present but locale omitted); inconsistent locale naming conventions can break packaging expectations.
- **Study notes:** Compare this list against actual `po/*.po` to find stale/missing languages and against release artifacts to confirm what ships.

## `sources/input/xkeyboard-config/po/POTFILES.in`
- **Purpose:** Defines translatable source files used to generate/update the POT template.
- **Important symbols/config:** Includes only:
  - `rules/base.xml`
  - `rules/base.extras.xml`
- **Dependencies:** Read by gettext extraction tooling (`xgettext`-compatible flow via build scripts).
- **Integration role:** Central source-of-truth for which XML rule files feed translation keys.
- **Risks:** Missing file entries silently reduce translation coverage; wrong paths cause extraction failures.
- **Study notes:** Check whether all user-visible XML rule strings are actually in these two files or if extraction scope is intentionally narrow.

## `sources/input/xkeyboard-config/po/POTFILES.skip`
- **Purpose:** Explicitly excludes files from gettext scanning.
- **Important symbols/config:** Skips:
  - `rules/evdev.xml.in`
  - `rules/evdev.extras.xml.in`
- **Dependencies:** Used alongside `POTFILES.in` by gettext infrastructure.
- **Integration role:** Prevents duplicate/undesired extraction when `evdev` files are generated/derived from base rule data.
- **Risks:** If upstream string origin shifts to skipped files, translations can become incomplete unless `POTFILES.in` is adjusted.
- **Study notes:** Validate generation chain (`base*.xml` vs `evdev*.xml.in`) to ensure skips are still correct for current build architecture.

## `sources/input/xkeyboard-config/po/af.po`
- **Purpose:** Afrikaans translation catalog for keyboard model/layout/option labels.
- **Important symbols/config:**
  - Very old metadata (`Project-Id-Version: xfree86_xkb_xml 4.4pre1`, 2003/2004 dates).
  - References `xfree86.xml.in.h:*` msg locations (legacy source map).
  - Charset declared `iso-8859-1`.
- **Dependencies:** Built against a historic msgid set extracted from old XFree86-era headers.
- **Integration role:** Legacy locale asset; may still compile, but likely mismatched with modern `rules/base.xml` msgids.
- **Risks:** High staleness risk, missing modern layouts/options, potential encoding/normalization issues, outdated terminology.
- **Study notes:** Run `msgmerge` against current POT and quantify fuzzy/untranslated deltas; check whether this file is maintained or effectively archival.

## `sources/input/xkeyboard-config/po/ar.po`
- **Purpose:** Arabic translation catalog for current keyboard rules and extras.
- **Important symbols/config:**
  - Modern metadata (`xkeyboard-config 2.46.99`, 2026 timestamps).
  - UTF-8 charset, full Arabic plural rule (`nplurals=6`).
  - Source refs point directly to `rules/base.xml` and `rules/base.extras.xml`.
  - Contains active entries plus obsolete `#~` history.
- **Dependencies:** Tightly coupled to current XML rules; updated via modern gettext workflow.
- **Integration role:** Primary up-to-date localization for Arabic UI labels in layout/model/option selectors.
- **Risks:** Very large catalog increases consistency risk (terminology variance, typo drift); obsolete tail can add maintenance noise; some transliterations/brand handling may be inconsistent.
- **Study notes:** Prioritize QA on high-impact option groups (layout switching, Caps/Alt/Compose behavior) and script-direction readability in mixed Latin/Arabic strings.

## `sources/input/xkeyboard-config/po/az.po`
- **Purpose:** Azerbaijani translation catalog for keyboard labels/options.
- **Important symbols/config:**
  - Legacy metadata (2003/2004 era, `xfree86_xkb_xml-4.4pre1`).
  - References `xfree86.xml.in.h:*` (legacy extraction path).
  - UTF-8 charset; older KBabel-generated file.
- **Dependencies:** Based on historical msgid corpus, not modern `rules/base*.xml` references.
- **Integration role:** Legacy translation likely incomplete for current xkeyboard-config feature set.
- **Risks:** Stale strings, partial modern coverage, style inconsistency, and possible mismatch with current option names.
- **Study notes:** Treat like `af.po`: perform `msgmerge` with current POT, measure untranslated/fuzzy rates, then decide maintain vs deprecate.

