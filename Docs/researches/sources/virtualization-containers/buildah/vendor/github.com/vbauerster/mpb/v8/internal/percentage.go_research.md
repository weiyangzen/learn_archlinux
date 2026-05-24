# Research: sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/internal/percentage.go

Source group: `group-027859-bcad756760b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/internal/percentage.go`

**Purpose**
- Provides internal helpers to convert `(current, total)` progress into a scaled width value for progress bar rendering.

**Important symbols / behavior**
- `Percentage(total, current, width int64) float64`
  - Returns `0` when `total == 0` (avoids divide-by-zero).
  - Caps to `float64(width)` when `current >= total` (prevents overfill).
  - Otherwise computes proportional fill: `width * current / total`.
- `PercentageRound(total, current, width int64) float64`
  - Guards negative `total`/`current` by returning `0`.
  - Rounds `Percentage(...)` using `math.Round`.

**Dependencies**
- Standard library only: `math` (for rounding).

**Integration role**
- Core numeric utility for progress-bar cell calculation in `mpb` internals.
- `Percentage` likely used where fractional fill is acceptable; `PercentageRound` where discrete cell counts are needed.

**Risks / edge cases**
- `Percentage` does **not** reject negative inputs; a negative `current` or `total` (except `0`) can produce negative/invalid ratios.
- `width` is unchecked; negative `width` yields negative output.
- `width*current` occurs in `int64` before float conversion, so extreme values can overflow prior to division.
- Returning `float64` for rounded output may still require int conversion downstream (possible truncation/consistency issues).

**Study notes**
- Compare callers to see whether they sanitize negatives and bounds before calling `Percentage`.
- Check whether `PercentageRound` output is immediately cast to `int` and whether rounding mode assumptions are documented.
- Verify expected behavior for `total == 0` in UI (empty vs complete bar semantics).

---

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/internal/width.go`

**Purpose**
- Validates a requested width against available width and falls back safely.

**Important symbols / behavior**
- `CheckRequestedWidth(requested, available int) int`
  - Returns `available` if `requested < 1` or `requested > available`.
  - Otherwise returns `requested`.

**Dependencies**
- No imports; pure local logic.

**Integration role**
- Guardrail utility for layout sizing in progress rendering, ensuring effective width is always within visible bounds and non-zero.

**Risks / edge cases**
- If `available <= 0`, function may return non-positive width (because fallback is `available`), potentially propagating invalid layout state.
- No explicit error signaling; invalid requests are silently coerced, which may hide upstream configuration issues.

**Study notes**
- Inspect callers for guarantees about `available` positivity.
- Check whether UI behavior degrades gracefully when terminal width detection returns `0`/negative.
- Consider whether debug logging at higher layers exists for repeated coercion cases.

