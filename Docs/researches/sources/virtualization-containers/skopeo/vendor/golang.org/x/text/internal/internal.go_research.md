# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/internal.go

Source group: `group-037661-ca29008f072b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/internal.go`

- **Purpose**
  - Utility helpers for `golang.org/x/text` internals to normalize `[]language.Tag` collections: in-place sort and de-dup.

- **Important symbols / behavior**
  - `SortTags(tags []language.Tag)`: sorts in place using `sort.Sort` and custom `sorter`.
  - `type sorter []language.Tag`: implements `sort.Interface` via:
    - `Len`, `Swap`
    - `Less(i,j)`: compares `Tag.String()` lexicographically.
  - `UniqueTags(tags []language.Tag) []language.Tag`:
    - Early-return for length `<=1`.
    - Calls `SortTags`, then compacts adjacent duplicates in place with two-pointer index `k`.
    - Uniqueness criterion is also `Tag.String()` ordering/equality behavior.

- **Dependencies**
  - Stdlib: `sort`
  - External: `golang.org/x/text/language` (`language.Tag`, `Tag.String()`)

- **Integration role**
  - Shared internal building block for any x/text components that need deterministic tag ordering and duplicate elimination before lookup/matching table construction.

- **Risks / caveats**
  - Mutates input slice order/content (in-place sort + compaction); callers must not assume original order preserved.
  - Duplicate logic depends on `String()` representation; distinct internal forms that stringify identically collapse.
  - Repeated `String()` calls in comparisons may add overhead for large slices.

- **Study notes**
  - This is a minimal, allocation-light pattern: sort then linear unique.
  - Worth comparing with places that canonicalize tags first; this file itself does not canonicalize.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/match.go`

- **Purpose**
  - Implements locale inheritance matching (CLDR-style parent fallback) for language tags.

- **Important symbols / behavior**
  - `NewInheritanceMatcher(t []language.Tag) *InheritanceMatcher`:
    - Canonicalizes each input tag via `language.All.Canonicalize`.
    - On canonicalization error, keeps original tag.
    - Stores `map[language.Tag]int` from canonicalized tag to original index.
  - `type InheritanceMatcher struct { index map[language.Tag]int }`
  - `(m InheritanceMatcher) Match(want ...language.Tag) (language.Tag, int, language.Confidence)`:
    - For each requested tag:
      - Canonicalize (fallback to original on error).
      - Try exact map lookup (`confidence = language.Exact`).
      - If not found, walk `Parent()` chain until `language.Und`, downgrading to `language.High`.
    - Returns first match across `want...`.
    - If none: returns `(language.Und, 0, language.No)`.

- **Dependencies**
  - External: `golang.org/x/text/language`
    - `Tag`, `All.Canonicalize`, `Tag.Parent()`, `Und`, `Confidence` constants.

- **Integration role**
  - Internal matcher for resource fallback where parent locales should satisfy missing specific locales, while preserving confidence signaling (exact vs inherited).

- **Risks / caveats**
  - Map key collisions after canonicalization overwrite earlier entries (last wins), potentially hiding duplicates.
  - `Match` result depends on order of `want` arguments; first satisfiable candidate wins.
  - Non-match index return is `0`, so callers must check confidence/tag, not index alone.

- **Study notes**
  - Matching is intentionally conservative: same language/script lineage via parent chain; no broader intelligibility matching.
  - Canonicalization is central to stable lookup; fallback-on-error avoids hard failure but may reduce match quality.

