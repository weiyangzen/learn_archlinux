# Research: `sources/arch-packaging/archinstall/archinstall/locales/ne/LC_MESSAGES/base.po`

## Purpose
Nepali gettext source catalog for `archinstall` (`base.po`). Defines human-editable translations for installer prompts, labels, warnings, and configuration workflows.

## Important Symbols / Config
- File header:
  - `Content-Type: text/plain; charset=UTF-8`
  - `Content-Transfer-Encoding: 8bit`
- Core gettext constructs:
  - `msgid` / `msgstr` pairs for English source to Nepali target.
  - Flags such as `#, python-brace-format` for format-token-sensitive entries.
  - `#, fuzzy` markers for low-confidence translations needing review.
- Quantitative structure from full-file scan:
  - Bytes: 70,000
  - Lines: 1,971
  - `msgid` entries: 609
  - Empty `msgstr`: 347
  - Fuzzy entries: 2
  - `python-brace-format` flagged entries: 26
- `msgfmt --statistics` output: `279 translated messages, 2 fuzzy translations, 327 untranslated messages.`

## Dependencies
- Primary upstream dependency: current `archinstall` source `msgid` strings (UI and logic prompts).
- Toolchain dependency: gettext utilities (`msgfmt`, `msgunfmt`) for validation and compilation to `.mo`.
- Runtime dependency chain: compiled output is consumed by installer gettext loading under `locales/ne/LC_MESSAGES/base.mo`.

## Integration Role
- Localization source of truth for Nepali within the repository.
- Covers multiple installer domains: partitioning, filesystems, encryption (LUKS/LVM/HSM), network setup, mirrors/repos, bootloader behavior, desktop/profile selection, user/auth, post-install actions, and help UI.
- Provides translated and untranslated backlog in one artifact; untranslated entries fallback to English at runtime after compile/deploy.

## Risks
- Coverage risk is high: large untranslated surface (`327` messages) indicates mixed-language UX for Nepali users.
- Format-token integrity risk: placeholders like `{}`, `{max_downloads}`, `{:16}` must remain structurally valid in translations.
- Consistency risk: terminology variance (e.g., alternate wording for same concept across old/new strings) can confuse users.
- Upstream-churn risk: newer installer features introduce strings that remain empty until translation refresh.

## Study Notes
- Catalog includes both legacy and newer variants of similar prompts (example: multiple parallel-download guidance strings and network-manager wording), indicating iterative UI evolution.
- Newer sections near file end contain many empty `msgstr`, especially for advanced flows (HSM/FIDO2, custom mirrors/repos, seat-access prompts, completion dialogs, removable bootloader mode).
- Some translated entries are explicitly fuzzy and should be prioritized for linguistic/technical review.
- Validation workflow for maintainers: edit `.po` -> run `msgfmt --statistics` -> compile `.mo` -> smoke-test installer prompts using placeholder-heavy paths.

## File Metadata
- Path: `sources/arch-packaging/archinstall/archinstall/locales/ne/LC_MESSAGES/base.po`
- Type: GNU gettext message catalogue text, UTF-8
- Mode: `-rw-r--r--`
- SHA-256: `b265624d94d0fc44939f33d115d1a7d0fdb91baa1061848d1cec173b7ff2de89`
- mtime: `2026-05-22 11:16:33` (local workspace clock)
