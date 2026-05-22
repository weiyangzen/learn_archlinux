# Research: `sources/arch-packaging/aurweb/po/sr_RS.po`

## Purpose
Serbian (Serbia) locale catalog (`sr_RS`) for `aurweb`; intended as regional variant but currently minimally localized.

## Important symbols and config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/archlinux/aurweb/-/issues`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `PO-Revision-Date: 2011-04-10 13:21+0000`
  - `Language: sr_RS`
  - `Plural-Forms: nplurals=3; ...`
- `#, php-format`: 66 entries.
- `msgid_plural`: 5 entries.
- Coverage profile:
  - 526 effective entries
  - 4 translated
  - 522 untranslated
  - 0 fuzzy

## Dependencies
- gettext PO catalog parsing/compilation.
- aurweb locale selection and fallback behavior when strings are untranslated.
- Placeholder/plural correctness rules still apply even when coverage is low.

## Integration role
Acts mostly as a placeholder locale. In practice, users selecting `sr_RS` will see predominantly English text with only a very small subset translated.

## Risks
- Extreme incompleteness (~0.8% translated) effectively negates localization value.
- High fallback reliance can create inconsistent UX and potential confusion in critical flows.
- Maintenance burden: locale exists but is functionally unmaintained.
- Same comment-level reference typo (`templaets/...`) is present.

## Study notes
- This file appears to have stalled after initial setup and a handful of translations.
- Practical strategy options are either substantial translation investment or de-prioritization/removal from active locale offerings.
