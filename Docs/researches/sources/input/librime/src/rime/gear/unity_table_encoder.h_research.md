# Research: sources/input/librime/src/rime/gear/unity_table_encoder.h

Source group: `group-022711-8b81b8d2d95a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/librime/src/rime/gear/unity_table_encoder.h`

### Purpose
Declares `UnityTableEncoder`, a table-oriented encoder/collector for Rime that bridges user dictionary phrase handling with reverse-lookup-based code translation. It appears designed for “unity table” behavior where dictionary entries and lookup keys may be normalized/prefixed.

### Important symbols and configuration
- `class UnityTableEncoder : public TableEncoder, public PhraseCollector`
  - Dual role:
    - `TableEncoder` side: encoding/entry creation and word-to-code translation.
    - `PhraseCollector` side: phrase retrieval pipeline.
- Constructor: `UnityTableEncoder(UserDictionary* user_dict)`
  - Requires an external `UserDictionary`; ownership is not explicit here.
- `bool Load(const Ticket& ticket);`
  - Runtime initialization hook, likely schema/config-driven via `Ticket`.
- `void CreateEntry(const string& word, const string& code_str, const string& weight_str);`
  - Ingests lexical entries with explicit code and weight text forms.
- `bool TranslateWord(const string& word, vector<string>* code);`
  - Converts word to one or more codes, likely through reverse lookup dictionary.
- `size_t LookupPhrases(UserDictEntryIterator* result, const string& input, bool predictive, size_t limit = 0, string* resume_key = NULL);`
  - Phrase query API with predictive mode, pagination (`resume_key`), optional result cap.
- Prefix helpers (static):
  - `HasPrefix`, `AddPrefix`, `RemovePrefix`
  - Key normalization layer for unity-table namespace/marker semantics.
- Members:
  - `UserDictionary* user_dict_`
  - `the<ReverseLookupDictionary> rev_dict_` (lazy/shared smart holder in Rime style)

### Dependencies
- Internal headers:
  - `<rime/common.h>`
  - `<rime/algo/encoder.h>`
- Forward declarations:
  - `Ticket`, `ReverseLookupDictionary`, `UserDictionary`
- Inheritance ties this class to Rime encoder and phrase collection interfaces, so behavior is constrained by those base contracts.

### Integration role
Sits in `gear/`, suggesting it is a pluggable engine component used by input-method processing. It likely:
1. Loads runtime resources/config (`Load`).
2. Adds or updates user entries (`CreateEntry`).
3. Resolves word↔code mapping (`TranslateWord`) through reverse dictionary.
4. Serves phrase candidates to higher-level search/composition flow (`LookupPhrases`), including predictive retrieval and continuation paging.

### Risks / caveats
- Raw pointer `user_dict_` implies lifecycle coupling; potential dangling access if owner frees first.
- Multiple inheritance (`TableEncoder`, `PhraseCollector`) can hide subtle contract/override expectations.
- Prefix mutation helpers are low-level and static; inconsistent usage across call sites can cause key mismatch bugs.
- `weight_str` and `code_str` are stringly-typed inputs, so parse/validation robustness depends on implementation (not visible here).

### Study notes
- Next files to inspect for concrete behavior:
  - corresponding implementation `.cc` for parsing, prefix conventions, and error handling.
  - base class interfaces in `rime/algo/encoder.h` to confirm required semantics.
  - `ReverseLookupDictionary` and `UserDictionary` APIs to understand ownership, thread assumptions, and lookup complexity.
- Key questions for deeper review:
  - What exact prefix format is used and why?
  - How `predictive` alters query path in `LookupPhrases`.
  - Whether `Load` can fail partially and what fallback behavior exists.

