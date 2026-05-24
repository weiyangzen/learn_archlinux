# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/filecache/compilationcache.go

Source group: `group-029003-7f08803ea905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `compilationcache.go`

**Purpose**
Defines the `filecache` package contract for persisting compiled Wasm machine code across `wazero.Runtime` lifecycles, reducing recompilation overhead after runtime restart/close.

**Important symbols / configuration**
- `type Cache interface`
  - `Get(key Key) (io.ReadCloser, ok bool, err error)`: lookup by content key; `ok=false, err=nil` means miss.
  - `Add(key Key, content io.Reader) error`: store validated compiled artifact bytes.
  - `Delete(key Key) error`: purge unusable/stale entries (notably version mismatch cases).
- `type Key = [sha256.Size]byte`
  - 256-bit identifier, likely derived from deterministic compilation inputs.

**Dependencies**
- `crypto/sha256` for key size/type.
- `io` for stream-oriented cache I/O (`Reader`/`ReadCloser`).

**Integration role**
This is the abstraction boundary between wazero’s compiler/runtime and any persistence backend (filesystem or other). It enables swapping cache implementations without changing compiler logic.

**Risks / caveats**
- `Get` payload is trusted by caller path and bypasses fresh Wasm validation on cache hit; backend integrity is security-critical.
- Interface does not encode metadata (version/TTL/signature), so correctness depends on key design and caller invalidation behavior.

**Study notes**
- Check where `Key` is computed to confirm what inputs are hashed (Wasm bytes, wazero version, arch/OS, compiler flags).
- Trace call sites of `Delete` to understand stale-entry detection policy.

---

### `file_cache.go`

**Purpose**
Implements `Cache` as a filesystem-backed cache (`fileCache`) storing one entry per key as a file under a configured directory.

**Important symbols / configuration**
- `New(dir string) Cache`: public constructor.
- `fileCache{dirPath string}`: root cache directory.
- `path(key Key) string`: filename = hex(key), path joined under `dirPath`.
- `Get`: `os.Open`; maps `ENOENT` to cache miss.
- `Add`: write-through-temp-file then `os.Rename` for atomic publish:
  1. `os.CreateTemp(dirPath, fileName+".*.tmp")`
  2. `io.Copy`
  3. `file.Sync`
  4. close
  5. `os.Rename(temp, final)`
- `Delete`: `os.Remove`, ignores not-found.

**Dependencies**
- `encoding/hex` for key→filename encoding.
- `os`, `io` for file operations.
- `path` + `filepath` for path construction/splitting.
- `errors` for `os.ErrNotExist` handling.

**Integration role**
Concrete default backend used by wazero to persist compiled outputs between process/runtime instances; expected to satisfy the `Cache` interface from `compilationcache.go`.

**Risks / caveats**
- No explicit directory creation in `Add`; failure if `dirPath` missing.
- Uses `path.Join` (slash semantics) with local FS paths; usually okay on Unix, potentially less idiomatic cross-platform than `filepath.Join`.
- No locking/version metadata/checksum verification in file format.
- `os.Rename` atomicity assumptions depend on same filesystem; temp is created in target dir so this is mostly handled.

**Study notes**
- Verify initialization path ensures `dirPath` exists and has permissions.
- Inspect key-generation logic for collision resistance and version scoping.
- If hardening is needed: add signatures/checksums, TTL/eviction, and optional fsync on directory for stronger durability guarantees.

