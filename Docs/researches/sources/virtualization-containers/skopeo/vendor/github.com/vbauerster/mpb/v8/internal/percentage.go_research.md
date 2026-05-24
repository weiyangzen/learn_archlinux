# Research: sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/internal/percentage.go

Source group: `group-037434-8c3214eea69e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/internal/percentage.go`

### Purpose
Provides internal helpers to map progress (`current` out of `total`) onto a display width, with optional rounding.

### Important symbols / behavior
- `Percentage(total, current, width int64) float64`
  - Returns `0` when `total == 0` (avoids divide-by-zero).
  - Saturates at full width when `current >= total` by returning `float64(width)`.
  - Otherwise computes proportional width: `float64(width*current) / float64(total)`.
- `PercentageRound(total, current, width int64) float64`
  - Guards negative `total`/`current` by returning `0`.
  - Uses `math.Round(...)` on `Percentage(...)`.

### Dependencies
- Standard library: `math` (only for rounding).

### Integration role
Likely used by progress-bar rendering internals to convert progress state into filled cells/chars, with a variant for discrete rounded rendering.

### Risks / edge cases
- `Percentage` does **not** guard negative `total/current`; callers can get negative outputs unless using `PercentageRound`.
- `width` is unchecked; negative width can produce negative results.
- Multiplication `width*current` occurs in `int64` before float conversion, so extreme values could overflow.
- Mixed semantics between functions (`total==0` handled in `Percentage`; negativity handled only in `PercentageRound`) require caller awareness.

### Study notes
- Compare call sites to see whether rounded or non-rounded behavior is expected per renderer.
- Verify upstream guards on `width`, `total`, and `current` to confirm overflow/negative scenarios are impossible in practice.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/internal/width.go`

### Purpose
Normalizes a requested width against available width bounds.

### Important symbols / behavior
- `CheckRequestedWidth(requested, available int) int`
  - Returns `available` when `requested < 1` or `requested > available`.
  - Otherwise returns `requested`.

### Dependencies
- None beyond language built-ins.

### Integration role
Acts as a safety clamp for UI/layout width selection so downstream rendering uses a valid width and avoids out-of-range requests.

### Risks / edge cases
- If `available <= 0`, fallback still returns `available`, potentially propagating non-positive widths.
- No explicit lower clamp to `1`; behavior depends on validity of `available` from caller context.

### Study notes
- Inspect where `available` is computed to confirm it is always positive.
- Check whether callers rely on fallback-to-available semantics versus hard minimum width behavior.

