# Research: sources/base-system/curl/docs/libcurl/symbols-in-versions

Source group: `group-001324-431a628905b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/docs/libcurl/symbols-in-versions`

**Purpose**
- Canonical inventory of libcurl public symbols with lifecycle metadata: `Introduced`, optional `Deprecated`, optional `Last`.
- Supports compatibility work for consumers targeting broad libcurl version ranges.

**Important symbols/config**
- Covers a very wide surface: `CURLOPT_*`, `CURLINFO_*`, `CURLE_*`, protocol/auth flags, SSL/backend flags, URL API (`CURLU*`/`CURLUE*`), WebSocket flags, etc.
- Includes removal windows (`Last`) for symbols that disappeared and deprecation points for migration planning.
- Version values are semantic release strings (e.g., `7.62.0`, `8.20.0`) used downstream for numeric conversion.

**Dependencies**
- Data dependency for tooling, especially `symbols.pl` in the same directory.
- Human-readable source-of-truth for API availability timelines.

**Integration role**
- Drives generated compatibility header logic (via `symbols.pl`) so downstream code can do compile-time checks like `LIBCURL_HAS(CURLOPT_X)`.

**Risks**
- If entries are missing/stale, generated compatibility checks become wrong.
- Large manually maintained table is error-prone (typos, wrong version columns, inconsistent deprecation/removal tracking).

**Study notes**
- Useful as an API-evolution map: when features appeared (HTTP/3, WebSocket, ECH, newer `CURLM*` controls).
- Good input for automated policy checks in projects that support multiple distro libcurl baselines.

---

## `sources/base-system/curl/docs/libcurl/symbols.pl`

**Purpose**
- Generates preprocessor-friendly symbol availability macros from `symbols-in-versions`.
- Produces `LIBCURL_HAS(x)` plus per-symbol `*_FIRST` and optional `*_LAST` version constants.

**Important symbols/config**
- Core macro emitted:
  - `LIBCURL_HAS(x)` checks `x_FIRST <= LIBCURL_VERSION_NUM` and, if present, `x_LAST >= LIBCURL_VERSION_NUM`.
- `str2num()` converts `major.minor.patch` into libcurl-style hex numeric form (`0xMMmmpp` packing via shifts).
- Parsing logic supports:
  - introduced + deprecated + last
  - introduced + deprecated
  - introduced-only
- Deprecation values are parsed but not emitted to output macros.

**Dependencies**
- Perl runtime (`strict`, `warnings`).
- Local file path dependency: opens `symbols-in-versions` by relative name (must run from this directory or with matching cwd).
- Output depends on libcurl header constant `LIBCURL_VERSION_NUM` from `<curl/curl.h>`.

**Integration role**
- Tooling bridge from documentation data to consumable compile-time guards for libcurl-using applications.

**Risks**
- Regex only matches symbols beginning with `CURL...`; `LIBCURL_*` lines in the data file are ignored by this script.
- Minimal robustness: no explicit error handling on file open/parse failures.
- Any formatting drift in `symbols-in-versions` can silently break extraction.

**Study notes**
- Script intentionally optimizes for compile-time feature detection across libcurl versions, reducing hard-coded numeric comparisons in client code.
- If deprecation-aware checks are needed, script/output format would require extension (currently only first/last availability is encoded).

