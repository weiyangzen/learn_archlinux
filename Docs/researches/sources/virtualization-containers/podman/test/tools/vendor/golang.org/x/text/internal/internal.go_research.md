# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/internal/internal.go

Source group: `group-035059-261e2b348793`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/internal/internal.go`

- **Purpose**
  - Provides small internal helpers for `language.Tag` collections: in-place sorting and deduplication.
  - Intended for reuse inside `golang.org/x/text` internals (not public API).

- **Important symbols / behavior**
  - `SortTags(tags []language.Tag)`: sorts tags in place using `sort.Sort`.
  - `type sorter []language.Tag` with `Len`, `Swap`, `Less`: adapter implementing `sort.Interface`.
  - `Less(i, j)` compares `s[i].String() < s[j].String()`, so ordering is based on string form.
  - `UniqueTags(tags []language.Tag) []language.Tag`:
    - Early return for length `<= 1`.
    - Calls `SortTags` first.
    - Compacts unique entries in place with two-pointer style (`k` tracks last unique).
    - Returns subslice `tags[:k+1]`.

- **Dependencies**
  - Stdlib: `sort`.
  - External vendored package: `golang.org/x/text/language` (`language.Tag`).

- **Integration role**
  - Utility layer for code paths that need deterministic tag ordering and duplicate elimination.
  - Likely supports matcher/table setup in neighboring `internal` code by normalizing tag lists before lookup logic.

- **Risks / caveats**
  - Mutates input slice (sort + compaction); callers must not expect original order/content.
  - Duplicate detection is based on `Tag.String()` equality, not direct structural equality.
  - No stable sort guarantee requirement is documented; behavior depends on lexical string comparison.

- **Study notes**
  - `UniqueTags` is O(n log n) due to sorting, then O(n) compaction.
  - Worth checking upstream callers to confirm whether canonicalization happens before deduplication when semantic equivalence matters.

---

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/text/internal/match.go`

- **Purpose**
  - Implements CLDR-style locale inheritance matching over language tags.
  - Resolves requested tags through canonicalization + parent chain fallback.

- **Important symbols / behavior**
  - `NewInheritanceMatcher(t []language.Tag) *InheritanceMatcher`:
    - Canonicalizes each provided tag with `language.All.Canonicalize`.
    - Stores canonical tag -> original index in `map[language.Tag]int`.
    - On canonicalization error, uses original tag.
  - `type InheritanceMatcher struct { index map[language.Tag]int }`.
  - `Match(want ...language.Tag) (language.Tag, int, language.Confidence)`:
    - Tries each wanted tag in order.
    - Canonicalizes requested tag; starts `conf := language.Exact`.
    - Checks direct hit in map; otherwise walks `Parent()` chain until `language.Und`.
    - First parent fallback downgrades confidence to `language.High`.
    - If no match across all wants: returns `(language.Und, 0, language.No)`.

- **Dependencies**
  - External vendored package: `golang.org/x/text/language` (canonicalization, parent traversal, confidence enum, `Und`).

- **Integration role**
  - Core matching primitive for internal locale/resource selection where inheritance fallback is desired.
  - Preserves original insertion index for downstream selection/dispatch.

- **Risks / caveats**
  - Map overwrite on duplicate canonical tags: later entries replace earlier index silently.
  - Matching returns first successful `want` and first ancestor hit; ordering of `want` is policy-significant.
  - On total miss, index `0` is returned with `language.No`; callers must check confidence, not index alone.
  - Canonicalization failures are ignored (fallback to raw tag), which may reduce match quality without surfacing errors.

- **Study notes**
  - Confidence semantics are intentionally coarse here (`Exact` or `High` only, plus `No`).
  - Behavior is narrower than broad language intelligibility matching; comment explicitly limits to inheritance-chain compatibility.

