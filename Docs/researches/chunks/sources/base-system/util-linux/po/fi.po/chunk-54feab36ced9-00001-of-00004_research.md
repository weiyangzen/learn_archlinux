## `sources/base-system/util-linux/po/fi.po` (chunk 1/4)

- **Purpose:** Finnish gettext catalog for `util-linux`; maps English UI/CLI strings (`msgid`) to Finnish (`msgstr`) for many tools (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `mount/login`-related libs, etc.).
- **Important symbols/configuration:**
  - PO header metadata: `Project-Id-Version: util-linux 2.32-rc2`, `POT-Creation-Date: 2026-04-01`, `PO-Revision-Date: 2018-03-17`, `Language: fi`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Source anchors via `#:` (e.g., `disk-utils/...`, `libfdisk/src/...`, `libmount/src/...`) show where each string is used in code.
  - Many entries marked `#, fuzzy` and several with empty `msgstr ""` indicate untranslated or low-confidence translations.
  - Includes pluralized entries (`msgid_plural` / `msgstr[0..1]`) and many `c-format` strings with printf placeholders.
- **Dependencies:** GNU gettext toolchain (`xgettext/msgmerge/msgfmt`), runtime locale environment (`LANG/LC_MESSAGES`), and exact format-spec compatibility with C source placeholders.
- **Integration role:** This file is loaded at runtime when Finnish locale is active, affecting help text, errors, warnings, and destructive prompts across core disk/filesystem/login utilities.
- **Risks:**
  - **Staleness risk:** POT is from 2026 while translation revision is 2018, so new/changed messages may be untranslated or fuzzy.
  - **Safety/UX risk:** Disk-operation confirmations and warnings rely on precise wording; mistranslation can increase operator error.
  - **Format risk:** Any placeholder mismatch in translated `c-format` strings can cause runtime formatting issues.
  - **Consistency risk:** Mixed untranslated/fuzzy strings produce uneven Finnish UX.
- **Study notes:** Next chunks should be checked for (1) placeholder integrity, (2) destructive-action prompts (`write/wipe/delete`) translation quality, (3) completion status trends (fuzzy/empty counts), and (4) terminology consistency for partition/filesystem vocabulary.
