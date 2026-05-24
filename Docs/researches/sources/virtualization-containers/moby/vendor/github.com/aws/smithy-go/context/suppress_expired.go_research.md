# Research: sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/context/suppress_expired.go

Source group: `group-033028-0ed18717d94e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/context/suppress_expired.go`

### Purpose
Implements a context wrapper that **suppresses cancellation/deadline propagation** while optionally preserving access to context values after the original context expires. This allows downstream code to keep using selected metadata without inheriting cancellation behavior.

### Important symbols and configuration
- `type valueOnlyContext struct`
  - Embeds `context.Context` (set to `context.Background()` in constructor) to strip deadline/cancel behavior.
  - Holds `valuesCtx context.Context` as the source for `Value` lookups.
  - `preserveExpiredValues bool` controls whether values remain readable after `valuesCtx.Done()`.
- `func (v *valueOnlyContext) Value(key interface{}) interface{}`
  - If `preserveExpiredValues == false`, returns `nil` once `valuesCtx` is done.
  - Otherwise delegates to `valuesCtx.Value(key)` even when canceled.
- `func WithSuppressCancel(ctx context.Context) context.Context`
  - Main constructor; creates a `valueOnlyContext`.
  - Reads behavior flag from `GetPreserveExpiredValues(ctx)`.
- `type preserveExpiredValuesKey struct{}`
  - Private context key type for the preserve-expired-values setting.
- `func WithPreserveExpiredValues(ctx context.Context, enable bool) context.Context`
  - Stores the flag in context values.
- `func GetPreserveExpiredValues(ctx context.Context) bool`
  - Reads the flag; defaults to `false`.

### Dependencies
- Only standard library dependency: `context`.
- Mentions design lineage from Go stdlib `net` `onlyValuesCtx` pattern.

### Integration role
- Utility for call paths where cancellation must not propagate, but contextual values (e.g., request metadata) may still be needed.
- Intended usage order:
  1. Optionally call `WithPreserveExpiredValues(ctx, true)`.
  2. Then wrap via `WithSuppressCancel(ctx)`.
- Behavior is explicitly value-policy-driven at wrap time via `GetPreserveExpiredValues`.

### Risks and edge cases
- `GetPreserveExpiredValues` does a direct type assertion `v.(bool)`; if some code stores non-bool under the same key (unlikely due to private key type), it would panic.
- `WithSuppressCancel` sets base context to `context.Background()`: downstream code cannot observe parent cancel/deadline, which may be surprising if not documented at call sites.
- Default behavior drops values after cancellation; consumers expecting post-cancel metadata must explicitly enable preservation before wrapping.
- `Value` checks `Done()` non-blockingly; races around cancellation timing are expected/normal for context semantics.

### Study notes
- Key concept: split context concerns into:
  - **lifecycle control** (intentionally severed),
  - **value transport** (conditionally retained).
- This file provides a narrow policy knob (`preserveExpiredValues`) for post-expiry metadata visibility.
- Good candidate to trace where `WithSuppressCancel` is used in vendored smithy/moby flows to understand which metadata must survive cancellation.

