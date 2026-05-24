# Research: sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/format/format.go

Source group: `group-034539-9aec218849ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/format/diff.go`

**Purpose**
Provides unified-diff rendering for test output, with special handling to make whitespace-only changes visible.

**Important symbols / configuration**
- `const contextLines = 2`: fixed diff context window.
- `type DiffConfig {A, B, From, To}`: input texts and optional file labels.
- `UnifiedDiff(conf DiffConfig) string`: main entrypoint; computes grouped opcodes and formats hunks.
- `hasWhitespaceDiffLines(...)`: detects hunks where content differs only by whitespace.
- `visibleWhitespaceLine(...)`: maps whitespace to visible glyphs (`·`, `▷`, `▽`, `↵`, `↓`, fallback `�` for other Unicode spaces).
- `formatRangeUnified(start, stop int)`: unified-diff range formatting.
- `formatLines(...)`: writes prefixed lines and patches missing trailing newline display.

**Dependencies**
- Stdlib: `bytes`, `fmt`, `strings`, `unicode`.
- Internal: `gotest.tools/v3/internal/difflib` (`NewMatcher`, grouped opcodes).

**Integration role**
- Acts as formatting layer over `difflib`, likely used by assertion/error-reporting paths to produce human-readable diffs in test failures.
- Header rendering is conditional on `From`/`To`; diff body still produced without labels.

**Risks / edge cases**
- `formatLines` indexes `lines[len(lines)-1]`; relies on opcode invariants that passed slices are non-empty. If violated upstream, this panics.
- Whitespace-visibility mode is enabled per entire diff when any group is whitespace-only, which can make all shown lines use glyph substitutions.
- Uses non-ASCII markers; useful for clarity but may render inconsistently in limited terminals/fonts.

**Study notes**
- Behavior differs from stock unified diff mainly in whitespace visualization and newline-missing handling.
- Good target for tests: mixed whitespace edits, Unicode whitespace, and no-trailing-newline cases.

---

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/format/format.go`

**Purpose**
Small helper utilities for composing assertion/test messages from varargs.

**Important symbols / configuration**
- `Message(msgAndArgs ...interface{}) string`:
  - `0 args` -> `""`
  - `1 arg` -> `fmt.Sprintf("%v", arg0)`
  - `>=2 args` -> treats `arg0` as format string, applies `arg1...`
- `WithCustomMessage(source string, msgAndArgs ...interface{}) string`:
  - Merges `source` and formatted custom message as `"source: custom"` when both exist.

**Dependencies**
- Stdlib only: `fmt`.

**Integration role**
- Normalizes message formatting in test helper/assertion paths so callers can pass optional custom messages consistently.

**Risks / edge cases**
- `Message` does `msgAndArgs[0].(string)` for `>=2` args; panics if first arg is not a string.
- Formatting errors are delegated to `fmt.Sprintf` semantics (e.g., mismatched verbs produce `%!` output rather than panic).

**Study notes**
- API mirrors common Go test-helper style (`msgAndArgs ...interface{}`), but with stricter type expectation in multi-arg mode.
- Useful to audit call sites for non-string first argument when passing multiple message args.

