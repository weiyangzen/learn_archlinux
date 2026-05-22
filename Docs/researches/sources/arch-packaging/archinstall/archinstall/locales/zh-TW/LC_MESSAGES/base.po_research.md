# Research: sources/arch-packaging/archinstall/archinstall/locales/zh-TW/LC_MESSAGES/base.po

## Purpose
Authoritative Traditional Chinese gettext source catalog for `archinstall` base text domain. This text file defines translatable installer strings before compilation to `.mo`.

## Important Symbols / Config
- Header metadata:
- `Language: zh_TW`
- `Plural-Forms: nplurals=1; plural=0;`
- `Content-Type: text/plain; charset=UTF-8`
- `PO-Revision-Date: 2025-08-10 11:45+0800`
- `X-Generator: Lokalize 25.04.3`
- Uses standard gettext entry model: `msgid` source + `msgstr` translation.
- Includes formatter-sensitive entries (`{}`, `{max_downloads}`, and brace-formatted templates).
- Contains at least one fuzzy item (`#, fuzzy` on `Select regions`).

## Dependencies
- Upstream source text (`base.pot`-like generation in `archinstall` i18n workflow).
- Compiled with gettext tooling (`msgfmt`) into `base.mo` for runtime.
- Consumed by translators/editors (Lokalize metadata suggests KDE Lokalize usage).

## Integration Role
- Central localization resource for zh_TW installer UX:
- Menu actions and controls.
- Disk partitioning, filesystem, encryption, LVM, Btrfs messaging.
- Network, mirrors/repositories, user/account setup, post-install flows.
- Runtime only uses compiled MO, so PO impacts behavior indirectly through build/release pipeline.

## Risks
- Compilation check reports: `509 translated messages, 1 fuzzy translation`; fuzzy entries can ship unclear or incorrect UI if not resolved.
- Placeholder semantics are inconsistent in some translations (e.g., maximum/minimum wording appears swapped in some parallel-download guidance), risking user confusion.
- Divergence from `base.mo` metadata suggests deployed runtime strings may lag behind PO updates unless rebuild is enforced.
- Duplicate/similar strings with slight text variants increase maintenance burden and inconsistency risk.

## Study Notes
- File length: `1795` lines, indicating broad installer surface coverage.
- Translation quality is generally complete, but targeted QA should prioritize:
- Fuzzy entries.
- Numeric/constraint prompts.
- Security-sensitive prompts (password/encryption wording).
- Formatting placeholder fidelity tests should be part of i18n CI before packaging.
