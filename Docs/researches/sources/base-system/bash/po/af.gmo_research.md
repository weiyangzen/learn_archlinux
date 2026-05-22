# Research: sources/base-system/bash/po/af.gmo

## Purpose
Compiled GNU message object (`.gmo`) for Afrikaans locale used at runtime by gettext-enabled Bash installations.

## Metadata / Provenance
- Path: `sources/base-system/bash/po/af.gmo`
- Size: 1040 bytes
- Type: GNU message catalog (little endian), revision 0.0, 13 messages
- Magic/header bytes (`xxd`): starts with `de 12 04 95` (GNU MO magic)

## Binary Content Context
- `msgunfmt` shows header metadata and a very small subset of translations (13 total), e.g.:
  - `%s: is a directory` -> `%s: is 'n gids`
  - `no job control in this shell` -> `geen taakbeheer in hierdie dop nie`
  - `syntax error` -> `sintaksfout`
- Header indicates `Project-Id-Version: bash 2.0`; output header is UTF-8 encoded text.

## Dependencies
- Generated from corresponding PO inputs using `msgfmt`/`gmsgfmt` rules in `po/Makefile` flow.
- Installed to locale tree as `$(DOMAIN).mo`/catalog artifact.

## Integration Role
Runtime localization payload for Afrikaans in the built/distributed Bash package.

## Risks
- Tiny catalog size relative to current PO indicates likely legacy/minimal translation coverage if shipped as-is.
- Header/version drift can hide stale catalog state compared with newer POT content.

## Study Notes
- As a binary artifact, source-of-truth for editable translation remains `af.po`.
