# Research: sources/input/libxkbcommon/test/data/locale/locale.alias

Source group: `group-022781-70bfaaf52a4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/test/data/locale/compose.dir`

- **Purpose**
  - Fixture table mapping `locale -> Compose file` (actually stored as `compose-file-path` then full locale name), used to test locale compose-table lookup behavior.
  - Mirrors legacy X locale database format, including broad charset coverage and UTF-8 mappings.

- **Important symbols/configuration**
  - Two-column records: `<compose_path> <locale_full_name>`.
  - Contains both non-UTF encodings (ISO-8859-*, KOI8, CP12xx, Big5, GBK, etc.) and UTF-8 locales.
  - File appears **duplicated in two syntaxes**:
    - plain key form: `iso8859-1/Compose    en_US.ISO8859-1`
    - colon key form: `iso8859-1/Compose:   en_US.ISO8859-1`
  - This strongly suggests parser-compat testing for both delimiter styles.

- **Dependencies**
  - Depends on actual compose data files referenced by relative paths (e.g., `iso8859-1/Compose`, `zh_CN/Compose`, `en_US.UTF-8/Compose`).
  - Consumed with `locale.alias` and `locale.dir` as a coordinated locale-resolution dataset.

- **Integration role**
  - Acts as the compose-resolution layer after locale canonicalization (likely alias expansion first, then compose mapping).
  - Enables regression tests across many historical locale/encoding combinations.

- **Risks / anomalies**
  - Very large, manually maintained table; high drift/duplication risk.
  - Duplicate whole dataset (plain + colon) increases edit mistakes.
  - Mixed formatting (tabs/spaces) can hide accidental diffs.
  - Some entries may be legacy/nonstandard locale tags; updates must preserve test intent.

- **Study notes**
  - Treat as authoritative fixture input, not normalization source.
  - Verify tests handle both syntaxes and duplicated records deterministically.
  - Cross-check canonical locale targets against `locale.alias` to understand end-to-end resolution.

---

## `sources/input/libxkbcommon/test/data/locale/locale.alias`

- **Purpose**
  - Alias map from many locale spellings/legacy names/vendor variants to canonical locale names.
  - Exercises locale normalization logic (case, punctuation, encoding labels, `@modifier`, historical OS aliases).

- **Important symbols/configuration**
  - Two-column records: `<alias> <canonical-locale>`.
  - Includes huge variant coverage: case changes, `ISO-8859-*` spellings, vendor codepages (`microsoft-cp1251`), `@euro`, `@latin`, `@devanagari`, etc.
  - Also duplicated in two syntaxes (plain and colon-suffixed alias keys), like `compose.dir`.
  - Contains special comments documenting nonstandard historical behavior (e.g., HPUX/SCO aliases, Estonian charset note).

- **Dependencies**
  - Feeds canonical locale names expected by `compose.dir` and `locale.dir`.
  - Depends on parser tolerating comments, duplicates, and non-ASCII/legacy bytes.

- **Integration role**
  - First-stage locale canonicalization fixture in tests: user/environment locale string -> canonical locale token.
  - Provides broad backwards-compatibility corpus for X locale semantics.

- **Risks / anomalies**
  - **Conflicting duplicate alias keys** exist (e.g., `ur` appears with different targets), which can create order-dependent behavior.
  - Apparently inconsistent/possibly typo data (e.g., `en_ZW.utf8 -> en_ZS.UTF-8`).
  - Mojibake/non-UTF text appears in legacy names (e.g., `bokm�l`, `fran�ais`), which may intentionally test byte-handling but is brittle.
  - Repeated entries and large duplication amplify maintenance error probability.

- **Study notes**
  - When studying resolver behavior, confirm duplicate-key policy: first-wins vs last-wins.
  - Compare canonical outputs here against actual availability in `compose.dir`/`locale.dir`; mismatches may be intentional test cases.
  - Preserve ordering if parser semantics are order-sensitive.

---

## `sources/input/libxkbcommon/test/data/locale/locale.dir`

- **Purpose**
  - Fixture mapping canonical locale names to `XLC_LOCALE` database files (`<dir>/XLC_LOCALE`), analogous to compose mapping but for X locale definitions.

- **Important symbols/configuration**
  - Two-column records: `<xlc_path> <locale_full_name>`.
  - Includes broad legacy encodings plus UTF-8 block.
  - Contains explicit note: `UTF-8 locales don't work correctly yet. Work in progress.` (part of fixture text).
  - Entire content is duplicated in plain and colon-suffixed-key forms, same as the other files.

- **Dependencies**
  - Depends on referenced `XLC_LOCALE` files in sibling directories (`iso8859-1/XLC_LOCALE`, `ja/XLC_LOCALE`, etc.).
  - Works with `locale.alias` (canonicalization) and `compose.dir` (compose lookup) as a complete locale test corpus.

- **Integration role**
  - Supplies locale-database file resolution path used by tests that emulate X locale loading behavior.
  - Likely validates parser compatibility, encoding mapping, and fallback behavior.

- **Risks / anomalies**
  - Duplicate full table (plain + colon) and inconsistent whitespace increase edit risk.
  - Some mappings look suspicious/inconsistent (example pattern: ISO8859-15 locales mapped to `iso8859-1/XLC_LOCALE` in multiple places); may be intentional compatibility behavior but should be treated carefully.
  - Legacy/obsolete locale names and charsets can be misinterpreted as bugs when they are fixture intent.

- **Study notes**
  - Analyze this file together with `locale.alias` and `compose.dir` as a 3-step resolution graph:
    1. alias -> canonical locale
    2. canonical locale -> XLC locale DB (`locale.dir`)
    3. canonical locale -> compose table (`compose.dir`)
  - If modifying, keep both syntax blocks synchronized and verify ordering-sensitive behavior in tests.

