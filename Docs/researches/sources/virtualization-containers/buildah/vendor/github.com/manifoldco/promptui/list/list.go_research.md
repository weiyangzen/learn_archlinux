# Research: sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/list/list.go

Source group: `group-027729-e4ae3a23a889`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/manifoldco/promptui/list/list.go`

**Purpose**
- Implements a cursor/viewport list model for terminal selection UIs (`promptui`), including scrolling, paging, and search filtering.
- Maintains both full item set (`items`) and current filtered view (`scope`), then exposes visible window via `Items()`.

**Important symbols / configuration**
- `type Searcher func(input string, index int) bool`: callback used to decide whether original item at `index` matches search term.
- `const NotFound = -1`: sentinel for “no selected item”.
- `type List` fields:
- `items []*interface{}`: canonical full collection.
- `scope []*interface{}`: current filtered subset.
- `cursor int`: selected index in `scope`.
- `size int`: viewport height.
- `start int`: viewport start offset.
- `Searcher Searcher`: optional-but-required-for-search function.
- `New(items interface{}, size int)`: validates `size >= 1` and `items` is slice; wraps each element as `*interface{}`.
- Navigation/state APIs: `Prev`, `Next`, `PageUp`, `PageDown`, `SetCursor`, `SetStart`, `CanPageUp`, `CanPageDown`.
- Search/state reset: `Search`, `CancelSearch`.
- Selection/render output: `Index` (maps selected filtered item back to original slice index), `Items` (visible slice + active row index).

**Dependencies**
- `fmt`: validation errors.
- `reflect`: runtime slice-type check and item extraction.
- `strings`: trims search term spaces.
- No external dependencies in this file; pure state-management logic.

**Integration role**
- Acts as core list state engine under prompt/selector UI code: key handling updates cursor/start, renderer calls `Items()`, submit flow calls `Index()`.
- `Searcher` externalizes match logic so calling package defines domain-specific filtering without changing list mechanics.

**Risks / edge cases**
- `Search()` calls `l.Searcher(...)` unguarded: nil `Searcher` will panic.
- Empty `scope` can panic in `Index()` (`l.scope[l.cursor]`), so callers must avoid `Index()` when no results.
- `New()` comment says slice size must be `> 0`, but code does not enforce non-empty slices.
- Pointer-identity mapping (`item == selected`) depends on pointers created in `New`; safe internally, but subtle if future refactors change storage model.
- `SetCursor` with empty `scope` computes `max = -1`; logic clamps to `0`, which can later cause out-of-range access in methods expecting at least one item.

**Study notes**
- Design pattern here is “full dataset + filtered view + viewport window”; useful for TUI component architecture.
- `Items()` returns active index relative to visible window, not absolute list index; absolute index is via `Index()`.
- Paging semantics intentionally keep selection aligned to page start/end rules rather than strictly preserving row offset.

