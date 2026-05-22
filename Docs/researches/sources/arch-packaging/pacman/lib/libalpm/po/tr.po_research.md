# Research: sources/arch-packaging/pacman/lib/libalpm/po/tr.po

## Purpose
Turkish gettext catalog for `libalpm` package-management status/error messages.

## Important Symbols And Config
- Header config: `Language: tr`, UTF-8, `Plural-Forms: nplurals=2; plural=(n > 1);`.
- Shared domain/integration: `libalpm` gettext catalog with `_` and `_n` extraction rules.
- Full-file metrics: `235` entries, `234` `c-format`, `31` untranslated, `0` fuzzy.
- Encoding note: manifest labels this file as `latin1-text`, but local `file` inspection reports UTF-8 gettext text.

## Dependencies
- gettext compile/runtime path (`Makevars`, Meson i18n, `libalpm.pot`).
- Source string dependencies from `po/POTFILES.in` across core libalpm modules.
- Locale selection through `po/LINGUAS` (`tr` included).

## Integration Role
Provides Turkish localization for libalpm output; relatively high completion compared with most peers in this group while still leaving some fallback strings.

## Risks
- `31` untranslated entries remain, including metadata-validation and download/sandbox-related diagnostics.
- Old `PO-Revision-Date` metadata can mislead maintainers about real update recency.

## Study Notes
- Placeholder integrity is sound for non-empty `c-format` translations, including reordered positional placeholders (e.g., `%3$s`, `%1$s`).
- Coverage is second-best in this set after Swedish.
- Frequent reference origins mirror other locales (`error.c` dominant), reinforcing common template structure.
