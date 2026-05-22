# Research: sources/arch-packaging/archinstall/archinstall/locales/en/LC_MESSAGES/base.po

## Purpose
`base.po` is the canonical English gettext message catalog source for archinstall’s UI and installer prompts. It defines the default `msgid` strings and provides the translatable template structure used across all locales.

## Important Symbols / Config
- Header block fields:
  - `Language: en`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.3`
- Entry style:
  - Large set of `msgid` entries with empty `msgstr` (English source-as-default pattern)
  - Multiple `#, python-brace-format` markers indicating `{}`/named-placeholder formatting expectations
- Count snapshot from this file:
  - `msgid` lines: 675 total (includes header `msgid ""`), so ~674 functional message entries
- Domain coverage in strings (representative):
  - Disk/partition/LVM/LUKS flows
  - Network configuration flows
  - Profile/desktop/greeter/package selection
  - Input validation and error messaging
  - Save/export configuration prompts

## Dependencies
- Toolchain:
  - `xgettext` extracts source `tr(...)` strings into `locales/base.pot`
  - `msgmerge` updates this `.po` against `base.pot`
  - `msgfmt` compiles to `base.mo`
  - Workflow is scripted in `archinstall/locales/locales_generator.sh`
- Runtime consumer:
  - `archinstall/lib/translationhandler.py` uses `gettext.translation('base', ...)` to load compiled catalogs
  - `tr(message)` helper and `builtins._` wiring provide deferred translation behavior

## Integration Role
- English `.po` acts as both:
  - Source locale catalog (`en/LC_MESSAGES/base.po`)
  - Practical baseline for all other locale updates (content parity and placeholder shape)
- Since many `msgstr` are empty in English, runtime output maps to `msgid` text, which is expected for default language behavior.

## Risks
- Placeholder integrity risk:
  - `python-brace-format` entries require strict placeholder compatibility with code-side `.format(...)` calls.
- Terminology drift / duplication risk:
  - Similar strings exist in multiple variants (e.g., punctuation/newline/casing differences), increasing translator burden and inconsistency risk.
- Catalog freshness risk:
  - If `base.pot` is not refreshed, new `tr(...)` strings may be missing from locale workflows (mitigated by generator `check` command).
- UX quality risk:
  - Typos in source strings (e.g., occasional spelling issues) propagate into default English and downstream translation references.

## Study Notes
- This file is operationally central to installer UX text correctness.
- Validation hooks worth using during maintenance:
  - `locales_generator.sh check` for syntax, anti-pattern (`tr(f"...")`), and POT freshness checks.
- For English, empty `msgstr` is intentional; changing to explicit copies of `msgid` is unnecessary noise unless policy changes.
