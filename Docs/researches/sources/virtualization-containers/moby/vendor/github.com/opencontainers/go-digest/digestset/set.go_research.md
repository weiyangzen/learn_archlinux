# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/go-digest/digestset/set.go

Source group: `group-033859-5b4b6e11cbbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/opencontainers/go-digest/digestset/set.go`

**Purpose**
- Implements a concurrency-safe digest index that supports:
  - exact lookup (`algorithm:hex`),
  - short-prefix lookup (`hex` prefix with ambiguity detection),
  - add/remove/list operations,
  - generation of minimal unique short codes for display/CLI usage.

**Important symbols / behavior**
- `Set`:
  - fields: `mutex sync.RWMutex`, `entries digestEntries`.
  - `entries` is kept sorted by `(hex value, algorithm)`.
- Errors:
  - `ErrDigestNotFound`
  - `ErrDigestAmbiguous`
- `Lookup(d string)`:
  - parses full digest if possible (`digest.Parse`), otherwise treats input as raw hex/prefix.
  - uses `sort.Search` over sorted entries, then `checkShortMatch`.
  - returns ambiguity error when next adjacent entry also matches same short form.
- `Add(d digest.Digest)` / `Remove(d digest.Digest)`:
  - validate input via `d.Validate()`.
  - maintain sorted invariant via binary search + slice insert/delete.
- `All()`:
  - returns copy of digest list in current sorted order.
- `ShortCodeTable(dst, length)`:
  - computes shortest unique prefixes (at least `length`) per digest.
  - extends prefix length when collisions appear in adjacent sorted range.
  - falls back to full digest string when needed.

**Dependencies**
- Stdlib: `errors`, `sort`, `strings`, `sync`.
- External: `github.com/opencontainers/go-digest` for digest parsing/validation/types.

**Integration role**
- Vendor utility likely used by image/content-addressable workflows in Moby to resolve user-provided digest identifiers safely (including shorthand forms), while guarding against prefix collisions.
- Supports UX patterns where short IDs are shown/accepted, but correctness is preserved via ambiguity checks.

**Risks / edge cases**
- Prefix uniqueness is only as good as the *complete* set loaded into `Set`; partial sets can falsely appear unique.
- `Lookup` ambiguity check inspects immediate next entry; correctness depends on strict sorting + contiguous matching region.
- `ShortCodeTable` may increase prefix length significantly with dense collisions (expected but impacts readability).
- No persistence; caller must manage lifecycle and population correctness.
- Concurrency is in-process only; no cross-process coordination.

**Study notes**
- Key invariant: sorted by hex then algorithm; all binary-search logic depends on this.
- `checkShortMatch` allows:
  - exact-hex match with optional algorithm constraint,
  - prefix-hex match with optional algorithm constraint.
- Complexity:
  - lookup/search: `O(log n)` + small local checks,
  - add/remove: `O(log n)` search + `O(n)` slice shift,
  - shortcode generation: worst-case near `O(n^2)` in heavy-collision scenarios.


