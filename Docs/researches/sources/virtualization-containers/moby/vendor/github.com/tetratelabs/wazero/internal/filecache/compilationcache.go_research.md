# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/filecache/compilationcache.go

Source group: `group-034008-a29b859b354c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/filecache/compilationcache.go`

**Purpose**
Defines the core cache contract used by wazero’s compiler pipeline to persist compiled wasm machine code beyond a single `wazero.Runtime` lifetime, reducing recompilation cost on future runs.

**Important symbols / configuration**
- `type Cache interface`
  - `Get(key Key) (io.ReadCloser, ok bool, err error)`: cache lookup; cache miss is `ok=false, err=nil`.
  - `Add(key Key, content io.Reader) error`: store compiled artifact bytes exactly as provided.
  - `Delete(key Key) error`: purge invalid entry (notably on wazero version mismatch).
- `type Key = [sha256.Size]byte`: fixed 256-bit key (SHA-256-sized identifier).

**Dependencies**
- `crypto/sha256` for key size/type.
- `io` for reader/closer abstraction.

**Integration role**
This is the abstraction boundary between compiler/runtime internals and storage implementation. Any backend (file, memory, remote, signed store) can plug in if it preserves byte fidelity and miss/error semantics.

**Risks / caveats**
- Cached content bypasses wasm re-validation on retrieval (explicitly documented), so correctness/trust shifts to cache integrity and versioning logic.
- Interface does not define concurrency, locking, TTL, or integrity checks; implementations must handle these if needed.

**Study notes**
- Key semantic contract to remember: miss is not an error.
- `Delete` is part of version-compatibility lifecycle, not only manual eviction.
- `Add` requires unmodified round-trip bytes from producer to consumer.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/filecache/file_cache.go`

**Purpose**
Provides the concrete filesystem-backed implementation of `Cache`, mapping each SHA-256 key to one file in a cache directory.

**Important symbols / configuration**
- `New(dir string) Cache` / `newFileCache(dir string) *fileCache`: constructor API and concrete initializer.
- `type fileCache struct { dirPath string }`: root directory for cache files.
- `func (fc *fileCache) path(key Key) string`: filename is hex-encoded key.
- `Get`: opens file; translates `os.ErrNotExist` into cache miss.
- `Add`: write-through via temp file + `io.Copy` + `Sync` + `Close` + atomic-ish `os.Rename`.
- `Delete`: removes cache file; treats missing file as success.

**Dependencies**
- `encoding/hex` for deterministic key-to-filename mapping.
- `os`, `io`, `errors` for file operations and error normalization.
- `path` and `filepath`:
  - `path.Join` for cache entry path construction.
  - `filepath.Split` / `os.CreateTemp` for temp file creation in target directory.

**Integration role**
Implements the interface expected by compiler/runtime code with durable local persistence. It is the default “real” backend enabling warm-start compilation speedups across runtime restarts.

**Risks / caveats**
- Directory existence is assumed; `Add` fails if `dirPath` (or split dir) is missing.
- No explicit file permissions hardening, ownership checks, or integrity/signature verification.
- No eviction/TTL/quota controls; cache can grow unbounded.
- Mixed use of `path` (slash-based) and `filepath` may be acceptable here but is a portability style footgun.
- Concurrency behavior relies on filesystem semantics; simultaneous writers to same key are not coordinated at interface level.

**Study notes**
- Temp-write + rename pattern prevents partially written target files on normal failures.
- Cleanup defer removes temp file only on error, preserving final renamed file on success.
- `Delete` being idempotent (`ENOENT` => nil) simplifies invalidation flows.

