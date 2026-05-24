# Research: sources/desktop/plasma-workspace/runners/bookmarks/autotests/chrome/chrome-config-home/Chrome-Bookmarks-SecondProfile.json

Source group: `group-013112-9d3c54ef21f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/runners/bookmarks/autotests/chrome/chrome-config-home/Chrome-Bookmarks-Sample.json`

**Purpose**  
Fixture data for Chrome bookmark parsing tests in Plasma’s bookmarks runner. It models a realistic primary profile with bookmarks across major root folders.

**Important symbols/configuration**  
- Top-level keys: `checksum`, `roots`, `version`.
- `roots` includes `bookmark_bar`, `other`, `synced` with Chrome-like folder names.
- Node schema uses `type` (`folder`/`url`), `name`, `id`, `date_added`, optional `date_modified`, and `url` for URL entries.
- Includes nested folder coverage: `other -> somefolder -> bookmark in somefolder`.
- Timestamp fields are string-encoded numeric values (Chrome-style).

**Dependencies**  
- Depends on test-side JSON reader and bookmark model mapper in the Chrome runner autotests.
- Implicit dependency on expected Chrome bookmark schema fields used by parser logic.

**Integration role**  
- Baseline “full-ish” profile fixture validating:
  - root traversal,
  - URL extraction from multiple roots,
  - nested folder recursion,
  - handling of empty root (`synced.children: []`).

**Risks**  
- Schema drift risk if Chrome changes field names/required fields.
- `checksum` may be ignored by parser; if tests start validating it, fixture maintenance burden increases.
- String timestamps can cause parsing assumptions (numeric conversion, ordering) if parser behavior changes.

**Study notes**  
- Good canonical fixture for regression tests of hierarchical parsing.
- Useful as a comparison anchor for reduced/minimal profile fixtures (like second profile).


### FILE: `sources/desktop/plasma-workspace/runners/bookmarks/autotests/chrome/chrome-config-home/Chrome-Bookmarks-SecondProfile.json`

**Purpose**  
Secondary-profile fixture for multi-profile bookmark discovery tests, with intentionally smaller structure.

**Important symbols/configuration**  
- Top-level keys present: `checksum`, `roots`.
- `roots.bookmark_bar.children` is empty.
- `roots.other.children` contains one URL entry: `bookmark in secondProfile` -> `https://secondprofile.com/`.
- Omits several fields seen in the sample fixture (for example `version`, full root metadata on `other`, `synced` root).

**Dependencies**  
- Consumed by same Chrome bookmark test parser, but exercises tolerance for partial/minimal structures.
- Relies on parser behavior around missing optional keys and reduced root set.

**Integration role**  
- Complements the sample fixture by testing profile isolation and cross-profile aggregation logic.
- Validates that bookmarks can still be extracted when only subset roots/metadata are present.

**Risks**  
- If parser is strict about full Chrome schema, this fixture can fail after validation tightening.
- Missing `version`/root metadata may mask differences between permissive and strict parsing modes.
- Reused `checksum` from sample may be misleading if any checksum verification is introduced.

**Study notes**  
- This is a targeted “minimal second profile” case, not a full schema mirror.
- Pairing this with the sample fixture likely supports tests for multiple Chrome profile directories and merged result sets.

