# Research: sources/desktop/xdg-desktop-portal/po/meson.build

Source group: `group-017753-ce50fb73f7e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal/po/LINGUAS`
- **Purpose:** Declares which locales are built/installed for `xdg-desktop-portal` translations.
- **Important symbols/config:** One locale code per line (`ar`, `pt_BR`, `zh_CN`, `sr@latin`, etc.); this is the authoritative language enablement list.
- **Dependencies:** Consumed by gettext/meson i18n flow; must match available `.po` files.
- **Integration role:** Gates which translation catalogs become runtime `.mo` assets.
- **Risks:** Locale listed without maintained `.po` quality leads to partially localized UI; locale naming inconsistencies can break install coverage.
- **Study notes:** Use this as the top-level checklist when auditing translation completeness.

## `sources/desktop/xdg-desktop-portal/po/POTFILES.in`
- **Purpose:** Lists source files scanned to generate the POT template.
- **Important symbols/config:** References key portal prompts/errors in `src/background.c`, `camera.c`, `dynamic-launcher.c`, `location.c`, `screenshot.c`, `settings.c`, `usb.c`, `wallpaper.c`.
- **Dependencies:** `xgettext`/gettext extraction pipeline.
- **Integration role:** Defines the translatable-string surface for all locale files.
- **Risks:** Missing source file here means strings never reach translators.
- **Study notes:** Keep aligned with portal feature additions/removals.

## `sources/desktop/xdg-desktop-portal/po/ar.po`
- **Purpose:** Arabic localization catalog.
- **Important symbols/config:** Header shows `#, fuzzy`, `POT-Creation-Date: 2026-05-05`; many entries marked fuzzy; has `c-format` placeholders.
- **Dependencies:** POT-generated msgids, GLib gettext runtime.
- **Integration role:** Localizes permission dialogs/errors for Arabic users.
- **Risks:** Fuzzy state and older revision date suggest QA debt; placeholder fidelity (`%s`, `%d`) must be preserved.
- **Study notes:** Prioritize fuzzy cleanup for security/permission prompts.

## `sources/desktop/xdg-desktop-portal/po/be.po`
- **Purpose:** Belarusian localization catalog.
- **Important symbols/config:** Plural rule present (`nplurals=3`); many untranslated empty `msgstr` in dynamic-launcher and usb strings.
- **Dependencies:** POT msgids and plural handling in gettext.
- **Integration role:** Supplies Belarusian UI text where translated; otherwise falls back.
- **Risks:** Large untranslated sections will produce mixed-language UX.
- **Study notes:** Dynamic-launcher block is the biggest gap area.

## `sources/desktop/xdg-desktop-portal/po/bg.po`
- **Purpose:** Bulgarian localization catalog.
- **Important symbols/config:** Richly translated including dynamic-launcher; still many `#, fuzzy` marks in permission text.
- **Dependencies:** gettext runtime with `c-format` validation.
- **Integration role:** Covers broad portal strings for Bulgarian.
- **Risks:** Fuzzy markers may indicate stale phrasing after msgid changes.
- **Study notes:** Good base; focus on fuzzy resolution, not blank coverage.

## `sources/desktop/xdg-desktop-portal/po/ca.po`
- **Purpose:** Catalan localization catalog.
- **Important symbols/config:** Updated revision date (2025-10-03); dynamic-launcher mostly translated; numerous fuzzy prompts.
- **Dependencies:** gettext extraction and runtime format substitution.
- **Integration role:** Catalan end-user permissions/errors.
- **Risks:** Fuzzy strings in consent dialogs can reduce wording clarity.
- **Study notes:** High coverage; main task is linguistic QA on fuzzy entries.

## `sources/desktop/xdg-desktop-portal/po/cs.po`
- **Purpose:** Czech localization catalog.
- **Important symbols/config:** Recent revision (2025-11-23); core portal prompts translated; dynamic-launcher block mostly untranslated.
- **Dependencies:** Plural form config (`nplurals=3`) and format-string correctness.
- **Integration role:** Provides Czech prompts; partial fallback for launcher errors.
- **Risks:** Untranslated launcher errors degrade diagnosability for Czech users.
- **Study notes:** Prioritize dynamic-launcher technical strings.

## `sources/desktop/xdg-desktop-portal/po/da.po`
- **Purpose:** Danish localization catalog.
- **Important symbols/config:** Older revision (2020); many fuzzy entries; dynamic-launcher and usb largely untranslated.
- **Dependencies:** gettext catalogs and `c-format` placeholders.
- **Integration role:** Danish UI localization with substantial fallback.
- **Risks:** High staleness; some fuzzy strings appear semantically mismatched.
- **Study notes:** Needs broad refresh against current POT.

## `sources/desktop/xdg-desktop-portal/po/de.po`
- **Purpose:** German localization catalog.
- **Important symbols/config:** Very old revision (2016); many empty translations and fuzzy mismatches; multiple critical prompts untranslated.
- **Dependencies:** gettext runtime.
- **Integration role:** Currently low-quality German coverage.
- **Risks:** Consent/security prompts may display English or misleading old text.
- **Study notes:** Treat as high-priority modernization candidate.

## `sources/desktop/xdg-desktop-portal/po/en_GB.po`
- **Purpose:** British English variant catalog.
- **Important symbols/config:** Mostly English variants (e.g., “recognised”, “serialise”); many fuzzy marks remain.
- **Dependencies:** gettext locale override on top of source English msgids.
- **Integration role:** Style/localization variant for `en_GB`.
- **Risks:** Fuzzy entries can carry outdated wording despite same language family.
- **Study notes:** Good reference catalog for wording deltas vs base English.

## `sources/desktop/xdg-desktop-portal/po/es.po`
- **Purpose:** Spanish localization catalog.
- **Important symbols/config:** Older revision (2021); large fuzzy set; many dynamic-launcher strings untranslated.
- **Dependencies:** gettext and placeholder fidelity.
- **Integration role:** Spanish permission/error text where available.
- **Risks:** Incomplete coverage in technical error paths.
- **Study notes:** Needs update pass, especially launcher/USB sections.

## `sources/desktop/xdg-desktop-portal/po/fr.po`
- **Purpose:** French localization catalog.
- **Important symbols/config:** Old revision (2017); many untranslated entries and fuzzy leftovers from older audio-related text.
- **Dependencies:** gettext runtime substitution.
- **Integration role:** Partial French support.
- **Risks:** Major fallback to English likely; outdated vocabulary in critical prompts.
- **Study notes:** Requires near-full retranslation sync with current POT.

## `sources/desktop/xdg-desktop-portal/po/gl.po`
- **Purpose:** Galician localization catalog.
- **Important symbols/config:** 2023 revision; many fuzzy strings; dynamic-launcher mostly untranslated.
- **Dependencies:** gettext catalogs and format markers.
- **Integration role:** Galician UI coverage with gaps.
- **Risks:** Technical errors likely appear in English.
- **Study notes:** Focus on launcher and screenshot prompt cleanup.

## `sources/desktop/xdg-desktop-portal/po/he.po`
- **Purpose:** Hebrew localization catalog.
- **Important symbols/config:** 2024 revision; many fuzzy strings; dynamic-launcher block largely untranslated.
- **Dependencies:** gettext handling for RTL text and placeholders.
- **Integration role:** Hebrew consent and settings strings, partly complete.
- **Risks:** Mixed RTL/LTR fallback in untranslated technical strings.
- **Study notes:** Prioritize untranslated launcher/USB items and fuzzy review.

## `sources/desktop/xdg-desktop-portal/po/hi.po`
- **Purpose:** Hindi localization catalog.
- **Important symbols/config:** 2024 revision; dynamic-launcher mostly translated; many fuzzy marks remain in consent text.
- **Dependencies:** gettext + `c-format`.
- **Integration role:** Broad Hindi coverage across permissions/errors.
- **Risks:** Fuzzy entries may preserve outdated terminology (“URL” vs “URI” etc.).
- **Study notes:** Strong baseline; run focused linguistic QA.

## `sources/desktop/xdg-desktop-portal/po/hr.po`
- **Purpose:** Croatian localization catalog.
- **Important symbols/config:** Old revision (2020); many fuzzy strings; dynamic-launcher and usb largely untranslated.
- **Dependencies:** gettext plural rules (`nplurals=3`) and format strings.
- **Integration role:** Partial Croatian localization.
- **Risks:** Significant English fallback in complex workflows.
- **Study notes:** Refresh needed, especially modern portal features.

## `sources/desktop/xdg-desktop-portal/po/hu.po`
- **Purpose:** Hungarian localization catalog.
- **Important symbols/config:** Recent revision (2026-02); high translation completeness; only minor fuzzy residues.
- **Dependencies:** gettext runtime and placeholders.
- **Integration role:** Near-complete Hungarian UX for portal prompts/errors.
- **Risks:** Low; mainly consistency checks.
- **Study notes:** Candidate “good quality” reference among non-English locales.

## `sources/desktop/xdg-desktop-portal/po/id.po`
- **Purpose:** Indonesian localization catalog.
- **Important symbols/config:** 2024 revision; dynamic-launcher largely translated; many fuzzy permission prompts.
- **Dependencies:** gettext and format placeholders.
- **Integration role:** Good functional Indonesian coverage.
- **Risks:** Fuzzy consent text can lag semantic changes.
- **Study notes:** Concentrate on de-fuzzy pass rather than missing translation fill.

## `sources/desktop/xdg-desktop-portal/po/ie.po`
- **Purpose:** Interlingue localization catalog.
- **Important symbols/config:** 2024 revision; many fuzzy entries; several untranslated technical strings.
- **Dependencies:** gettext locale processing.
- **Integration role:** Early/partial locale support.
- **Risks:** High fallback probability; niche locale may drift quickly without maintainers.
- **Study notes:** Validate minimum completeness for key consent prompts first.

## `sources/desktop/xdg-desktop-portal/po/it.po`
- **Purpose:** Italian localization catalog.
- **Important symbols/config:** Old revision (2020); many fuzzy entries and untranslated dynamic-launcher strings.
- **Dependencies:** gettext runtime and `c-format`.
- **Integration role:** Partial Italian localization.
- **Risks:** Gaps in newer portal functionality and technical error reporting.
- **Study notes:** Needs sync pass with current POT for completeness.

## `sources/desktop/xdg-desktop-portal/po/ja.po`
- **Purpose:** Japanese localization catalog.
- **Important symbols/config:** 2024 revision; dynamic-launcher mostly untranslated; many fuzzy prompt strings.
- **Dependencies:** gettext (single plural form) and format safety.
- **Integration role:** Japanese permission UI with notable technical gaps.
- **Risks:** English fallback in launcher/usb messages.
- **Study notes:** Prioritize untranslated error text for supportability.

## `sources/desktop/xdg-desktop-portal/po/ka.po`
- **Purpose:** Georgian localization catalog.
- **Important symbols/config:** Recent 2026 revision; broad coverage including launcher and usb; few fuzzy remnants.
- **Dependencies:** gettext runtime.
- **Integration role:** Strong Georgian localization across portals.
- **Risks:** Low; mostly terminology consistency checks.
- **Study notes:** Another high-quality reference locale.

## `sources/desktop/xdg-desktop-portal/po/kk.po`
- **Purpose:** Kazakh localization catalog.
- **Important symbols/config:** 2026 revision; near-complete translations; minor fuzzy on URI wording.
- **Dependencies:** gettext (single plural form configured) and format markers.
- **Integration role:** Comprehensive Kazakh UI/error localization.
- **Risks:** Minimal; verify technical term consistency.
- **Study notes:** Good modernized catalog.

## `sources/desktop/xdg-desktop-portal/po/lt.po`
- **Purpose:** Lithuanian localization catalog.
- **Important symbols/config:** Old revision (2020); many fuzzy entries; launcher/usb sections mostly untranslated.
- **Dependencies:** gettext plural rules and placeholders.
- **Integration role:** Partial localization with fallback in newer strings.
- **Risks:** Stale consent language and missing diagnostics in Lithuanian.
- **Study notes:** Requires broad update sweep.

## `sources/desktop/xdg-desktop-portal/po/meson.build`
- **Purpose:** Hooks i18n in Meson build.
- **Important symbols/config:** `i18n.gettext(meson.project_name(), preset: 'glib')`.
- **Dependencies:** Meson `i18n` module and GLib gettext preset behavior.
- **Integration role:** Enables extraction/build/install of translation catalogs for this project.
- **Risks:** Misconfiguration here would break all locale compilation/install.
- **Study notes:** Simple but critical entrypoint for translation pipeline.

## `sources/desktop/xdg-desktop-portal/po/nl.po`
- **Purpose:** Dutch localization catalog (header comment appears incorrectly copied from German).
- **Important symbols/config:** 2021 revision; many fuzzy entries; launcher/usb mostly untranslated.
- **Dependencies:** gettext runtime.
- **Integration role:** Dutch UI localization with partial coverage.
- **Risks:** Metadata inconsistency plus stale translations reduce maintainability.
- **Study notes:** Fix header provenance and update fuzzy/untranslated blocks.

## `sources/desktop/xdg-desktop-portal/po/oc.po`
- **Purpose:** Occitan localization catalog.
- **Important symbols/config:** 2025 revision; dynamic-launcher mostly translated; many fuzzy consent strings.
- **Dependencies:** gettext and format placeholders.
- **Integration role:** Solid coverage for technical paths, weaker on updated prompt text.
- **Risks:** Fuzzy consent prompts may not match latest UX wording.
- **Study notes:** High-value target is de-fuzzying, not broad missing-string fill.

## `sources/desktop/xdg-desktop-portal/po/pl.po`
- **Purpose:** Polish localization catalog.
- **Important symbols/config:** 2025 revision; high quality in core prompts; launcher strings appear untranslated.
- **Dependencies:** gettext with Polish plural rules.
- **Integration role:** Strong Polish UX with some technical fallback.
- **Risks:** Missing launcher errors reduce localized troubleshooting.
- **Study notes:** Fill launcher block to complete an otherwise strong catalog.

## `sources/desktop/xdg-desktop-portal/po/pt.po`
- **Purpose:** European Portuguese localization catalog.
- **Important symbols/config:** 2025 revision; broad translation coverage; fuzzy markers still present in several prompts.
- **Dependencies:** gettext runtime and format safety.
- **Integration role:** Near-complete Portuguese localization.
- **Risks:** Minor terminology drift in fuzzy entries.
- **Study notes:** Good candidate for quick final QA pass.

## `sources/desktop/xdg-desktop-portal/po/pt_BR.po`
- **Purpose:** Brazilian Portuguese localization catalog.
- **Important symbols/config:** 2025 revision; extensive complete translations across all listed msgids.
- **Dependencies:** gettext and plural config (`nplurals=2`).
- **Integration role:** High-coverage pt_BR user-facing text.
- **Risks:** Minor wording/grammar consistency issues (some strings read slightly awkward), but low structural risk.
- **Study notes:** Use as a strong completeness benchmark for other locales.

## `sources/desktop/xdg-desktop-portal/po/ro.po`
- **Purpose:** Romanian localization catalog.
- **Important symbols/config:** Old revision (2022); many fuzzy entries; dynamic-launcher and usb largely untranslated.
- **Dependencies:** gettext plural rules (`nplurals=3`) and format substitution.
- **Integration role:** Partial Romanian support, mostly for older core prompts.
- **Risks:** Outdated and incomplete translations in modern portal paths.
- **Study notes:** Needs substantial sync with 2026 POT and de-fuzzy review.

