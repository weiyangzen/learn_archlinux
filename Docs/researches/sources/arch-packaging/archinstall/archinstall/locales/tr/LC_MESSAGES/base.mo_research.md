# Research: sources/arch-packaging/archinstall/archinstall/locales/tr/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext message catalog (`.mo`) for Turkish (`tr`) localization of `archinstall` base UI/messages. This is runtime-consumed i18n data, not source-editable translation text.

## Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/tr/LC_MESSAGES/base.mo`
- Type: GNU message catalog (little-endian), revision `0`
- Size: `60678` bytes
- Permissions: `-rw-r--r--`
- Mtime: `May 22 11:16:33 2026`
- Catalog entries: `582`
- Hash table: size `787`, offset `9340`
- Original table offset: `28`
- Translation table offset: `4684`

## Important Symbols / Config Shape
- Standard gettext header present in entry `msgid ""` with key fields:
  - `Language: tr`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.8`
  - `PO-Revision-Date: 2025-12-31 16:10+0100`
- Placeholder-bearing strings are embedded and must preserve formatting semantics at runtime:
  - Brace-format (`{}`/named braces) strings: `77`
  - Percent-format strings: `3`
  - Multi-line strings containing `\n`: `36`

## Dependencies
- Consumed by Python gettext stack used by `archinstall` runtime.
- Functionally generated from corresponding `.po` source (`base.po`) during localization build/packaging workflow.

## Integration Role
- Loaded when `archinstall` runs in Turkish locale context.
- Provides translated prompts/errors/options across installer domains (disk layout, bootloader, networking, profiles, encryption, mirrors, post-install actions).
- Verified sample key presence in binary catalog:
  - `Choose an audio server`
  - `Select bootloader to install`
  - `Hyprland needs access to your seat ...`
  - `Btrfs snapshot type: {}`

## Risks
- Binary artifact is not review-friendly for translators; direct edits are brittle and should be avoided.
- Placeholder integrity is critical. Any mismatch between source placeholders and translated placeholders can cause runtime formatting failures.
- Contains zero empty translations in compiled output (`582/582` non-empty), so semantic quality issues may still exist even when entries are present.

## Study Notes
- This file is structurally healthy (valid magic/header, no UTF-8 decode replacement artifacts found).
- Best maintenance path is editing `base.po` then regenerating `.mo`; treat this file as build output.
- Keep `.mo` and `.po` synchronized to avoid stale runtime translations.
