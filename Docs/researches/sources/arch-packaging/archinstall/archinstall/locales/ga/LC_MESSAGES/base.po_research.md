# Research: sources/arch-packaging/archinstall/archinstall/locales/ga/LC_MESSAGES/base.po

## Purpose
Editable Irish (`ga`) gettext translation source for `archinstall` message domain `base`. It localizes installer prompts, menu labels, warnings, and status texts that appear across interactive installation workflows.

## Important symbols/config
- Header metadata:
  - `Language: ga`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.4.4`
  - `Last-Translator: Aindriú Mac Giolla Eoin <aindriu80@gmail.com>`
- Path contract: `locales/ga/LC_MESSAGES/base.po`
- Uses mixed message styles:
  - plain strings
  - multiline strings
  - `python-brace-format` strings with `{}`/named placeholders
  - many `#, fuzzy` entries indicating tentative/needs-review translations.

## Quantitative status (from local tooling)
- File size: 63,594 bytes
- Line count: 2,340
- `msgfmt --statistics`:
  - 390 translated
  - 134 fuzzy
  - 150 untranslated
- Indicates partial coverage with substantial review backlog.

## Dependencies
- Upstream template source: `locales/base.pot`
- Generation/update script: `locales/locales_generator.sh`
  - `msgmerge` updates `.po` against `base.pot`
  - `msgfmt` compiles to sibling `.mo`
- Runtime consumer: `archinstall/lib/translationhandler.py` via gettext domain `base`.

## Integration role
- Single authoritative human-maintained Irish translation source.
- Feeds runtime localization after compilation to `base.mo`.
- Directly impacts UX quality for Irish-language install sessions including critical flows:
  - disk/partition encryption options
  - network setup and mirror/repository selection
  - bootloader options, profile selection, and completion prompts.

## Risks
- High fuzzy/untranslated count means many strings may fall back to English, creating mixed-language UX.
- Several security/installation-critical prompts are untranslated or fuzzy (password flows, encryption details, network/wifi dialogs), increasing misunderstanding risk.
- `python-brace-format` entries require strict placeholder parity with `msgid`; translator edits can introduce runtime formatting failures if placeholders diverge.
- Terminology consistency risk: multiple near-duplicate prompts exist (legacy/new wording), making translation coherence harder.

## Study notes
- Use `msgfmt -c` in CI/local checks to catch syntax/placeholder issues early.
- Prioritize review of fuzzy blocks concentrated in latter file sections (newer UI strings and workflow expansions).
- Because `translationhandler` computes translation percent from catalog size, improving non-fuzzy translated entries directly improves displayed completion percentage.
