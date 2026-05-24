## `sources/base-system/util-linux/po/de.po` (CHUNK `00001/00004`, bytes `0-262144`)

- **Purpose**
  - German gettext catalog for `util-linux`, translating user-facing CLI/help/error text.
  - This chunk mainly covers storage/partitioning and filesystem tooling (`disk-utils`, `libfdisk`, parts of `libmount`, shared headers).

- **Important symbols/configuration**
  - PO header metadata is present and current for this snapshot:
    - `Project-Id-Version: util-linux 2.42-rc2`
    - `POT-Creation-Date: 2026-04-01`
    - `PO-Revision-Date: 2026-03-29`
    - `Language: de`, `charset=UTF-8`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Core translation primitives:
    - `msgid` / `msgstr`
    - `msgid_plural` + indexed `msgstr[0]`, `msgstr[1]`
    - `#, c-format` markers for format-string-checked entries.
  - Source linkage uses `#:` references back to C files (e.g., `disk-utils/fdisk.c`, `libfdisk/src/gpt.c`).

- **Dependencies**
  - GNU gettext workflow (`xgettext`/`msgmerge`/`msgfmt`) for extraction, merge, compile.
  - Runtime locale resolution (`LANG`/`LC_MESSAGES`) in util-linux programs.
  - Tight coupling to upstream `msgid` text in C sources; changes there directly affect catalog validity.

- **Integration role**
  - Acts as a cross-cutting localization layer for many binaries/libraries:
    - Partition tools: `fdisk`, `cfdisk`, `sfdisk`, `partx`, `blockdev`, etc.
    - FS/swap tools: `fsck*`, `mkfs*`, `mkswap`, `swaplabel`.
    - Library/userland messaging from `libfdisk`, `libmount`, shared includes.
  - Compiled `.mo` output determines German UX consistency across the base-system toolchain.

- **Risks**
  - `c-format` entries are high-risk: placeholder mismatches (`%s`, `%ju`, `%<PRIu64>`, etc.) can break output or runtime behavior.
  - High churn surface: many referenced source files imply frequent msgid drift and potential stale translations.
  - Apparent translation quality inconsistencies/typos exist in this chunk (wording/grammar/option spelling), which can reduce clarity even when technically valid.
  - Quoting and option-name fidelity matters for destructive operations (`write`, `--wipe`, partition changes); mistranslation can mislead users.

- **Study notes**
  - Prioritize automated validation: `msgfmt --check --check-format` on this file.
  - Audit destructive-operation prompts/help text first (partition/swap/write flows).
  - Track terminology consistency (partition/disklabel/signature/wipe/boot flags) using the glossary comments near the header.
  - On later chunks, verify whether style/terminology drift increases across subsystems or translator eras.
