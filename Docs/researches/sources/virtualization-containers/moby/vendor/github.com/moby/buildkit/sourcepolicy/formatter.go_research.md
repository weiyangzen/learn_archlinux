# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/formatter.go

Source group: `group-033639-0b6a7948ec6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/engine.go`

**Purpose**
- Implements the source-policy evaluation loop for BuildKit `pb.SourceOp`.
- Applies ordered policy rules (`ALLOW`, `DENY`, `CONVERT`) and enforces loop protection for repeated conversions.

**Important symbols / configuration**
- `Engine{pol, sources}`: holds policies and selector cache map.
- `ErrSourceDenied`, `ErrTooManyOps`: primary failure modes.
- `NewEngine(pol []*spb.Policy)`.
- `selectorCache(src *spb.Selector)`: caches compiled selector helpers by key `MatchType + Identifier`.
- `Evaluate(ctx, op) (mutated bool, err error)`:
  - No-op if no policy or nil op.
  - Re-runs policy evaluation until no mutation.
  - Hard stop at `maxIterr = 20` to prevent conversion loops.
- `evaluatePolicy(...)`:
  - Tracks “last matching allow/deny wins” via `deny` flag.
  - `CONVERT` short-circuits immediately on mutation.
  - Unknown action => error.

**Dependencies**
- BuildKit protobufs: `solver/pb` (`SourceOp`), `sourcepolicy/pb` (policy schema).
- Local helpers: `match(...)`, `mutate(...)`, `newSelectorCache(...)`.
- Logging: `bklog`, `logrus`.
- Errors: `pkg/errors`.

**Integration role**
- Central orchestrator for policy enforcement in source resolution.
- Coordinates matcher + mutator and provides deterministic policy traversal semantics.

**Risks / edge cases**
- Cache key ignores selector constraints (already noted by TODO), so future constraint-aware cached data could be incorrect if added.
- Repeated `CONVERT` chains can still hit `ErrTooManyOps`; policy authors can create near-loops.
- In-place mutation of `SourceOp` means callers must tolerate partial mutation even when returning an error (`mutated=true` with error is possible).

**Study notes**
- Read this first to understand control flow; then inspect `match` and `mutate` for rule mechanics.
- Verify behavior of multi-rule policies: allow/deny resolution and convert short-circuiting are key semantics.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/formatter.go`

**Purpose**
- Adds cached selector formatting/matching primitives used by conversion and matching paths.
- Converts matched refs into destination refs for `CONVERT` rules.

**Important symbols / configuration**
- `selectorCache`:
  - Embeds `*spb.Selector`.
  - Lazy one-time builders: `regex()` and `wildcard()` via `sync.OnceValues`.
- `newSelectorCache(sel)`: initializes lazy compiled regex/wildcard.
- `(*selectorCache).Format(match, format)`:
  - `EXACT`: returns selector identifier.
  - `REGEX`: `ReplaceAllString(match, format)`.
  - `WILDCARD`: uses wildcard captures to format destination.
- `wildcardCache`:
  - Memoizes `ref -> *wildcard.Match` under mutex to avoid recomputation.

**Dependencies**
- `regexp`, `sync`.
- BuildKit wildcard utility: `util/wildcard`.
- Policy protobuf enum `spb.MatchType`.

**Integration role**
- Shared substrate for both `match(...)` and `mutate(...)` to keep pattern compilation and wildcard parsing efficient and consistent.

**Risks / edge cases**
- Wildcard match cache can grow unbounded with high-cardinality refs.
- `REGEX` format behavior relies on Go replacement semantics; malformed replacement patterns may surprise policy authors.
- Unknown `MatchType` errors propagate into evaluation failures.

**Study notes**
- Understand `Format` behavior before authoring convert rules with capture groups (`${1}` etc.).
- The lazy init design removes repeated compile cost, but not cache eviction concerns.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/matcher.go`

**Purpose**
- Implements selector/attribute matching logic for policy rule applicability.

**Important symbols / configuration**
- `match(src, ref, constraints, attrs) (bool, error)`:
  - Evaluates all attr constraints first (`EQUAL`, `NOTEQUAL`, `MATCHES`).
  - Fast path: exact identifier equality returns `true` before match-type switch.
  - Match-type handling:
    - `EXACT`: false if not exact-equal.
    - `REGEX`: compiled regex match.
    - `WILDCARD`: wildcard non-nil match.
- `AttrMatch_MATCHES` uses `regexp.MatchString` per call.

**Dependencies**
- `regexp`.
- `spb.AttrConstraint` / enums.
- `selectorCache` compiled helpers.

**Integration role**
- Gatekeeper used by `engine.evaluatePolicy` before applying action.
- Couples identifier pattern match with attribute constraints.

**Risks / edge cases**
- Constraint regexes are not cached (explicit TODO); potential hot-path cost.
- Nil constraint entry is treated as hard error.
- Missing attr key resolves to empty string, which affects equality/regex behavior implicitly.

**Study notes**
- Constraint evaluation is conjunctive (all must pass); no OR semantics.
- Attribute checks happen before identifier pattern checks.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/sourcepolicy/mutate.go`

**Purpose**
- Applies `CONVERT` rule updates to `pb.SourceOp` (identifier + attrs) and reports whether mutation occurred.

**Important symbols / configuration**
- `mutate(ctx, op, rule, selector, ref) (bool, error)`:
  - Requires `rule.Updates` or errors.
  - Destination identifier precedence:
    - `rule.Updates.Identifier`, fallback to `rule.Selector.Identifier`.
    - Final destination passed through `selector.Format(ref, dest)`.
  - Mutates `op.Identifier` if changed and non-empty.
  - Merges `rule.Updates.Attrs` into `op.Attrs`, creating map if nil.
  - Returns `mutated` flag only when actual changes occur.

**Dependencies**
- BuildKit `pb.SourceOp`, policy `spb.Rule`.
- Formatting helper from `selectorCache`.
- Logging via `bklog`.

**Integration role**
- Action executor for `PolicyAction_CONVERT`, called by engine once a rule matches.

**Risks / edge cases**
- In-place mutation means callers see side effects immediately.
- Empty formatted destination does not overwrite identifier (silent non-change).
- Attr updates are overwrite-only; no deletion semantics.

**Study notes**
- Conversion destination is pattern-aware (`Format`), so wildcard/regex captures can rewrite tags/refs dynamically.
- Logging includes conversion and attr-set operations, useful for tracing policy-driven rewrites.

