# Research: sources/multimedia/gstreamer/subprojects/gstreamer/po/POTFILES.skip

Source group: `group-025273-78de32516e35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/LINGUAS`
- Purpose: Declares the set of locale codes to build/install for GStreamer gettext catalogs.
- Important symbols/configuration: Single whitespace-separated language list (`af ar ast ... zh_TW`), including regional variants (`en_GB`, `pt_BR`, `zh_CN`, `zh_TW`).
- Dependencies: Consumed by gettext/meson i18n flow; must align with existing `*.po` files.
- Integration role: Acts as the allowlist for translation compilation and packaging.
- Risks: Stale entries (language listed but missing/obsolete `.po`) can break or degrade i18n completeness.
- Study notes: Compare this list against actual `po/*.po` presence and CI i18n targets.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/POTFILES`
- Purpose: Source-of-truth list of translatable source files used to generate/update the POT template.
- Important symbols/configuration: Core files (`gst/*.c`), parser grammar input (`gst/parse/grammar.y.in`), base libs, selected plugins, and CLI tools (`gst-inspect`, `gst-launch`).
- Dependencies: Used by xgettext/intltool tooling during message extraction.
- Integration role: Defines which runtime/user-facing strings become localizable.
- Risks: Missing files silently drop strings from translation workflow; extra files can add noisy/unwanted msgids.
- Study notes: Includes only files “already marked” for runtime translations, so coverage is intentionally curated.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/POTFILES.skip`
- Purpose: Exclusion list for files that should not be scanned for translatable strings.
- Important symbols/configuration: Skips generated parser outputs (`grammar.tab.c`, `grammar.tab.pre.c`).
- Dependencies: Works with POT extraction tooling alongside `POTFILES`.
- Integration role: Prevents duplicate/noisy msgids from generated code.
- Risks: If generated files are not skipped, catalogs can bloat and churn; if over-skipped, legitimate strings may be missed.
- Study notes: Confirms expected pattern: extract from grammar source (`.y.in`), not generated C artifacts.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/af.po`
- Purpose: Afrikaans translation catalog for GStreamer runtime/tool messages.
- Important symbols/configuration: Header shows very old translation lineage (`Project-Id-Version: 0.9.7`, old revision date) with newer POT date; many `#, fuzzy` flags and many empty `msgstr`.
- Dependencies: Maps msgids extracted from `POTFILES`; compiled into `.mo` for runtime gettext lookup.
- Integration role: Localizes CLI options, error domains, pipeline diagnostics, metadata/tag names, and inspect/launch output.
- Risks: High translation drift vs current msgids; mixed untranslated/fuzzy strings likely cause fallback to English and inconsistent UX.
- Study notes: Good candidate for modernization pass; prioritize fuzzy/blank strings and terminology consistency for technical terms.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/ar.po`
- Purpose: Arabic translation catalog, apparently recently refreshed.
- Important symbols/configuration: Modern header (`gstreamer-1.27.90`, 2026 dates), explicit Arabic plural rules (`nplurals=6`), extensive fully translated coverage.
- Dependencies: Same gettext pipeline; plural handling depends on correct `Plural-Forms`.
- Integration role: Provides high-quality localization for errors, metadata keys, diagnostics, and tool output.
- Risks: A few wording choices may be style-sensitive (technical terminology), but structurally strong.
- Study notes: Serves as a strong reference for current msgid coverage and modern catalog maintenance practices.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/ast.po`
- Purpose: Asturian translation catalog with partial modernization.
- Important symbols/configuration: Old base version metadata, many translated entries, but notable `fuzzy` markers and untranslated new keys (especially newer metadata fields).
- Dependencies: Standard gettext; plural form defined (`nplurals=2`).
- Integration role: Localizes core operational strings but with uneven completeness.
- Risks: Partial coverage yields mixed-language output; older terminology may not match current GStreamer wording.
- Study notes: Focus review on fuzzy entries and newer schema-like tag keys (`device*`, `application*`, geo fields, etc.).

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/az.po`
- Purpose: Azerbaijani translation catalog, largely legacy and sparse.
- Important symbols/configuration: Very old project/revision metadata; large number of empty `msgstr`; limited translated subset (basic UI terms + some metadata keys).
- Dependencies: Same gettext pipeline; no visible plural-form header despite pluralized msgids present.
- Integration role: Provides minimal localization; most messages likely fallback to source language.
- Risks: Low coverage and outdated catalog can create poor/inconsistent user experience; plural output quality may be weak.
- Study notes: High-priority candidate for translation refresh and plural-form validation.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/be.po`
- Purpose: Belarusian catalog with partial historical translations.
- Important symbols/configuration: Old revision metadata; many early/core strings translated, but substantial untranslated tail for newer msgids; some fuzzy entries.
- Dependencies: Standard gettext mapping and compilation.
- Integration role: Gives partial localization of core errors/options but incomplete modern feature/message coverage.
- Risks: Mixed-language runtime output; possible terminology inconsistency across old/new sections.
- Study notes: Gap appears to grow where newer metadata and tool diagnostics were added; targeted completion pass needed.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/bg.po`
- Purpose: Bulgarian catalog with strong, current maintenance.
- Important symbols/configuration: Recent header (`1.27.90`, 2026), broad near-complete translation, plural rules present (`nplurals=2`), consistent terminology across CLI/errors/metadata.
- Dependencies: Normal gettext flow; likely a healthy participant in release i18n.
- Integration role: High-quality end-user localization for runtime diagnostics and tooling.
- Risks: Minor typo-level issues possible (e.g., localized strings with subtle formatting/wording artifacts), but no major coverage gaps visible.
- Study notes: Useful benchmark for translation quality, completeness, and up-to-date msgid tracking.

