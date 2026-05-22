# Research: sources/arch-packaging/archinstall/archinstall/locales/ar/LC_MESSAGES/base.po

## Purpose
Primary editable Arabic translation source for `archinstall` gettext domain `base`. It localizes installer TUI prompts, menu labels, warnings, and profile/configuration text.

## Important symbols/config
- File type: UTF-8 GNU gettext `.po` text catalog.
- Size: 76,096 bytes, 2,233 lines.
- Header metadata:
  - `Last-Translator: Omar TS <ots@duck.com>`
  - `Language-Team: Arabic <kde-i18n-doc@kde.org>`
  - `Language: ar`
  - `X-Generator: Lokalize 24.08.3`
  - Arabic plural rule: `nplurals=6` with CLDR-style selection expression.
- Quality/coverage stats (`msgfmt --statistics`):
  - 607 translated
  - 31 fuzzy
  - 36 untranslated
- String-annotation patterns present:
  - `#, python-brace-format` for `{}` placeholders.
  - `#, fuzzy` for approximate/outdated translations.
- Content scope includes major installer surfaces: disk partitioning/LUKS/LVM, mirrors/repos, networking/Wi-Fi, user/auth/U2F, bootloader targets, desktop profiles (Sway/Hyprland/labwc/niri), fonts/help/navigation labels, post-install actions.

## Dependencies
- Source sync dependency: `archinstall/locales/base.pot` (updated via `xgettext`).
- Build dependency: compiled to `base.mo` using `msgfmt` in `locales_generator.sh`.
- Runtime dependency: consumed indirectly by `translationhandler.py` through compiled `.mo`.
- Catalog mapping dependency: language discovery via `archinstall/locales/languages.json` (`abbr: ar`).

## Integration role
- Acts as the editable truth for Arabic UI text.
- Enables Arabic entry in installer language selection, including translation percentage display and optional console-font mapping mechanism.
- Supports runtime deferred translations through `tr()` wrappers across many modules (`global_menu`, disk/network/profile/authentication menus, TUI components, etc.).

## Risks
- Nontrivial unresolved translation debt (31 fuzzy + 36 empty strings) may leak English UI fragments.
- Several entries show semantic mismatch or copy/paste errors (example: superuser creation prompt translated as disk-encryption prompt around line ~382).
- Mixed-language output exists in at least one msgstr (English sentence appended after Arabic text around lines ~858-861).
- Placeholder safety risk in fuzzy strings (`{}`, `{max_downloads}`) if translator edits desynchronize formatting tokens.
- Terminology consistency varies (e.g., transliterated/English terms like `WiFi`, `NetworkManager`, `root`, and mixed punctuation/spacing).

## Study notes
- File was read fully in manifest order (lines 1-2233) and cross-checked with gettext statistics/decompiled `.mo` header.
- `locales_generator.sh check` is relevant guardrail: syntax check, `tr(f"...")` anti-pattern detection, and `base.pot` freshness check.
- For maintainability, prioritize: resolving fuzzy/empty entries, auditing prompt semantic accuracy, and validating placeholder parity with source msgids.
