# Research: sources/arch-packaging/archinstall/archinstall/locales/fi/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext message catalog (`.mo`) for Finnish (`fi`) localization of `archinstall` base UI/CLI strings. This is runtime-consumed translation data, not source-editable translation text.

## File Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/fi/LC_MESSAGES/base.mo`
- Size: `65318` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog entries detected: `687 messages`
- Extracted header evidence (via `msgunfmt`):
  - `Language: fi`
  - `X-Generator: Poedit 2.3`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: Aron R, Github aronmr-1`

## Important Symbols / Config
- Translation keys mirror `msgid` strings from `base.po`.
- Placeholder-bearing entries (`{}`, `{name}`-style) are preserved for runtime formatting.
- Plural behavior configured for Finnish via `Plural-Forms` in catalog header.

## Dependencies
- Produced from the paired source file: `base.po`.
- Consumed by Python gettext/i18n loading in `archinstall` locale resolution.
- Requires locale directory convention: `.../locales/fi/LC_MESSAGES/base.mo`.

## Integration Role
- Loaded at runtime when Finnish locale is selected.
- Drives installer prompts, labels, warnings, and workflow guidance in Finnish.
- Acts as deployable artifact for packaging/release; normally regenerated, not hand-edited.

## Risks
- Binary artifact drift risk if `.po` changes are not recompiled into `.mo`.
- Placeholder mismatch risk (format tokens) can cause runtime interpolation failures.
- Linguistic quality issues in source translations propagate directly to user-facing installer UX.

## Study Notes
- Treat `.mo` as build output for review/provenance; perform semantic edits in `.po` only.
- Useful validation path: regenerate `.mo` from `.po`, then compare message counts and spot-check critical formatted entries.
