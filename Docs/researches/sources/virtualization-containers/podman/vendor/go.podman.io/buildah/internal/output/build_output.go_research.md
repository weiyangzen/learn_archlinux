# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/output/build_output.go

Source group: `group-035573-e01e1c8061b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/output/build_output.go`

**Purpose**
- Parses the `build --output` flag into a normalized `BuildOutputOption`.
- Supports two syntaxes:
  - Simple: `--output ./dir` or `--output -`
  - Key/value: `--output type=local,dest=./dir` or `type=tar,dest=...`

**Important symbols / configuration**
- `BuildOutputType` enum:
  - `BuildOutputInvalid` (0)
  - `BuildOutputStdout` (1): tar streamed to stdout
  - `BuildOutputLocalDir` (2)
  - `BuildOutputTar` (3)
- `BuildOutputOption`:
  - `Type BuildOutputType`
  - `Path string` (used for local dir or tar destination)
- `GetBuildOutput(buildOutput string) (BuildOutputOption, error)`:
  - Detects simple vs complex format by checking `,` and `=`.
  - Enforces required keys for complex format:
    - `type` required
    - `dest` required for `local` and `tar`
  - Allows only `type=local|tar`.
  - Converts `type=tar,dest=-` to `BuildOutputStdout`.
  - Rejects duplicates (`type`, `dest`) and unknown keys.

**Dependencies**
- Standard library only:
  - `strings` (`Contains`, `Cut`, `SplitSeq`)
  - `fmt` for structured validation errors.

**Integration role**
- Acts as a strict validation/normalization boundary before build execution logic.
- Returns canonical output intent so downstream code can branch on `Type` and use `Path` safely.

**Risks / edge cases**
- `strings.SplitSeq` is relatively new Go API; portability depends on toolchain version used by this vendored module.
- No whitespace trimming around keys/values (e.g., `type=tar, dest=foo` likely fails).
- Simple-form detection treats any value containing `,` or `=` as complex, so literal paths with these chars are not supported in simple mode.
- Error messages are good for users but upstream callers should avoid relying on exact text.

**Study notes**
- Behavior intentionally mirrors BuildKit-like UX for stdout tar (`-`).
- Canonicalization rule worth remembering: only `type=tar` may use `dest=-`; it becomes `BuildOutputStdout` with empty path.

