# Research: sources/arch-packaging/pacman/scripts/po/ca.po

## Purpose
Catalan (`ca`) GNU gettext catalog for `pacman-scripts` user-facing text. It localizes shell-script output for `makepkg`, `pacman-key`, `repo-add`, `pacman-db-upgrade`, and many `libmakepkg` helper modules.

## Important symbols and config
- Catalog type: PO file (`UTF-8`), 2021 lines.
- Header keys:
- `Project-Id-Version: Arch Linux Pacman package manager`
- `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
- `POT-Creation-Date: 2025-11-01 20:25+1000`
- `Language: ca`
- `Plural-Forms: nplurals=2; plural=(n != 1);`
- Entry volume:
- 378 PO entries total including header (377 translatable messages).
- `msgfmt --statistics`: 376 translated, 1 untranslated, 0 fuzzy.
- Formatting contracts:
- 202 entries are marked `#, sh-printf-format`; placeholders (`%s`, `%i`, etc.) must stay compatible with script callsites.
- 2 pluralized message groups (`msgid_plural` + indexed `msgstr[n]`).
- Source references (`#:`) are dominated by:
- `scripts/makepkg.sh.in` (119)
- `scripts/pacman-key.sh.in` (77)
- `scripts/repo-add.sh.in` (63)

## Dependencies
- GNU gettext pipeline (`xgettext/msgmerge/msgfmt/msgattrib`) for extraction, merge, and validation.
- Runtime dependence on shell i18n wiring used by pacman scripts (`gettext`/locale environment).
- Tight coupling to line-referenced script templates under `sources/arch-packaging/pacman/scripts/*.sh.in` and `scripts/libmakepkg/**`.

## Integration role
This catalog is one locale shard in the pacman scripts i18n matrix. During packaging/build, it is compiled to `.mo` and loaded at runtime based on user locale so operational warnings/errors/help text appear in Catalan.

## Risks
- Metadata staleness: `PO-Revision-Date` remains `2011-08-08` even though translator credits are newer; header date does not reliably indicate freshness.
- One untranslated message remains:
- `Overriden %s in package_%s() contains value not in global directive: '%s'`
- Placeholder safety is critical; accidental edit of printf tokens would break runtime formatting (currently passes `msgfmt --statistics`).

## Study notes
- Message scope is broad: build lifecycle, dependency install/removal, VCS source handling, checksums/signatures, keyring ops, lint/tidy diagnostics.
- Many messages are shared abort/error paths reused across multiple modules (large `#:` fan-out), so translation mistakes can affect many command flows.
