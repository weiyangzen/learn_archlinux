# Research: sources/arch-packaging/pacman/lib/libalpm/po/zh_TW.po

## Purpose
Traditional Chinese (`zh_TW`) gettext catalog for `libalpm` user-visible messages in pacman operations. It covers package lifecycle, repository sync, dependency/conflict detection, signature verification, hooks, download pipeline, filesystem/sandbox controls, and generic ALPM error mapping.

## Important Symbols / Config
- Header metadata:
  - `Language: zh_TW`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Catalog shape observed:
  - `msgid`: 235
  - `msgstr`: 235
  - `#, fuzzy`: 0
  - `msgid_plural`: 0 in current file content
- Format-string integrity: `msgfmt --check-format` passes.

## Dependencies
- Loaded by gettext at runtime when locale resolves to `zh_TW`.
- Tightly coupled with `lib/libalpm/*.c` message IDs and upstream POT evolution.
- Depends on consistent placeholder fidelity in high-volume transaction/error code paths.

## Integration Role
- Provides near-complete Traditional Chinese observability for libalpm runtime behavior.
- Includes modern sandbox strings (Landlock/seccomp/download sandbox), so it supports diagnosis of both legacy and hardening-related execution failures.
- Acts as the primary operator-facing surface for Taiwanese users in pacman/libalpm workflows.

## Risks
- No empty translations detected (`TOTAL_EMPTY_MSGSTR=0`), but there are occasional terminology/style inconsistencies in older wording (e.g., mixed phrasing for similar actions), which can reduce perceived polish.
- Some strings contain unusual or potentially awkward lexical choices in hook-related lines; technically correct integration but possible comprehension friction for less technical users.
- Header revision metadata is historically old relative to POT date, so header recency is not a reliable freshness indicator.

## Study Notes
- File is structurally healthy: complete entry coverage, no fuzzy markers, and successful format validation.
- Broad subsystem coverage mirrors `uk`/`zh_CN`, indicating synchronized message-domain scope across locales.
- From a maintenance standpoint, this is the strongest of the three in completeness, with improvements mainly editorial/consistency-focused.
