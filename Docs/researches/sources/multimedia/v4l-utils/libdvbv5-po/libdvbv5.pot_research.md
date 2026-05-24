# Research: sources/multimedia/v4l-utils/libdvbv5-po/libdvbv5.pot

Source group: `group-026292-cd33c082e965`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/libdvbv5-po/LINGUAS`
- **Purpose:** Declares enabled translation locales for `libdvbv5`.
- **Important config:** `ca`, `de`, `pt_BR`, `uk`, `ka`.
- **Dependencies:** Used by gettext/meson i18n tooling to decide which `.po` files to build/install.
- **Integration role:** Language gate for catalog compilation (`.po` -> `.mo`).
- **Risks:** Missing locale here means an existing `.po` will not be shipped.
- **Study notes:** Keep synchronized with actual `.po` files present.

### `sources/multimedia/v4l-utils/libdvbv5-po/POTFILES.in`
- **Purpose:** Input list for gettext string extraction.
- **Important symbols/config:** References six libdvbv5 C sources (`dvb-fe.c`, `dvb-file.c`, `dvb-log.c`, `dvb-sat.c`, `dvb-scan.c`, `dvb-vdr-format.c`).
- **Dependencies:** `xgettext`/gettext extraction flow.
- **Integration role:** Defines translation coverage boundary.
- **Risks:** New translatable strings in unlisted files will never reach translators.
- **Study notes:** Update whenever translatable strings move/add across source files.

### `sources/multimedia/v4l-utils/libdvbv5-po/ca.po`
- **Purpose:** Catalan translations for libdvbv5 runtime/user-facing messages.
- **Important config:** `Language: ca`, plural form `nplurals=2; plural=(n != 1)`.
- **Dependencies:** Tracks `libdvbv5.pot` msgids and source line references.
- **Integration role:** Localized diagnostics for frontend tuning, scanning, DiSEqC, file parsing.
- **Risks:** Many empty `msgstr`, plus `#, fuzzy` entries; old revision date vs new POT date suggests substantial staleness.
- **Study notes:** Prioritize untranslated operational/error strings and remove fuzzies after review.

### `sources/multimedia/v4l-utils/libdvbv5-po/de.po`
- **Purpose:** German translation catalog.
- **Important config:** `Language: de`, plural form `nplurals=2; plural=n != 1;`.
- **Dependencies:** Same gettext pipeline; aligned to current msgid set with some gaps.
- **Integration role:** Appears relatively complete; covers most DVB operational logs and warnings.
- **Risks:** Some untranslated/fuzzy entries remain (e.g., newer strings), which can cause mixed-language output.
- **Study notes:** Clean fuzzy markers and fill new tuning/satellite strings first.

### `sources/multimedia/v4l-utils/libdvbv5-po/ka.po`
- **Purpose:** Georgian translation catalog (newer/localized pass).
- **Important config:** `Language: ka`, plural form `nplurals=2; plural=(n != 1);`, Poedit metadata.
- **Dependencies:** Same msgid/msgstr + printf-format discipline.
- **Integration role:** Most complete among provided catalogs for recent template.
- **Risks:** Some fuzzy entries still present; verify format placeholders and terminology consistency.
- **Study notes:** Good baseline language file for validating current string coverage.

### `sources/multimedia/v4l-utils/libdvbv5-po/libdvbv5.pot`
- **Purpose:** Master translation template (untranslated msgids).
- **Important config:** `POT-Creation-Date: 2026-05-19`; contains full message inventory and pluralized msgids.
- **Dependencies:** Generated from `POTFILES.in`; consumed by `msgmerge` into each `.po`.
- **Integration role:** Source of truth for localization deltas.
- **Risks:** If outdated/regenerated incorrectly, all locale files drift; placeholder-heavy strings (`%d/%s`) increase translator error risk.
- **Study notes:** Use as canonical reference when auditing missing or fuzzy translations.

### `sources/multimedia/v4l-utils/libdvbv5-po/meson.build`
- **Purpose:** Hooks gettext target into Meson build.
- **Important config:** `i18n.gettext('libdvbv5', args : i18n_gettext_arguments)`.
- **Dependencies:** Meson `i18n` module and top-level `i18n_gettext_arguments`.
- **Integration role:** Activates translation extraction/compilation during build/install.
- **Risks:** Misconfigured `i18n_gettext_arguments` upstream breaks catalog generation silently.
- **Study notes:** Small file, but critical build integration point for all locale assets.

### `sources/multimedia/v4l-utils/libdvbv5-po/pt_BR.po`
- **Purpose:** Brazilian Portuguese catalog.
- **Important config:** `Language: pt_BR`, plural form `nplurals=2; plural=(n > 1);`, older Poedit metadata with source search hints.
- **Dependencies:** gettext/`msgmerge`; many historical `#~` obsolete entries preserved.
- **Integration role:** Broad coverage of operational strings; one of the richer legacy translations.
- **Risks:** Fuzzy entries and many obsolete strings indicate maintenance lag; some formatting-width changes (`%-7s` -> `%-9s`) may affect log alignment.
- **Study notes:** Trim obsolete entries after validation; resolve fuzzies against current POT.

### `sources/multimedia/v4l-utils/libdvbv5-po/uk.po`
- **Purpose:** Ukrainian catalog.
- **Important config:** `Language: uk`, plural form `nplurals=3` with Slavic rule expression.
- **Dependencies:** gettext plural handling is especially important due to 3-form plural logic.
- **Integration role:** Covers many core messages, but includes gaps/fuzzy translations for newer msgids.
- **Risks:** Empty/fuzzy entries can produce mixed localization; pluralized msgids must be reviewed carefully for grammatical correctness.
- **Study notes:** Reconcile old Zanata-era content with current POT; prioritize untranslated satellite/frontend additions.

