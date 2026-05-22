# Research: `sources/arch-packaging/pacman/doc/translation-help.asciidoc`

## Purpose
Translator onboarding and workflow guide for pacman/libalpm message catalogs and related tooling.

## Important Symbols / Config
- Translation platform: Transifex project/team workflow
- Two catalog domains: `lib/libalpm/po` and front-end `po` resources
- Suggested commands: `tx pull/push`, `meson setup`, `meson compile` POT targets, `msgmerge`, `msginit`
- Pre-release “string freeze” process and incremental update path
- Notes on PO formatting, line breaks, and `.mo` testing deployment paths

## Dependencies
- Depends on gettext toolchain (`msgmerge`, `msginit`), Transifex client, meson build targets.

## Integration Role
Enables localization maintenance outside core code changes while keeping message catalogs synchronized with source.

## Risks
- Outdated operational details are acknowledged in-document; contributors may follow stale steps.
- Partial or delayed upload near release freeze can ship incomplete translations.

## Study Notes
- Clear distinction between quick Transifex workflow and advanced local POT regeneration workflow.
