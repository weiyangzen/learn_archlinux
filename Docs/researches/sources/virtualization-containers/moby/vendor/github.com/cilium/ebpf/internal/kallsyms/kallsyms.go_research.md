# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/kallsyms/kallsyms.go

Source group: `group-033060-b37e5259482f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/kallsyms/cache.go`
- **Purpose:** Minimal generic cache wrapper around `sync.Map` for concurrent symbol lookup memoization.
- **Important symbols:** `cache[K,V]`, `Load`, `Store`; used with `K=string` and `V=uint64`/`string`.
- **Dependencies:** Go `sync` package only.
- **Integration role:** Shared utility for `symAddrs` and `symModules` caches in `kallsyms.go`, avoiding repeated `/proc/kallsyms` scans.
- **Risks:** `Load` does type assertion `v.(V)`; safe if all writes go through same typed wrapper, but misuse would panic.
- **Study notes:** This is intentionally tiny; correctness depends on disciplined, single-owner usage across package globals.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/kallsyms/kallsyms.go`
- **Purpose:** Resolve kernel symbol metadata from `/proc/kallsyms`: symbol address (`Address`/`AssignAddresses`) and owning kernel module (`Module`/`AssignModules`).
- **Important symbols/configuration:**
  - Globals: `symAddrs`, `symModules` caches; `errAmbiguousKsym`.
  - OS gate: `internal.OnLinux`, else wraps `internal.ErrNotSupportedOnOS`.
  - Data source: hardcoded `/proc/kallsyms`.
  - Module resolution filters to symbol types `t`/`T` (text/function symbols).
  - Duplicate handling: returns explicit ambiguity errors to avoid silently binding wrong symbol.
- **Dependencies:** stdlib (`os`, `io`, `strconv`, `strings`, `slices`, etc.) plus internal package `github.com/cilium/ebpf/internal`.
- **Integration role:** Core symbol-resolution primitive likely used by higher-level eBPF attach/load paths that need stable kernel symbol addresses/modules.
- **Risks:**
  - Caches store misses (`0` address / empty module) permanently for process lifetime; may become stale if modules load later.
  - Address ambiguity detection uses `existing != 0`; if addresses are redacted to `0` (restricted environments), duplicates may not be detected.
  - Reads whole file each request batch; efficient per batch but still tied to `/proc` availability/permissions.
- **Study notes:** Batch APIs (`Assign*`) are the intended high-efficiency path; single-item APIs are convenience wrappers that still leverage shared caches.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/kallsyms/reader.go`
- **Purpose:** Low-allocation line/word scanner specialized for `/proc/kallsyms` parsing.
- **Important symbols:** `reader`, `newReader`, `Line`, `Word`, `Bytes`, `Text`, `Err`.
- **Dependencies:** `bufio.Scanner`, UTF-8/rune whitespace handling via `unicode` and `utf8`.
- **Integration role:** Parsing substrate used by `assignModules`/`assignAddresses` and `parseSymbol`; enables partial field reads without extra object churn.
- **Risks:**
  - Uses `bufio.Scanner` default token size; acceptable for normal `/proc/kallsyms` lines but still a hard limit.
  - `Line` skips empty lines silently; fine for proc format, but behavior matters if reused on other inputs.
- **Study notes:** The design trades generality for parsing performance and predictable allocation behavior in large-file scans.

