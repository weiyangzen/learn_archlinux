# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/cachedigest/digest.go

Source group: `group-033651-7fc18d4d17d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/cachedigest/db.go`

- **Purpose**: Persistent backing store for digest “debug frames” keyed by digest string, using BoltDB (`bbolt`).
- **Important symbols/config**:
  - `DB{db *bbolt.DB, wg sync.WaitGroup}`: wraps DB handle + async write coordination.
  - `defaultDB`, `SetDefaultDB`, `GetDefaultDB`: global singleton used by package-level helpers.
  - `bucketName = "byhash"`: single Bolt bucket for all records.
  - `FromBytes`, `NewHash`, `Get`, `All`, `Wait`, `Close`: core API.
- **Dependencies**:
  - `go.etcd.io/bbolt` for local KV persistence/transactions.
  - `github.com/opencontainers/go-digest` for digest parsing/normalization.
  - `github.com/pkg/errors` for wrapped/sentinel errors.
- **Integration role**: Bridges hash computation (`Hash.Sum`) with recoverable provenance frames for later debugging/introspection (`Get`, `All`).
- **Risks/edge cases**:
  - Async `saveFrames` swallows encode/write errors (comment says optional logging).
  - `Get` ignores `ctx`; `All` checks `ctx` only before `ForEach` starts, not per item.
  - `Close` waits for in-flight async writes; callers must not abandon process before `Wait/Close`.
  - Uses `sync.WaitGroup.Go`; compatibility depends on Go toolchain version.
- **Study notes**:
  - `Get` only returns `FrameIDData` and `FrameIDSkip`; `FrameIDType` is extracted separately into `typ`.
  - Keys are reparsed/normalized as digest strings before lookup to prevent malformed key usage.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/cachedigest/digest.go`

- **Purpose**: Hashing API that captures both checksum and structured “frames” of what was hashed, plus recursive record expansion.
- **Important symbols/config**:
  - `Type` enum-like strings (`json`, `string`, `digest-list`, `file-list`, etc.).
  - `Hash` struct: wraps `hash.Hash` + frame capture buffer.
  - `Write`: stores raw data frame copies (`FrameIDData`).
  - `WriteNoDebug`: hashes bytes but stores only skipped byte count (`FrameIDSkip`, 4-byte little-endian length).
  - `Sum`: emits SHA256 digest and persists frames via DB.
  - `Record` + `LoadSubRecords`: reconstruct dependency graph by extracting embedded digests.
- **Dependencies**:
  - `go-digest` for canonical digest objects.
  - `bklog` for non-fatal warnings during subrecord expansion.
  - `regexp` (`shaRegexpOnce`) for digest discovery in string payloads.
- **Integration role**: Main producer/consumer-facing API for cachedigest, relying on `db.go` for persistence and `frame.go` encoding.
- **Risks/edge cases**:
  - `LoadSubRecords` recursively follows discovered digests without explicit cycle detection.
  - Type-driven parsing is heuristic for `TypeString`/`TypeFileList`; malformed content logs warnings and continues.
  - `WriteNoDebug` length accumulation uses `uint32`; very large contiguous skipped segments could overflow.
- **Study notes**:
  - `TypeDigestList` and `TypeFileList` are NUL-delimited parsing paths (`bytes.SplitSeq(..., []byte{0})`).
  - Subrecord loading tolerates partial failures (warn + continue), so graphs may be incomplete but still usable.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/cachedigest/frame.go`

- **Purpose**: Binary wire/storage format for frame sequences.
- **Important symbols/config**:
  - `FrameIDType=1`, `FrameIDData=2`, `FrameIDSkip=3`.
  - `Frame{ID, Data}` payload unit.
  - `encodeFrames`: concatenates `[id:uint32][len:uint32][data]` using **big-endian**.
  - `decodeFrames`: strict parser; rejects truncation/trailing garbage with `ErrInvalidEncoding`.
- **Dependencies**:
  - `encoding/binary` for endian conversions.
  - sentinel error from package (`ErrInvalidEncoding`), wrapped with stack via `pkg/errors`.
- **Integration role**: Shared serialization boundary between in-memory frame capture (`digest.go`) and Bolt value bytes (`db.go`).
- **Risks/edge cases**:
  - No semantic validation of unknown `FrameID`; decode accepts any numeric ID.
  - `decodeFrames` frame `Data` slices reference original byte backing array (safe for read-only use, but mutable aliasing if reused).
- **Study notes**:
  - Endianness is mixed by design: frame headers are big-endian, while `FrameIDSkip` payload length inside `digest.go` is little-endian; readers must treat these as separate layers.

