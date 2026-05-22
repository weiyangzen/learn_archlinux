# Research: sources/arch-packaging/pacman/scripts/po/pacman-scripts.pot

## Purpose
Master GNU gettext template (`.pot`) for pacman shell scripts and libmakepkg modules. It is the canonical message inventory used to update locale-specific `.po` catalogs.

## Important symbols/config
- Header metadata defines translation domain and workflow anchors:
  - `Project-Id-Version: pacman-scripts`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - Placeholder translation fields (`PO-Revision-Date`, `Language`, `Plural-Forms`) intentionally unset.
- One template-level `#, fuzzy` flag appears in the header block (expected in fresh templates).
- Message set volume and shape (full-file pass):
  - `377` untranslated runtime messages (`msgfmt --statistics`)
  - `378` `msgid` entries total (including header)
  - `202` entries flagged `sh-printf-format` (format-string safety critical)
  - `2` pluralized entries (`msgid_plural`)
- Source references span `69` script/module files.
- Highest message concentration by source reference:
  - `scripts/makepkg.sh.in` (119)
  - `scripts/pacman-key.sh.in` (77)
  - `scripts/repo-add.sh.in` (63)
  - `scripts/libmakepkg/integrity/verify_signature.sh.in` (22)

## Dependencies
- GNU gettext toolchain for extraction/merge/compile (`xgettext`, `msgmerge`, `msgfmt`).
- Upstream source scripts in `scripts/*.sh.in` and `scripts/libmakepkg/**` drive reference locations and message keys.
- Downstream locale files (`nl.po`, `pl.po`, `pt.po`, etc.) depend on this template for sync.

## Integration role
Acts as the contract between source code and translators. Any change to user-facing shell strings should flow through this template, then propagate to per-language catalogs; packaging/runtime i18n quality depends on this alignment.

## Risks
- Line-reference churn from upstream script edits can create noisy diffs and review overhead without semantic message changes.
- High count of `sh-printf-format` strings means placeholder drift (`%s`, `%i`) is a key regression vector during translation sync.
- If template updates are merged without translator refresh, locale coverage falls behind quickly.

## Study notes
- This file is not runtime-translated output; it is the source-of-truth message schema.
- Cross-checking with current locale files shows the template presently has near-complete Portuguese coverage and partial Dutch/Polish gaps.
