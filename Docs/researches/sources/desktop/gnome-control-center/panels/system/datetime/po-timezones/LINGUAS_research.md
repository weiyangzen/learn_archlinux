# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/LINGUAS

Source group: `group-010100-5fd972c3c5b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/LINGUAS`
- **Purpose:** Declares which locale catalogs are part of `po-timezones` for build/install.
- **Important symbols/config:** One language code per line (`am`, `ar`, `as`, …, `zh_TW`), including regional/script variants (`bn_IN`, `pt_BR`, `sr@latin`).
- **Dependencies:** Standard gettext/autotools i18n flow that reads `LINGUAS` to decide compiled `.gmo` outputs.
- **Integration role:** Controls which timezone translation files are shipped to GNOME Control Center’s Date & Time panel.
- **Risks:** If a locale is missing here, its `.po` won’t be built even if present; variant codes must exactly match locale naming used by runtime.

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/README`
- **Purpose:** Governance note for this translation subtree.
- **Important symbols/config:** States translations are copied from `system-config-date` and **should not be modified by GNOME translation teams**.
- **Dependencies:** External upstream source of truth (historically Fedora-hosted `system-config-date` repo).
- **Integration role:** Documents maintenance policy and expected update direction (sync/import, not local rewrite).
- **Risks:** Local edits can diverge from upstream policy and be overwritten on next sync; source URL is historical, so provenance/update workflow may be brittle.

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/am.po`
- **Purpose:** Amharic localization catalog for timezone IDs and timezone-description strings.
- **Important symbols/config:** PO header (`Language: am`, old revision metadata), many `#, fuzzy` markers, many empty `msgstr` on comment-like labels (e.g., region descriptors), references to `timezones.h`.
- **Dependencies:** Gettext runtime and the `timezones.h` msgid set (IANA tz IDs + human hints).
- **Integration role:** Provides localized timezone names in selection UI; when missing/fuzzy, fallback behavior depends on gettext compilation/settings.
- **Risks:** High staleness signals (old revision date, many fuzzy/untranslated entries), transliteration inconsistencies, legacy aliases retained (`Asia/Calcutta`, `America/Atka`, etc.) that may confuse users.
- **Study notes:** Treat as legacy imported data; prioritize measuring untranslated/fuzzy coverage before trusting UI quality.

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/ar.po`
- **Purpose:** Arabic localization catalog for timezone strings.
- **Important symbols/config:** PO header updated later than `am` (`PO-Revision-Date: 2011-01-08`), broad coverage including descriptive hints; still contains some `fuzzy` and a few blank/newer entries.
- **Dependencies:** Same gettext + `timezones.h` source domain.
- **Integration role:** Arabic-facing timezone picker labels for GNOME Date & Time.
- **Risks:** Mixed quality in some strings (machine-like phrasing, inconsistent transliteration, occasional semantic/political naming choices such as translation of `Israel`), potential UX confusion from legacy aliases and uneven term style.
- **Study notes:** Coverage is stronger than `am`, but QA should focus on fuzzy entries and long descriptive strings for readability.

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/as.po`
- **Purpose:** Assamese localization catalog for timezone names/descriptions.
- **Important symbols/config:** Header includes plural forms and Lokalize generator; contains translator comments (“not sure”), several `fuzzy` entries, some untranslated newer timezone comments.
- **Dependencies:** Gettext toolchain and shared `timezones.h` msgids.
- **Integration role:** Supplies Assamese timezone labels in GNOME UI.
- **Risks:** Explicit uncertainty comments + fuzzy markers indicate potential correctness gaps; older tz offset descriptions may be outdated against modern tzdb history.
- **Study notes:** Good breadth of translated IDs, but comment-hint strings need targeted review because they affect disambiguation in timezone selection.

