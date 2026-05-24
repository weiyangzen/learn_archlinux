# Research: sources/base-system/e2fsprogs/po/en@boldquot.header

Source group: `group-001554-1f2efaac1ec8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/po/e2fsprogs.pot`
- **Purpose:** Master gettext POT template for `e2fsprogs` (notably `e2fsck`, `mke2fs`, `tune2fs`, `resize2fs`, `libext2fs`), containing translatable UI/error/progress strings and metadata (`Project-Id-Version`, `POT-Creation-Date`, plural-form placeholder, etc.).
- **Important symbols/config:**
  - `@`-expansion system used by `e2fsck/problem.c` messages (`@i`, `@b`, `@S`, etc.), with explicit translator guidance.
  - Custom `%` dynamic expansions (`%i`, `%b`, `%Iu`, `%Dn`, `%B`, etc.) documented in-file; these are **not normal printf positional formats**.
  - Mixed gettext flags like `c-format` and `no-c-format` to control format checking.
  - Large `msgid` inventory spans pass stages (`Pass 1..5`), journal/orphan/quota/extents/casefold/encryption paths, and lib error catalogs.
- **Dependencies:** GNU gettext toolchain (`xgettext/msgfmt` flow), runtime NLS usage in many C modules listed by `#:` references, and `e2fsck/message.c`/`problem.c` formatting logic.
- **Integration role:** Central i18n contract between source code and all locale `.po` files; build and runtime localization quality depend on this template staying aligned with code.
- **Risks:**
  - Translator mistakes in `@`/custom `%` tokens can corrupt diagnostics or crash formatting paths.
  - Treating custom `%` patterns like regular printf positional formats is explicitly warned against and can break output.
  - High churn surface: this file aggregates strings across many subsystems, so stale catalogs are likely after code updates.
- **Study notes:** If debugging localized output, inspect `e2fsck/problem.c` + `e2fsck/message.c` first, then confirm token preservation in locale `.po` via `msgfmt --check-format` and targeted runtime tests.

## `sources/base-system/e2fsprogs/po/en@boldquot.header`
- **Purpose:** Header comments for special `en@boldquot` locale behavior: convert ASCII quote substitutes into typographic Unicode quotes and render quoted text in bold.
- **Important symbols/config:** Documents mappings from `` ` ' " `` to U+2018/U+2019/U+201C/U+201D, plus VT100/XTerm bold-face assumption.
- **Dependencies:** Gettext locale variant mechanism (`en@boldquot`), iconv transliteration behavior, terminal encoding/capability (UTF-8 vs ISO-8859-1 vs ASCII; ANSI escape support).
- **Integration role:** Provides translator/maintainer rules for quote-style catalogs so CLI text can display smart quotes (and bold emphasis) without non-ASCII `msgid`s.
- **Risks:** Bold escape-sequence assumptions may fail or look noisy on non-VT100-like terminals/log collectors; transliteration differs across iconv implementations.
- **Study notes:** Compare against `en@quot` to isolate styling-only differences; validate in real terminals before enabling broadly.

## `sources/base-system/e2fsprogs/po/en@quot.header`
- **Purpose:** Header comments for `en@quot` locale behavior: quote substitution only (smart single/double quotes), no bold styling.
- **Important symbols/config:** Same ASCII-substitute-to-Unicode quote mapping guidance and encoding fallback notes as `en@boldquot`, minus bold-face behavior.
- **Dependencies:** Gettext locale variant support and iconv/terminal encoding behavior.
- **Integration role:** Baseline “smart quotes” English variant for message presentation where typographic quotes are desired without extra terminal formatting.
- **Risks:** Rendering/transliteration inconsistency on legacy terminals; possible visual mismatch with tools expecting plain ASCII punctuation.
- **Study notes:** Use `en@quot` as safer default variant when unsure about terminal escape support; reserve `en@boldquot` for environments known to handle ANSI styling well.

