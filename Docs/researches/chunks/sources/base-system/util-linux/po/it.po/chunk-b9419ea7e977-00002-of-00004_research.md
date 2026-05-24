## `sources/base-system/util-linux/po/it.po` (chunk `b9419ea7e977-00002-of-00004`)

**Purpose**
- Italian gettext catalog for `util-linux` user-facing strings.
- This chunk is mostly CLI help text, diagnostics, and column descriptions for many binaries (`login-utils`, `misc-utils`, `schedutils`, `sys-utils`).

**Important symbols / configuration cues**
- `msgid` / `msgstr`: source English string and Italian translation.
- `#, fuzzy`: translation needs review; often auto-carried and potentially incorrect.
- `msgid_plural` / `msgstr[0|1]`: plural handling (Italian plural forms apply globally via PO header, not visible in this chunk).
- `#, c-format`: format-string contract must preserve placeholders/order/types.
- Inline maintainer notes like `# FIXME UPSTREAM: unqote` indicate known upstream text issues/typos being tracked.

**Dependencies**
- Runtime: GNU gettext/libintl locale loading (`it` locale selection at runtime).
- Build/tooling: gettext pipeline (`xgettext`, `msgmerge`, `msgfmt`) and source references back to C files (e.g., `login-utils/lslogins.c`, `misc-utils/lsblk.c`, `sys-utils/hwclock.c`).

**Integration role**
- Central localization layer shared by many commands (`lslogins`, `su`, `sulogin`, `lsfd`, `findmnt`, `lsblk`, `dmesg`, `fstrim`, `hwclock`, etc.).
- Impacts help UX, safety prompts, error clarity, and script/operator interpretation in Italian environments.

**Risks observed in this chunk**
- High volume of empty `msgstr ""` means fallback to English or untranslated output.
- Many `fuzzy` entries look semantically wrong (some translated with unrelated legacy strings), which can mislead users.
- Security/destructive-path text appears here (`wipefs`, `blkdiscard`, auth/session tools); mistranslation risk is operationally significant.
- `c-format` entries must be validated carefully to avoid placeholder mismatch regressions.
- Chunk ends mid-entry, so local consistency cannot be fully verified from this slice alone.

**Study notes / next checks**
- Prioritize review of `fuzzy` + empty translations for high-impact commands: `su/sulogin`, `wipefs`, `blkdiscard`, `findmnt`, `lsblk`, `dmesg`.
- Run `msgfmt --check` on `it.po` to catch format/plural issues.
- Diff against upstream `util-linux` `po/it.po` to resolve stale fuzzy strings and FIXME comments.
- Spot-check command help for option correctness where source wording changed (many new flags visible in this chunk).
