# Research: sources/input/fcitx5/test/addon/fcitx5/data/QuickPhrase.mb

Source group: `group-022640-3b7745cfa58b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/test/addon/fcitx5/data/QuickPhrase.mb`

**Purpose**
- Minimal test data for Fcitx5 QuickPhrase behavior: maps trigger text `ABCD` to output `abcd`.

**Important symbols / configuration**
- Single entry: `ABCD abcd`
- Likely `key value` (or `input output`) dictionary format with whitespace separator.
- No comments, metadata, or headers present.

**Dependencies**
- Consumed by Fcitx5 test/addon logic that loads `.mb` QuickPhrase tables.
- Depends on parser support for plain text line-based mappings.

**Integration role**
- Serves as a deterministic fixture in addon tests under `test/addon/fcitx5/data/`.
- Useful for verifying lookup/substitution correctness and case handling with a simple pair.

**Risks / limitations**
- Extremely narrow coverage (one mapping only).
- Does not exercise edge cases: multiple entries, duplicates, comments, Unicode, spacing variants, or malformed lines.
- Case-sensitivity expectations are not documented here; behavior depends on loader/test code elsewhere.

**Study notes**
- To understand full behavior, inspect tests that reference this file and QuickPhrase loader/parser implementation.
- Compare with richer `.mb` fixtures (if any) to infer full format rules.

