# Research: sources/arch-packaging/archinstall/archinstall/locales/locales_generator.sh

## Purpose
Build and validation utility for Archinstall localization assets. It regenerates `base.pot`, merges updates into `base.po`, compiles `base.mo`, and runs translation hygiene checks.

## Important Symbols / Config
- Safety flags: `set -euo pipefail`.
- Working directory normalization: `cd "$(dirname "$0")/.."`.
- Commands:
  - `all`: regenerate template + update all languages.
  - `<lang>`: regenerate template + update one language (`locales/<lang>/LC_MESSAGES/base.po`).
  - `check`: run validation suite.
- Core functions:
  - `generate_pot()`: `find ... '*.py' | xgettext --keyword='tr' --no-location --omit-header -d base -o locales/base.pot`
  - `update_lang(file)`: `msgmerge --update` then `msgfmt` compile to sibling `base.mo`.
  - `cmd_check_po_syntax()`: `msgfmt --check` over all `.po`.
  - `cmd_check_no_tr_fstring()`: grep anti-pattern `tr(f'...')` / `tr(f"...")`.
  - `cmd_check_pot_freshness()`: regenerate temp POT then `msgcmp --use-untranslated` against `locales/base.pot`.

## Dependencies
- External tools: `xgettext`, `msgmerge`, `msgfmt`, `msgcmp`, `find`, `grep`, `xargs`.
- Depends on Python source tree using `tr(...)` keyword convention.
- Writes temporary comparison file `/tmp/generated.pot` during checks.

## Integration Role
This script is the operational backbone of locale maintenance, connecting source code changes to translator-facing artifacts and CI-style integrity checks.

## Risks
- Unquoted `for file in $(find ...)` may break on unusual paths with whitespace (low risk in current tree conventions).
- Uses fixed `/tmp/generated.pot`; concurrent runs could collide.
- If gettext tooling is missing in contributor/CI environments, locale updates silently stop being maintainable.

## Study Notes
- The anti-pattern guard (`tr(f-string)`) is critical: it preserves stable msgids and avoids exploding translation keys.
- Freshness check intentionally tolerates known stale entries in `base.pot` while still detecting missing strings.
