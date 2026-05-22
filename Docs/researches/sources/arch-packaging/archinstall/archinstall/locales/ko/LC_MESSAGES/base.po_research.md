# Research: sources/arch-packaging/archinstall/archinstall/locales/ko/LC_MESSAGES/base.po

## Purpose
Korean (`ko`) gettext catalog source for `archinstall` interactive UI and logs. It localizes installer prompts, validation errors, disk/network/profile configuration menus, and post-install options.

## Important symbols/config
- File format: GNU gettext PO (`UTF-8`), 2014 lines.
- Header metadata:
  - `Language: ko`
  - `Last-Translator: An Jaebeom <ajb8533296@gmail.com>`
  - `X-Generator: Poedit 3.1.1`
- Message inventory (from local tooling):
  - `572` `msgid` entries detected in source.
  - `239 translated`, `157 fuzzy`, `175 untranslated` (`msgfmt --statistics`).
- Formatting markers used throughout:
  - Python brace placeholders (`{}`, `{max_downloads}`, `{error}`) and `#, python-brace-format` flags.
  - UI control literals: `ESC`, `CTRL+C`, `TAB`.
  - Multi-line help/menu strings and prompt-style trailing `: ` strings.

## Dependencies
- Consumed by GNU gettext tooling (`msgfmt`, `msgunfmt`) during locale build/packaging.
- Runtime dependency on archinstall i18n lookup path (`archinstall/locales/ko/LC_MESSAGES/base.mo`).
- Placeholder compatibility depends on caller-side Python formatting contracts in archinstall code.

## Integration role
- Source-of-truth editable localization file for Korean.
- Feeds build step to produce `base.mo` binary catalog used at runtime.
- Impacts user-facing safety/clarity in critical flows: partitioning, encryption, networking, credentials, bootloader, mirror/repository setup.

## Risks
- Coverage gap risk: large untranslated/fuzzy portion means mixed-language installer UX.
- Placeholder mismatch risk: fuzzy or outdated entries can drop/alter brace fields, causing formatting errors or degraded prompts.
- Semantic drift risk: newer features (LVM/LUKS variants, custom mirrors/repos, U2F, wifi flows, removable bootloader path) appear only partially localized.
- Terminology consistency risk (e.g., older `hard drive` phrasing vs newer `device` phrasing) may confuse users.

## Study notes
- The file includes both legacy and newer strings, indicating upstream evolution across multiple archinstall releases.
- Several strings are intentionally blank (`msgstr ""`), not just fuzzy, so translation completion needs explicit pass.
- At least one translated capacity string appears semantically incorrect (`/home` minimum translated as Arch Linux maximum), worth targeted QA review.
- Recommended next maintenance pass: run `msgfmt --check --statistics` plus placeholder diff checks against template/POT before release packaging.
