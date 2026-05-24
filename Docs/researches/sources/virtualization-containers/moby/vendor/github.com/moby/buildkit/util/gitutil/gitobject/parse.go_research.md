# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gitutil/gitobject/parse.go

Source group: `group-033666-4a1138ab0697`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gitutil/gitobject/parse.go`

**Purpose**
- Parses raw Git **commit/tag object payloads** (not packfile framing) into a structured `GitObject`.
- Extracts headers, message, optional signature material, and exposes typed conversion helpers (`ToCommit`, `ToTag`).
- Computes/verifies object IDs for SHA-1 and SHA-256 Git object formats.

**Important symbols / behavior**
- `type GitObject`: core parsed representation (`Type`, `Headers`, `Message`, `Signature`, `SignedData`, `Raw`).
- `Parse(raw []byte)`:
  - Detects tag vs commit via `bytes.HasPrefix(raw, []byte("object "))`.
  - Commit signature handling:
    - Detects `gpgsig ` and `gpgsig-sha256 ` multiline headers.
    - Keeps signature out of `SignedData` (needed for signature verification workflows).
  - Tag signature handling:
    - Message parsing stops when armored signature block starts (`BEGIN PGP/SSH SIGNATURE`).
  - Validates required headers:
    - Commit: `tree`, `author`, `committer`
    - Tag: `object`, `type`, `tag`, `tagger`
- `Checksum(hashFunc)`:
  - Reconstructs canonical Git object bytes as `"<type> <len>\x00" + Raw`.
  - Supports only `commit`/`tag` header strings based on `obj.Type`.
- `VerifyChecksum(sha string)`:
  - SHA length dispatch: 40 => SHA-1, 64 => SHA-256.
- `ToCommit()` / `ToTag()`:
  - Typed extraction from `Headers`.
- `parseActor(string)`:
  - Parses `Name <email> unix tz`.
  - Uses last `<...>` pair to tolerate names containing `<`.
  - Builds `time.Time` with fixed offset zone.

**Dependencies**
- Stdlib: `bytes`, `crypto/sha1`, `crypto/sha256`, `encoding/hex`, `fmt`, `hash`, `strconv`, `strings`, `time`.
- External: `github.com/pkg/errors` for formatted errors.

**Integration role**
- Utility layer inside BuildKit vendored git tooling, likely used by signature/checksum validation paths and commit/tag metadata extraction before higher-level provenance/trust logic.

**Risks / edge cases**
- Type detection heuristic (`raw` starts with `"object "`) may misclassify malformed/nonstandard commit text that begins with that prefix.
- `parseActor` timezone numeric parsing ignores `Atoi` errors (`hh, _`, `mm, _`), so malformed tz digits can silently map to zero components.
- Signature boundary logic for tags depends on exact armor start lines; unusual formatting may affect split.
- `Checksum` always assumes only commit/tag object kinds.

**Study notes**
- `SignedData` semantics differ by type:
  - Commit: excludes `gpgsig` headers.
  - Tag: includes message and appends final newline.
- Good file to pair with upstream callers that perform actual cryptographic signature verification, since this file mainly prepares canonicalized inputs.

