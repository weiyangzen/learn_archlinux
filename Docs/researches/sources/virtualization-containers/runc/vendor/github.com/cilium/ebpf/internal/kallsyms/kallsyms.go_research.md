# Research: sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/kallsyms/kallsyms.go

Source group: `group-037080-b8a4dd66b473`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/kallsyms/cache.go`
- **Purpose**: Small generic wrapper around `sync.Map` used as a concurrent cache for kallsyms lookups.
- **Important symbols/config**:
  - `type cache[K, V comparable]`: typed cache container.
  - `Load(key K) (V, bool)`: returns typed value plus hit flag.
  - `Store(key K, value V)`: writes value.
- **Dependencies**: Go stdlib `sync` only.
- **Integration role**: Shared by `kallsyms.go` as process-wide caches (`symAddrs`, `symModules`) to avoid repeated `/proc/kallsyms` scans.
- **Risks**:
  - Type assertion `v.(V)` will panic only if cache is misused internally with wrong type; current usage is controlled and typed.
  - No eviction/TTL; cache is effectively permanent for process lifetime.
- **Study notes**:
  - Generic wrapper gives compile-time key/value types while still using lock-free-ish `sync.Map` semantics.
  - `comparable` constraint is stricter than needed for values in `sync.Map`, but matches intended scalar usage.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/kallsyms/kallsyms.go`
- **Purpose**: Resolve kernel symbol addresses and owning kernel modules from `/proc/kallsyms`, with ambiguity detection and caching.
- **Important symbols/config**:
  - `errAmbiguousKsym`: sentinel error for duplicate symbol-name matches.
  - Global caches: `symAddrs cache[string,uint64]`, `symModules cache[string,string]`.
  - Public APIs:
    - `Module(name string) (string, error)`
    - `AssignModules(map[string]string) error`
    - `Address(symbol string) (uint64, error)`
    - `AssignAddresses(map[string]uint64) error`
  - Internal helpers:
    - `assignModules(io.Reader, map[string]string) error`
    - `assignAddresses(io.Reader, map[string]uint64) error`
    - `parseSymbol(*reader, types []rune) (ksym, error, skip)`
  - `ksym` struct: parsed row (`addr`, `name`, `mod`).
- **Dependencies**:
  - Stdlib: `errors`, `fmt`, `io`, `os`, `slices`, `strconv`, `strings`.
  - Internal package: `github.com/cilium/ebpf/internal` (`OnLinux`, `ErrNotSupportedOnOS`).
  - Local dependency: custom `reader` from `reader.go`.
- **Integration role**:
  - Provides low-level symbol resolution used by eBPF attach/relocation paths where kernel symbol identity matters.
  - Batch APIs (`Assign*`) optimize repeated lookups by single full scan and then populate caches.
- **Behavioral notes**:
  - Non-Linux fast-fails with wrapped `ErrNotSupportedOnOS`.
  - Empty input short-circuits.
  - Missing symbols are cached as zero/empty to prevent repeated disk reads.
  - `assignModules` filters to text/function symbol types (`t`,`T`) before matching.
  - Both assign helpers scan full file to detect duplicates, not first-match exit.
- **Risks**:
  - Duplicate detection in `assignAddresses` checks `existing != 0`; if first seen duplicate has address `0`, ambiguity may not be flagged. (Address zero may appear under restricted `kptr_restrict` environments, so this edge case matters.)
  - Process-global caches can become stale if module/symbol landscape changes after first lookup.
  - Relies on `/proc/kallsyms` format stability; parser tolerates extra fields but assumes first 4 field meanings.
- **Study notes**:
  - API returns “not found” as non-error (`0`/`""`), so callers must distinguish missing vs real zero/empty semantics.
  - Ambiguity protection mirrors libbpf philosophy: fail closed instead of silently binding wrong symbol/module.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/kallsyms/reader.go`
- **Purpose**: Allocation-conscious line/word scanner tailored for `/proc/kallsyms` parsing.
- **Important symbols/config**:
  - `type reader` with fields:
    - `s *bufio.Scanner`
    - `line []byte`, `word []byte`
    - `err error`
  - `newReader(io.Reader) *reader`
  - Iteration API:
    - `Line() bool`: next non-empty line, resets current word.
    - `Word() bool`: next whitespace-delimited token in current line.
    - Accessors: `Bytes()`, `Text()`, `Err()`.
- **Dependencies**: `bufio`, `io`, `unicode`, `unicode/utf8`.
- **Integration role**:
  - Used by `parseSymbol` loop in `kallsyms.go` to parse only fields needed without per-word object churn.
- **Risks**:
  - Uses `bufio.Scanner` default token limit (~64K line); probably safe for kallsyms lines but still a hard cap.
  - `Text()` allocates string from bytes; repeated calls should be minimized (current parser does limited field extraction).
- **Study notes**:
  - UTF-8 + `unicode.IsSpace` handling is robust though kallsyms is practically ASCII.
  - Line skipping of empty lines and incremental slicing (`r.line = r.line[i:]`) reduces extra buffering/copying.

