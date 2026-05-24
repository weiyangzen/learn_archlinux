# Research: sources/virtualization-containers/buildah/internal/output/build_output_test.go

Source group: `group-027271-d2983635e4ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/internal/output/build_output.go`

**Purpose**
Parses `build --output` flag values into a structured `BuildOutputOption` used by internal build output handling.

**Important symbols / configuration**
- `type BuildOutputType int`: enum-like output mode.
- Constants:
  - `BuildOutputInvalid`
  - `BuildOutputStdout` (`-` or `type=tar,dest=-`)
  - `BuildOutputLocalDir` (filesystem directory output)
  - `BuildOutputTar` (tar file output)
- `type BuildOutputOption struct { Type; Path }`: parsed result; `Path` meaningful for local/tar destinations.
- `GetBuildOutput(buildOutput string)`: core parser/validator.
  - Simple mode: no `,` and no `=`:
    - `"-"` => stdout tar stream.
    - otherwise => local dir path.
  - Complex mode: comma-separated `key=value` pairs:
    - supports `type=local|tar` and `dest=...`
    - rejects duplicate keys, unknown keys, missing required keys, invalid type values.
  - Special case: `dest=-` only legal with `type=tar`, then normalized to `BuildOutputStdout`.

**Dependencies**
- Standard library only: `fmt` (errors), `strings` (parsing helpers including `SplitSeq` and `Cut`).

**Integration role**
Acts as input normalization/validation boundary between CLI flag text and downstream build/export logic. It ensures consumers get a typed output target instead of re-parsing raw strings.

**Risks / edge cases**
- Uses `strings.SplitSeq`, which depends on newer Go versions; portability risk if toolchain is older.
- No trimming of whitespace around keys/values (`type=tar, dest=/tmp` would likely fail).
- Empty segments (e.g., trailing comma) surface as format errors; behavior is strict.
- `BuildOutputTar` with non-`-` `dest` remains distinct from stdout path, so callers must handle both tar-to-file and tar-to-stdout paths correctly.

**Study notes**
The function intentionally mirrors BuildKit-style UX for `-` and key/value format while enforcing a narrower accepted schema (`type` + `dest` only).


### `sources/virtualization-containers/buildah/internal/output/build_output_test.go`

**Purpose**
Provides unit coverage for successful parse paths of `GetBuildOutput`.

**Important symbols / configuration**
- Single table-driven test `TestGetBuildOutput`.
- Current positive cases:
  - `"-"` => `BuildOutputStdout`
  - `"/tmp"` => `BuildOutputLocalDir` with path
  - `"type=local,dest=/tmp"` => `BuildOutputLocalDir` with path
- Uses `require.NoErrorf` and `assert.Equal` for validation.

**Dependencies**
- `testing`
- `github.com/stretchr/testify/assert`
- `github.com/stretchr/testify/require`

**Integration role**
Validates baseline compatibility for common CLI forms and protects against regressions in happy-path parsing.

**Risks / gaps**
- No negative-path tests (missing keys, duplicates, bad type, unknown key, illegal `dest=-` combos).
- No coverage for `type=tar,dest=...` and `type=tar,dest=-` normalization to stdout.
- No whitespace/format-robustness tests.

**Study notes**
Test scope is minimal and currently sanity-level; parser behavior is stricter and broader than what tests currently assert.

