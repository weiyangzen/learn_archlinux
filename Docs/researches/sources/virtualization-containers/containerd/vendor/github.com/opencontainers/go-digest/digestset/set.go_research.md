# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/go-digest/digestset/set.go

Source group: `group-028930-8ab1ec9f34c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/go-digest/digestset/set.go`

**Purpose**
- Implements a concurrency-safe digest index (`Set`) that supports:
  - exact digest membership
  - short-prefix lookup (with ambiguity detection)
  - generation of minimal unique short codes for display/reference.

**Important Symbols / Behavior**
- `Set{ mutex sync.RWMutex, entries digestEntries }`: core state; `entries` kept sorted.
- Errors:
  - `ErrDigestNotFound`
  - `ErrDigestAmbiguous`
- `Lookup(d string) (digest.Digest, error)`:
  - Accepts full digest or hex/prefix-like input.
  - Uses `digest.Parse`; if parse fails with invalid format, treats input as raw hex/prefix.
  - Binary-searches sorted entries and checks prefix/full match via `checkShortMatch`.
  - Returns ambiguity if adjacent next entry also matches the prefix.
- `Add(d digest.Digest)`, `Remove(d digest.Digest)`:
  - Validate digest first (`d.Validate()`).
  - Maintain sorted insertion/removal by `(hex value, algorithm)`.
  - Duplicate adds are no-op; removing missing digest is no-op.
- `All() []digest.Digest`: snapshot copy in current order.
- `ShortCodeTable(dst *Set, length int)`:
  - Computes per-digest shortest unique prefix (minimum starting length provided).
  - Extends prefix length when collisions are detected among neighboring sorted entries.
- Ordering helpers:
  - `digestEntries.Less`: primary sort `val` (hex), secondary `alg`.

**Dependencies**
- Stdlib: `errors`, `sort`, `strings`, `sync`.
- External: `github.com/opencontainers/go-digest` (`Digest`, `Algorithm`, `Parse`, validation, hex/alg extraction).

**Configuration / Tunables**
- No file-level config.
- Runtime tunable: `length` parameter in `ShortCodeTable` controls minimum prefix size.

**Integration Role**
- Vendor utility in containerd tree for robust digest identity handling where users/systems may reference shortened hashes.
- Protects callers from unsafe short-hash resolution by explicitly surfacing ambiguous matches.

**Risks / Edge Cases**
- Prefix lookup safety depends on complete dataset presence (noted in comments): partial sets can falsely appear unique.
- Ambiguity check in `Lookup` only inspects immediate next entry; relies on sorted order and prefix locality.
- `ShortCodeTable` may return full digest string when uniqueness can’t be achieved with shorter prefixes.
- Behavior for non-`ErrDigestInvalidFormat` parse errors is not separately handled; code path still uses parsed fields.

**Study Notes**
- Data-structure choice is sorted slice + binary search (not map), enabling efficient prefix-neighbor scans.
- Concurrency model is simple RW lock around all operations; reads are concurrent, writes exclusive.
- `checkShortMatch` allows optional algorithm qualification; useful when same hex prefix could exist across algorithms.

