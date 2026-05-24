## `sources/base-system/util-linux/po/da.po` (CHUNK `chunk-100aee0d0964-00004-of-00004`)

- **Purpose**
  - Danish gettext catalog entries for util-linux user-facing text (help, errors, prompts), specifically for `term-utils/*` and `text-utils/*` in this chunk.
  - Provides localized CLI UX for tools like `script`, `scriptreplay`, `scriptlive`, `setterm`, `wall`, `write`, `bits`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`.

- **Important symbols / structure**
  - `msgid` / `msgstr`: source English string and Danish translation.
  - `#:` source references (e.g., `term-utils/script.c:934`) tie each string to exact code locations.
  - Flags:
    - `#, fuzzy` marks uncertain/outdated translations.
    - `#, c-format` requires format-token compatibility (`%s`, `%d`, `%<PRIu64>`, etc.).
  - Plural handling appears via `msgid_plural` + `msgstr[0]`/`msgstr[1]`.
  - Obsolete legacy entries are retained with `#~`, indicating historical strings no longer active in current build.

- **Config / behavior surface reflected by strings**
  - Many new/changed options are represented here (`--command`, `--output-limit`, `--table-*`, `--json`, `--color`, `--maxdelay`, `--cr-mode`, etc.).
  - Runtime validation/error pathways are visible: mutually exclusive options, parse failures, missing required args, unsupported mode/stream names, terminal capability failures.

- **Dependencies**
  - Build-time and runtime localization flow depends on GNU gettext PO/MO toolchain and libc locale handling (`setlocale`/libintl path).
  - Tight coupling to util-linux source strings: any source string drift invalidates translations or marks them fuzzy.

- **Integration role**
  - Acts as a translation boundary layer between core utilities and end users.
  - Affects operability, support, and troubleshooting quality for Danish locales across multiple executables.

- **Risks**
  - High fuzzy density suggests stale/incomplete localization coverage.
  - Several empty or mismatched `msgstr` values indicate untranslated or potentially incorrect output.
  - `c-format` entries risk runtime/QA issues if placeholders diverge from `msgid`.
  - Obsolete `#~` block is large; maintainers can mistake inactive strings for active work.

- **Study notes**
  - Prioritize review of `fuzzy` + `c-format` entries first (highest regression impact).
  - Cross-check option-help entries against current CLI behavior in `script*`, `column`, and pager tools (`more`, `pg`) because these changed significantly.
  - Treat this chunk as late-file maintenance area: active entries and many historical remnants coexist, so filtering by non-`#~` is essential during audits.
