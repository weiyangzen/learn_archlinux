# Research: sources/virtualization-containers/moby/vendor/github.com/transparency-dev/formats/log/checkpoint.go

Source group: `group-034046-f53b313c1069`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/transparency-dev/formats/log/README.md`
- **Purpose**: Defines the reusable transparency-log checkpoint wire format (body + signed-note envelope), aligned with Go `sumdb` conventions but not signature-scheme-locked.
- **Important format rules**:
  - Body first 3 required lines: `Origin`, decimal `Size`, base64 `Root Hash`.
  - Envelope: body, one blank line, then one or more signature lines (`— <identity> <keyhint+sig>`).
  - Signatures commit to body bytes (including body trailing newline, excluding blank separator newline).
- **Configuration/constraints**:
  - `Origin` should be unique (URI-like recommended), but clients must treat it as opaque.
  - Only one signature per log identity should appear; first signature should be the issuing log.
  - Optional `otherdata` must still obey sumdb note text constraints (no blank-line structure breakage).
- **Dependencies**: Relies conceptually on `golang.org/x/mod/sumdb/note` format and key-hint behavior.
- **Integration role**: Serves as protocol contract for log operators, witnesses, and clients exchanging/merging checkpoints.
- **Risks**:
  - `otherdata` that varies per fetch (e.g., request timestamp) can make same-size checkpoints unmergeable.
  - Origin collisions or weak naming conventions reduce operator clarity and safety.
- **Study notes**: Read this before `checkpoint.go`/`note.go`; it explains why parse logic returns trailing body bytes and why mergeability is a core design concern.

### `sources/virtualization-containers/moby/vendor/github.com/transparency-dev/formats/log/checkpoint.go`
- **Purpose**: Implements minimal checkpoint body model plus marshal/unmarshal for the 3-line required format.
- **Important symbols**:
  - `type Checkpoint { Origin string; Size uint64; Hash []byte }`
  - `Marshal() []byte`: emits `Origin\nSize\nBase64(Hash)\n`.
  - `Unmarshal(data []byte) (rest []byte, err error)`: parses first 3 lines and returns trailing bytes (`otherdata`).
- **Dependencies**: `bytes.SplitN`, `strconv.ParseUint`, `encoding/base64`, `fmt/errors`.
- **Integration role**: Core parser/serializer used after signature verification (`note.go`), and likely by producers when constructing checkpoint text.
- **Risks**:
  - No canonical validation beyond parseability (e.g., no origin policy, no hash-length checks).
  - `ParseUint` accepts `+` prefix; README says no leading zeroes, but code does not enforce strict canonical decimal form.
  - Returned `rest` is raw and unvalidated.
- **Study notes**: `SplitN(..., 4)` is key: preserves all post-third-line bytes as opaque extension data.

### `sources/virtualization-containers/moby/vendor/github.com/transparency-dev/formats/log/identifier.go`
- **Purpose**: Derives deterministic log ID from origin for distributor/witness lookup paths.
- **Important symbol**:
  - `ID(origin string) string`: computes `sha256("o:" + origin)` and hex-encodes.
- **Dependencies**: `crypto/sha256`, `fmt`.
- **Integration role**: Stable mapping from human-facing origin string to fixed identifier namespace.
- **Risks**:
  - Any origin byte change changes ID completely (normal but operationally sensitive).
  - No normalization/canonicalization; caller must ensure consistent origin formatting.
- **Study notes**: `"o:"` domain-separates this hash space from other potential ID derivations.

### `sources/virtualization-containers/moby/vendor/github.com/transparency-dev/formats/log/note.go`
- **Purpose**: Verifies signed checkpoint notes and returns parsed checkpoint + optional `otherdata` + underlying parsed note.
- **Important symbol**:
  - `ParseCheckpoint(chkpt, origin, logVerifier, otherVerifiers...)`
    - Builds verifier list with log verifier first.
    - Calls `note.Open` for signature verification.
    - Requires presence of *log* signature (`KeyHash` + `Name` match).
    - Unmarshals `n.Text` via `Checkpoint.Unmarshal`.
    - Enforces expected `origin`.
- **Dependencies**: `golang.org/x/mod/sumdb/note`, local `Checkpoint` parser.
- **Integration role**: Security gate between raw checkpoint bytes and trusted structured data.
- **Risks**:
  - Verification requires exact verifier identity/hash pairing; misconfigured verifier set causes hard failure.
  - Only checks that log signature exists; does not enforce higher-level policies (e.g., required witness count).
  - `otherdata` remains opaque to this layer.
- **Study notes**: Return of `*note.Note` even on some parse/origin errors is useful for diagnostics and signature introspection.

### Cross-file synthesis
- **Flow**: `note.go` verifies envelope signatures -> `checkpoint.go` parses mandatory body -> `identifier.go` gives stable distribution ID; README is normative spec behind all behaviors.
- **Primary operational hazards**: origin consistency, non-canonical body fields, and `otherdata` design choices that break checkpoint mergeability.

