# Research: sources/desktop/gtk/testsuite/gtk/compose/codepoint.expected

Source group: `group-010762-59b57fb94c20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gtk/compose/basic`
- **Purpose:** Minimal compose sequence using symbolic key names.
- **Key symbols/config:** `<Multi_key> <s> <e> <q> : "!"`.
- **Dependencies:** Compose parser’s keysym-name resolution (`Multi_key`, ASCII letters).
- **Integration role:** Baseline positive case for normal token parsing.
- **Risks/study notes:** Confirms canonical `Multi_key` handling before testing edge cases.

### `sources/desktop/gtk/testsuite/gtk/compose/basic.expected`
- **Purpose:** Golden normalized output for `basic`.
- **Key symbols/config:** Header stats (`n_sequences`, `max_seq_len`, etc.) + normalized keysyms (`<Uff20> ...`).
- **Dependencies:** Deterministic compiler output format.
- **Integration role:** Regression oracle for parser/compiler output shape.
- **Risks/study notes:** Any internal encoding/stat change breaks fixture even if behavior is still user-correct.

### `sources/desktop/gtk/testsuite/gtk/compose/bepo`
- **Purpose:** Layout-specific/private keysym test.
- **Key symbols/config:** `<UFDD7> <s> : "∫"`.
- **Dependencies:** Parser acceptance of nonstandard/private-use keysym-like tokens.
- **Integration role:** Ensures non-`Multi_key` custom prefixes can compose.
- **Risks/study notes:** Private key identifiers are implementation-sensitive.

### `sources/desktop/gtk/testsuite/gtk/compose/bepo.expected`
- **Purpose:** Golden for `bepo`.
- **Key symbols/config:** Normalization keeps private codepoint form (`<Ufdd7>`), output `∫` (`U222B`).
- **Dependencies:** Stable hex-case/normalization rules.
- **Integration role:** Verifies compile-path preserves uncommon prefix symbols.
- **Risks/study notes:** Case/format normalization drift can cause noisy diffs.

### `sources/desktop/gtk/testsuite/gtk/compose/codepoint`
- **Purpose:** Test direct codepoint token input instead of named keysyms.
- **Key symbols/config:** `<Multi_key> <U73> <U6F> <U7a> : "!"`.
- **Dependencies:** Hex codepoint token parser.
- **Integration role:** Confirms parser equivalence between `<s>` and `<U73>` style.
- **Risks/study notes:** Mixed-case hex parsing correctness is implied.

### `sources/desktop/gtk/testsuite/gtk/compose/codepoint.expected`
- **Purpose:** Golden for codepoint-token parsing.
- **Key symbols/config:** Canonicalized lowercase hex (`<U6f> <U7a>`), same semantic mapping.
- **Dependencies:** Canonical output normalizer.
- **Integration role:** Guards normalization consistency.
- **Risks/study notes:** Formatting-only changes can fail test.

### `sources/desktop/gtk/testsuite/gtk/compose/comments`
- **Purpose:** Validate inline comments and full-line comments.
- **Key symbols/config:** `#` after rule, `#` as literal output via quotes, ignored comment-only line.
- **Dependencies:** Lexer comment stripping with string-literal safety.
- **Integration role:** Prevents regressions where `#` in strings is misparsed.
- **Risks/study notes:** Unterminated strings/comments are common parser bug territory.

### `sources/desktop/gtk/testsuite/gtk/compose/comments.expected`
- **Purpose:** Golden for comment behavior.
- **Key symbols/config:** 3 retained rules; literal `"#"` preserved.
- **Dependencies:** Correct tokenization boundary between value and comment.
- **Integration role:** Confirms no accidental rule loss due to comments.
- **Risks/study notes:** Good quick check for lexer refactors.

### `sources/desktop/gtk/testsuite/gtk/compose/cycle`
- **Purpose:** Negative test for include-cycle handling.
- **Key symbols/config:** `include "cycle"` self-include.
- **Dependencies:** Include resolver with cycle detection.
- **Integration role:** Ensures parser terminates safely on recursive includes.
- **Risks/study notes:** No `.expected` here suggests test likely asserts failure path/diagnostic.

### `sources/desktop/gtk/testsuite/gtk/compose/hex`
- **Purpose:** Escape decoding test for hex escapes in output string.
- **Key symbols/config:** `"\x23fe\X23F3"` (lower/upper `x`).
- **Dependencies:** String escape decoder, Unicode output assembly.
- **Integration role:** Validates multi-byte character emission from escapes.
- **Risks/study notes:** Case-insensitive escape prefix handling is explicitly covered.

### `sources/desktop/gtk/testsuite/gtk/compose/hex.expected`
- **Purpose:** Golden for hex escape decoding.
- **Key symbols/config:** Output becomes `⏾⏳`; `n_chars` reflects extra stored chars.
- **Dependencies:** Accurate char counting/stat computation.
- **Integration role:** Regression check for decoder + metadata counters.
- **Risks/study notes:** Counter fields are sensitive to internal representation changes.

### `sources/desktop/gtk/testsuite/gtk/compose/include`
- **Purpose:** Include semantics plus local override/removal.
- **Key symbols/config:** `include "included"`, override same key with `"!"`, delete entry via empty string `""`.
- **Dependencies:** Include ordering, replacement precedence, deletion semantics.
- **Integration role:** Core merge behavior test for layered compose files.
- **Risks/study notes:** Precedence bugs can silently change active keymaps.

### `sources/desktop/gtk/testsuite/gtk/compose/include.expected`
- **Purpose:** Golden for include+override behavior.
- **Key symbols/config:** Only one final sequence remains (`sss -> "!"`).
- **Dependencies:** Correct pruning of removed rule.
- **Integration role:** Ensures empty-output means delete, not empty replacement.
- **Risks/study notes:** Ambiguity between deletion and empty text is critical.

### `sources/desktop/gtk/testsuite/gtk/compose/included`
- **Purpose:** Included base file used by `include`.
- **Key symbols/config:** Defines `sss -> "XO"` and `aaa -> "Aaah!"`.
- **Dependencies:** Relative include path resolution.
- **Integration role:** Fixture dependency for include merge tests.
- **Risks/study notes:** Changes here affect `include` tests transitively.

### `sources/desktop/gtk/testsuite/gtk/compose/long`
- **Purpose:** Stress long key sequences and long replacement strings (including emoji).
- **Key symbols/config:** 10-key and 4-key sequences; outputs `🧀` and long text with `💫`.
- **Dependencies:** Max sequence length handling, UTF-8/Unicode storage.
- **Integration role:** Capacity/limits test for trie and string table.
- **Risks/study notes:** Boundary bugs likely around length accounting and sorting.

### `sources/desktop/gtk/testsuite/gtk/compose/long.expected`
- **Purpose:** Golden for long-sequence behavior.
- **Key symbols/config:** `max_seq_len: 11`, `n_chars: 32`, sorted output order.
- **Dependencies:** Stable ordering and metadata generation.
- **Integration role:** Verifies compile-time data structure sizing.
- **Risks/study notes:** Ordering may not match input order; parser likely canonicalizes.

### `sources/desktop/gtk/testsuite/gtk/compose/match`
- **Purpose:** Matching/eligibility rules with mixed valid/invalid prefixes.
- **Key symbols/config:** Contains valid `Multi_key` rules, a non-`Multi_key` single rule `<q>`, and private prefix `<UFDD7>`.
- **Dependencies:** Rule filter/acceptance policy for what gets compiled.
- **Integration role:** Ensures only intended compose-prefix rules survive.
- **Risks/study notes:** Distinguishes parser acceptance from final matcher eligibility.

### `sources/desktop/gtk/testsuite/gtk/compose/match.expected`
- **Purpose:** Golden for match filtering.
- **Key symbols/config:** Only 4 `Multi_key` sequences emitted; `<q>` and `<UFDD7>` dropped.
- **Dependencies:** Backend matcher constraints.
- **Integration role:** Confirms matcher-targeted compilation subset behavior.
- **Risks/study notes:** Policy changes here can alter user-visible compose behavior.

### `sources/desktop/gtk/testsuite/gtk/compose/multi`
- **Purpose:** Multiple independent `Multi_key` mappings.
- **Key symbols/config:** 3 sequences of different lengths.
- **Dependencies:** Trie branching/order normalization.
- **Integration role:** Baseline multi-rule compile behavior.
- **Risks/study notes:** Useful for sanity after parser refactors.

### `sources/desktop/gtk/testsuite/gtk/compose/multi.expected`
- **Purpose:** Golden for multi-rule output.
- **Key symbols/config:** `n_sequences: 3`, canonical sorted order (`sas`, `seq`, `ub23`).
- **Dependencies:** Deterministic key ordering.
- **Integration role:** Detects nondeterministic output regressions.
- **Risks/study notes:** Sorting criterion must stay stable across platforms.

### `sources/desktop/gtk/testsuite/gtk/compose/nofile`
- **Purpose:** Negative include test for missing file handling.
- **Key symbols/config:** `include "testsuite/gtk/compose/nosuchfile"`.
- **Dependencies:** Include path resolution and error reporting.
- **Integration role:** Ensures missing includes fail predictably.
- **Risks/study notes:** No `.expected` implies failure-path assertion in harness.

### `sources/desktop/gtk/testsuite/gtk/compose/octal`
- **Purpose:** Octal escape decoding test.
- **Key symbols/config:** `"\041"` expected to map to `"!"`.
- **Dependencies:** Octal parser in string escape logic.
- **Integration role:** Complements hex escape coverage.
- **Risks/study notes:** Escape parsing precedence (`\0`-prefixed sequences) can be error-prone.

### `sources/desktop/gtk/testsuite/gtk/compose/octal.expected`
- **Purpose:** Golden for octal escape decoding.
- **Key symbols/config:** Same normalized sequence as `basic`, output `!`.
- **Dependencies:** Decoder equivalence across literal/octal forms.
- **Integration role:** Prevents regression where octal escapes are treated literally.
- **Risks/study notes:** Another metadata-sensitive fixture.

### `sources/desktop/gtk/testsuite/gtk/compose/single`
- **Purpose:** Single-key sequence test (no `Multi_key` prefix).
- **Key symbols/config:** `<q> : "qq"`.
- **Dependencies:** Compiler support for length-1 compose entries.
- **Integration role:** Checks non-prefixed direct mapping path.
- **Risks/study notes:** Interaction with matcher policies differs from `match` case.

### `sources/desktop/gtk/testsuite/gtk/compose/single.expected`
- **Purpose:** Golden for single-key rule.
- **Key symbols/config:** `max_seq_len: 1`, output stored as multi-char string (`n_chars: 3`).
- **Dependencies:** Single-node trie/index encoding.
- **Integration role:** Validates shortest-path compile behavior.
- **Risks/study notes:** Char-count includes terminator/encoding details, so fragile to format internals.

### `sources/desktop/gtk/testsuite/gtk/compose/strings`
- **Purpose:** String literal handling and escaping.
- **Key symbols/config:** Mixed outputs: plain text, octal (`\121\122`), escaped quote/backslash (`"\"\\`).
- **Dependencies:** String lexer/unescape pipeline.
- **Integration role:** Ensures literal correctness for generated text payloads.
- **Risks/study notes:** Backslash/quote handling is a common regression source.

### `sources/desktop/gtk/testsuite/gtk/compose/strings.expected`
- **Purpose:** Golden for string decoding.
- **Key symbols/config:** `\121\122` becomes `QR`, escaped text preserved, `n_chars: 9`.
- **Dependencies:** Correct unescape and output re-escaping in dump format.
- **Integration role:** Regression oracle for round-trip text representation.
- **Risks/study notes:** Dump-format escaping must stay consistent with parser expectations.

### `sources/desktop/gtk/testsuite/gtk/compose/system`
- **Purpose:** System compose import smoke test.
- **Key symbols/config:** `include "%L"` locale-dependent include token.
- **Dependencies:** Runtime locale/compose-file discovery.
- **Integration role:** Bridges test suite with real system compose database.
- **Risks/study notes:** Highly environment-sensitive by design.

### `sources/desktop/gtk/testsuite/gtk/compose/system.expected`
- **Purpose:** Large golden snapshot of compiled system compose table.
- **Key symbols/config:** Massive entry set (`n_sequences: 4709`, `n_index_size: 39`, etc.), includes many scripts/symbol classes.
- **Dependencies:** Exact upstream system compose data, locale, parser normalization behavior.
- **Integration role:** End-to-end regression guard for full real-world compose ingestion.
- **Risks/study notes:** Most brittle fixture in this group; distro/locale updates can invalidate counts and long-tail mappings.

