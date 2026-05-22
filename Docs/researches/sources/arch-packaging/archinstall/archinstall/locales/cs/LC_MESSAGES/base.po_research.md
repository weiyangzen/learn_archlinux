# Research: sources/arch-packaging/archinstall/archinstall/locales/cs/LC_MESSAGES/base.po

## Purpose
Primary Czech gettext translation source for `archinstall` interactive text. Defines translatable installer UI strings (`msgid`) and Czech renderings (`msgstr`).

## Important symbols/config
- Header block:
  - `Language: cs`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Last-Translator: Martin Kozák <martin.kozak@outlook.cz>`
  - `X-Generator: Poedit 3.8`
- Translation structure uses standard gettext units:
  - `msgid` source English text
  - `msgstr` Czech translation
  - flags such as `#, fuzzy` and `#, python-brace-format`
- Placeholder-sensitive entries use brace formatting (e.g., `{}`, `{max_downloads}`, `{error}`), so parameter names/order must stay semantically compatible.

## Catalog inventory (local analysis)
- Line count: 2,209
- `msgid` occurrences: 675 (includes header unit)
- `msgfmt --statistics`: 611 translated, 27 fuzzy, 36 untranslated
- Empty `msgstr ""` entries found: 59 (includes multiline continuations; not all correspond to untranslated units)
- SHA-256: `ba7d7603c05ebafebfafa7feebca72f2b089d9a9e5ab491f1eb86ac45aaec0ef`

## Dependencies
- Upstream template/POT updates from `archinstall` source strings.
- gettext toolchain for validation/compile (`msgfmt`) and runtime loading (compiled `base.mo`).
- Python-side i18n behavior for brace-format substitution and prompt rendering.

## Integration role
- Covers nearly all installer domains:
  - disk partitioning/LVM/LUKS/Btrfs flows
  - network setup (DHCP/static, wifi)
  - user/account/authentication setup
  - mirrors/repositories and pacman options
  - desktop profile and seat access prompts (Sway/Hyprland/labwc/niri)
  - post-install actions and help/navigation labels
- Acts as the editable source of truth for Czech localization quality; compiled output is `base.mo` in the same directory.

## Risks
- Incomplete localization: untranslated and fuzzy entries can surface mixed English/Czech UI.
- Terminology inconsistency and occasional mistranslations can mislead users in high-impact prompts.
- Placeholder integrity risk for `python-brace-format` units (runtime interpolation errors if tokens diverge).
- Potential PO/MO desynchronization (PO appears newer/larger than current MO artifact).

## Study notes
- Quality hotspots observed during read-through:
  - multiple fuzzy UI-navigation labels still unresolved
  - several untranslated short labels (e.g., generic navigation/help terms)
  - likely semantic issue in one constraint message translation (`at most` rendered as Czech `at least` wording)
  - minor wording/typo inconsistencies (`url/URL`, duplicated or variant phrasing)
- Recommended maintenance sequence:
  1. Resolve fuzzy and empty translations in navigation/help and new feature sections.
  2. Run `msgfmt --check --statistics` and placeholder audits for brace-format strings.
  3. Rebuild `base.mo` and verify runtime screens for critical installer branches.
