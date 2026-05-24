# Research: sources/desktop/xdg-desktop-portal-gnome/po/meson.build

Source group: `group-017660-9d2ff62343de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal-gnome/po/id.po`
- **Purpose:** Indonesian localization for portal permission/share dialogs (account, app chooser, screencast, screenshot, USB, wallpaper, shortcuts).
- **Important symbols/config:** Full PO header (`Language: id`, `Plural-Forms` implied by defaults, Poedit metadata), many `c-format` entries (`%s`, `%1$s/%2$s`), underscore accelerators (`_Cancel`, `_Share`).
- **Dependencies:** GNOME gettext pipeline; string IDs must match C/UI sources referenced in comments.
- **Integration role:** Provides near-current coverage (POT 2025-03-11) including `globalshortcuts` and `usbdialog`.
- **Risks/study notes:** Check accelerator collisions in Indonesian labels and validate formatting placeholders with `msgfmt --check`.

### `sources/desktop/xdg-desktop-portal-gnome/po/ie.po`
- **Purpose:** Interlingue translation of core portal UI prompts.
- **Important symbols/config:** Header has `Plural-Forms: nplurals=2; plural=n != 1;`, `c-format` strings, keyboard accelerators.
- **Dependencies:** gettext runtime and source string stability.
- **Integration role:** Mid-generation catalog (POT 2024-08-06), includes core dialogs but lacks newer domains present in newer files (e.g., USB/global shortcuts).
- **Risks/study notes:** Likely partial feature coverage due to older template baseline.

### `sources/desktop/xdg-desktop-portal-gnome/po/is.po`
- **Purpose:** Icelandic localization for an older portal snapshot.
- **Important symbols/config:** Includes filechooser-era strings and many obsolete (`#~`) entries.
- **Dependencies:** gettext; exact msgid match required.
- **Integration role:** Older branch-like state (POT 2023-04-26), useful for historical string evolution.
- **Risks/study notes:** High staleness risk versus current source; expect fallback to English for newer permission flows.

### `sources/desktop/xdg-desktop-portal-gnome/po/it.po`
- **Purpose:** Italian localization with broad coverage of modern portal dialogs.
- **Important symbols/config:** Updated header (POT 2025-09-08), `c-format`, accelerator markers, obsolete tail entries for removed strings.
- **Dependencies:** gettext and UI string IDs.
- **Integration role:** Mature, mostly current language pack including USB and shortcut prompts.
- **Risks/study notes:** Review punctuation consistency (some entries include final periods where source may not).

### `sources/desktop/xdg-desktop-portal-gnome/po/ja.po`
- **Purpose:** Japanese localization for current portal flows.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;`, translator comments clarifying placeholder assumptions, `c-format` and accelerator usage.
- **Dependencies:** gettext; formatting token correctness is critical.
- **Integration role:** Current-era file (POT 2026-02-06) with USB/global shortcut coverage.
- **Risks/study notes:** Verify full-width punctuation and consistency between UI-title strings (e.g., “Open With” variant).

### `sources/desktop/xdg-desktop-portal-gnome/po/ka.po`
- **Purpose:** Georgian localization of permission and sharing dialogs.
- **Important symbols/config:** Current header (POT 2026-01-28), `Plural-Forms`, `c-format`, underscore accelerators.
- **Dependencies:** gettext and source msgid stability.
- **Integration role:** Modern translation set including USB and global shortcuts.
- **Risks/study notes:** Contains many obsolete strings at end; good candidate for cleanup to reduce maintenance noise.

### `sources/desktop/xdg-desktop-portal-gnome/po/kab.po`
- **Purpose:** Kabyle translation for portal UI.
- **Important symbols/config:** Includes Damned Lies metadata (`X-DL-*`), `Plural-Forms`, filechooser-era entries still active.
- **Dependencies:** gettext and matching source templates.
- **Integration role:** Based on older POT (2024-03-12), partial relative to latest features.
- **Risks/study notes:** Translator metadata includes placeholders (`FIRST AUTHOR`, `Last-Translator: sa`), indicating process incompleteness.

### `sources/desktop/xdg-desktop-portal-gnome/po/kk.po`
- **Purpose:** Kazakh localization for current permission dialogs.
- **Important symbols/config:** Modern header (POT 2026-01-28), extensive `c-format` use, accelerator markers.
- **Dependencies:** gettext tooling.
- **Integration role:** Broadly up-to-date with USB/shortcuts.
- **Risks/study notes:** Obsolete block indicates legacy strings; confirm no placeholder drift in `%s` sentence order.

### `sources/desktop/xdg-desktop-portal-gnome/po/ko.po`
- **Purpose:** Korean translation for current portal UX.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;`, complete modern msgid set, `c-format` and mnemonics.
- **Dependencies:** gettext + GTK accelerator behavior.
- **Integration role:** Current coverage (POT 2026-02-06), includes all key dialog families.
- **Risks/study notes:** Long line wraps may hide spacing/punctuation issues; run QA with real dialogs.

### `sources/desktop/xdg-desktop-portal-gnome/po/kw.po`
- **Purpose:** Cornish localization.
- **Important symbols/config:** Very recent POT (2026-04-09), Damned Lies metadata, modern string set with USB and shortcuts.
- **Dependencies:** gettext pipeline.
- **Integration role:** New/active translation effort for a small locale.
- **Risks/study notes:** `X-DL-State: Translating` suggests potential incompleteness; prioritize runtime verification.

### `sources/desktop/xdg-desktop-portal-gnome/po/lo.po`
- **Purpose:** Lao translation of portal prompts.
- **Important symbols/config:** Header lacks `Plural-Forms`, `Last-Translator` is placeholder, but message coverage is broad for 2025 template.
- **Dependencies:** gettext; absence of plural metadata may rely on defaults/tool behavior.
- **Integration role:** Functional catalog candidate but metadata quality is weak.
- **Risks/study notes:** Fix header completeness first; then validate all `c-format` placeholders.

### `sources/desktop/xdg-desktop-portal-gnome/po/lt.po`
- **Purpose:** Lithuanian localization with comprehensive modern strings.
- **Important symbols/config:** Complex Lithuanian `Plural-Forms` (3 forms), `c-format`, modern dialog families.
- **Dependencies:** gettext plural evaluation and source key matching.
- **Integration role:** Current translation base (POT 2026-01-28) plus substantial obsolete-history block.
- **Risks/study notes:** High chance of stale obsolete entries causing reviewer noise; keep active vs obsolete clearly separated.

### `sources/desktop/xdg-desktop-portal-gnome/po/lv.po`
- **Purpose:** Latvian localization from earlier snapshot.
- **Important symbols/config:** `SPDX-FileCopyrightText`, 3-form plural expression, includes `filechooser` strings.
- **Dependencies:** gettext and source revision alignment.
- **Integration role:** Older baseline (POT 2024-02-29), not fully aligned with latest modules.
- **Risks/study notes:** Expect missing new msgids in newer portal features.

### `sources/desktop/xdg-desktop-portal-gnome/po/meson.build`
- **Purpose:** Build-system hook enabling gettext processing for this `po/` directory.
- **Important symbols/config:** `i18n.gettext(meson.project_name(), preset: 'glib')`.
- **Dependencies:** Meson `i18n` module and GLib gettext conventions.
- **Integration role:** Registers translation domain and compilation/install behavior for all `.po` files.
- **Risks/study notes:** Domain must match runtime gettext domain; mismatch breaks localization loading.

### `sources/desktop/xdg-desktop-portal-gnome/po/nb.po`
- **Purpose:** Norwegian Bokmål localization for current dialogs.
- **Important symbols/config:** Modern POT (2026-04-09), complete portal domains, `Plural-Forms` for 2-form language.
- **Dependencies:** gettext + current source IDs.
- **Integration role:** Up-to-date language pack used directly at runtime.
- **Risks/study notes:** Review localized product naming (“Appsenter” vs “Software”) for consistency policy.

### `sources/desktop/xdg-desktop-portal-gnome/po/ne.po`
- **Purpose:** Nepali translation catalog with broad message coverage.
- **Important symbols/config:** Contains placeholders in header comments, has plural form, many long wrapped strings.
- **Dependencies:** gettext and format placeholder safety.
- **Integration role:** 2025 template-based catalog covering modern modules including USB/global shortcuts.
- **Risks/study notes:** Typographic artifacts (extra punctuation like `।.`) and legacy fuzzy history need cleanup.

### `sources/desktop/xdg-desktop-portal-gnome/po/nl.po`
- **Purpose:** Dutch localization for modern portal permissions and sharing dialogs.
- **Important symbols/config:** Current POT (2026-04-09), consistent accelerators, full `c-format` usage.
- **Dependencies:** gettext.
- **Integration role:** High-quality up-to-date locale file including USB/shortcuts.
- **Risks/study notes:** Check term consistency between “toepassing/app” across related prompts.

### `sources/desktop/xdg-desktop-portal-gnome/po/oc.po`
- **Purpose:** Occitan translation for portal UI.
- **Important symbols/config:** Modern POT (2026-01-28), `c-format`, underscore accelerators.
- **Dependencies:** gettext + source ID parity.
- **Integration role:** Current module coverage including USB and shortcuts.
- **Risks/study notes:** Header still generic (“SOME DESCRIPTIVE TITLE”, empty team fields), indicating metadata debt.

### `sources/desktop/xdg-desktop-portal-gnome/po/pa.po`
- **Purpose:** Punjabi localization for portal dialogs.
- **Important symbols/config:** 2025 template, complete major string set, includes translator notes and old `#~` history.
- **Dependencies:** gettext; Punjabi plural config (`n != 1`).
- **Integration role:** Active locale with broad coverage.
- **Risks/study notes:** Some strings show awkward line wraps and mixed punctuation; run linguistic QA in UI context.

### `sources/desktop/xdg-desktop-portal-gnome/po/pl.po`
- **Purpose:** Polish translation for current portal UX.
- **Important symbols/config:** Complex 3-form plural rule, full modern module coverage.
- **Dependencies:** gettext plural handling and format placeholders.
- **Integration role:** Current high-coverage locale (POT 2026-02-06).
- **Risks/study notes:** Polish style consistency (formal imperative vs neutral) should be checked across dialogs.

### `sources/desktop/xdg-desktop-portal-gnome/po/pt.po`
- **Purpose:** European Portuguese localization.
- **Important symbols/config:** Current header (POT 2026-02-06), complete modern msgids, 2-form plural.
- **Dependencies:** gettext.
- **Integration role:** Fully integrated locale for permission/sharing flows.
- **Risks/study notes:** Some terminology choices (“Aplicações/Software”) should be harmonized project-wide.

### `sources/desktop/xdg-desktop-portal-gnome/po/pt_BR.po`
- **Purpose:** Brazilian Portuguese localization with current feature coverage.
- **Important symbols/config:** Modern POT (2026-01-28), Damned Lies metadata, plural form `n > 1`.
- **Dependencies:** gettext; locale-specific plural behavior differs from `pt`.
- **Integration role:** Separate regional variant used for `pt_BR`.
- **Risks/study notes:** Translator identity is partially blank (`Last-Translator` email empty), and terminology differs from `pt`; maintain intentional divergence only.

### `sources/desktop/xdg-desktop-portal-gnome/po/ro.po`
- **Purpose:** Romanian localization for current portal permission dialogs.
- **Important symbols/config:** 3-form Romanian plural rule, inline translator comments on wording choices, full modern modules.
- **Dependencies:** gettext and formatting placeholders.
- **Integration role:** Current locale with nuanced linguistic decisions.
- **Risks/study notes:** Terminology debate (`împărtăși` vs `partaja`) is documented; keep consistency decisions explicit in review.

### `sources/desktop/xdg-desktop-portal-gnome/po/ru.po`
- **Purpose:** Russian localization for modern portal dialogs.
- **Important symbols/config:** 3-form Russian plural rule, comprehensive current string set, `c-format`.
- **Dependencies:** gettext and synchronized msgids.
- **Integration role:** Runtime locale for Russian users across all major portal prompts.
- **Risks/study notes:** Semantic shift toward “дать доступ” in share-related strings should be checked for consistency and UX intent.

### `sources/desktop/xdg-desktop-portal-gnome/po/sk.po`
- **Purpose:** Slovak translation with broad modern coverage.
- **Important symbols/config:** 3-form plural rule, updated POT (2026-04-09), many obsolete historical strings.
- **Dependencies:** gettext + accelerator mapping.
- **Integration role:** Current locale file used in latest portal flows.
- **Risks/study notes:** `Plural-Forms` syntax style is unusual; verify parser acceptance and plural index behavior.

### `sources/desktop/xdg-desktop-portal-gnome/po/sl.po`
- **Purpose:** Slovenian localization for portal UI.
- **Important symbols/config:** 4-form Slovenian plural rule, current POT (2026-01-28), full modern modules.
- **Dependencies:** gettext plural engine; source key alignment.
- **Integration role:** Up-to-date locale for all major permission dialogs.
- **Risks/study notes:** Uses `Language: sl_SI` (regional tag) unlike many files using base language code; ensure build/runtime locale mapping handles this correctly.

