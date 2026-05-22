# Research: sources/base-system/acl/po/pl.po

## Purpose
Polish (`pl`) gettext catalog for ACL package messages.

## Important Symbols / Config
- Header: `Project-Id-Version: acl-2.3.1`, `POT-Creation-Date: 2021-03-16`, `PO-Revision-Date: 2022-05-20`, `charset=UTF-8`.
- Contains full translations for core tools and diagnostic flows.
- No fuzzy markers detected.

## Dependencies
- Coupled to ACL source msgids and gettext build rules.

## Integration Role
Provides high-coverage Polish interface text for ACL administration commands.

## Risks
- Despite no fuzzy markers, differences between POT and evolving source could still introduce untranslated additions after upgrades.
- Multi-line help indentation in translated text may render unevenly in some terminals.

## Study Notes
This is one of the better-maintained locale files (recent revision, no fuzzy). Good candidate baseline for validating msgid churn handling.
