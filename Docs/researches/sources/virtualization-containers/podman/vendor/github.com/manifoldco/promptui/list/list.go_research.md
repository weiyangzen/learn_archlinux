# Research: sources/virtualization-containers/podman/vendor/github.com/manifoldco/promptui/list/list.go

Source group: `group-035315-01d07d49dde4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/manifoldco/promptui/list/list.go`

**Purpose**
- Implements a lightweight, stateful list model for terminal selection UIs: cursor movement, viewport scrolling, paging, and optional search filtering.
- Tracks both full data (`items`) and current filtered view (`scope`) while preserving ability to map filtered selection back to original index.

**Important Symbols / Behavior**
- `type Searcher func(input string, index int) bool`: callback contract used to decide whether original item `index` matches search input.
- `const NotFound = -1`: sentinel for “no selected item found in original list.”
- `type List` fields:
  - `items []*interface{}`: full dataset (stored as pointers to preserve identity across filtered/unfiltered views).
  - `scope []*interface{}`: current visible/search-filtered dataset.
  - `cursor`, `start`, `size`: selection index, viewport start, and page size.
  - `Searcher Searcher`: optional function pointer; required before `Search`.
- Constructor: `New(items interface{}, size int)` validates `size >= 1` and `items` is a slice via reflection.
- Navigation APIs: `Prev`, `Next`, `PageUp`, `PageDown`, `SetCursor`, `SetStart`, `CanPageUp`, `CanPageDown`.
- Search APIs: `Search(term)`, `CancelSearch()`, internal `search(term)`.
- Output APIs:
  - `Index()`: maps current filtered selection to original slice index.
  - `Items()`: returns current visible window and active index within that window.

**Dependencies**
- Standard library only: `fmt` (errors), `reflect` (generic slice intake), `strings` (trim search term).
- No direct external package calls in this file.

**Integration Role**
- Core list-state engine likely consumed by higher-level prompt/select components in `promptui`.
- Encapsulates rendering-relevant state transitions so UI layers can call `Items()` and `Start()` without owning paging/search math.

**Risks / Edge Cases**
- `Search()` calls `l.Searcher(...)` unguarded; nil `Searcher` will panic.
- Empty `scope` states are not consistently guarded:
  - `Index()` directly reads `l.scope[l.cursor]` and can panic when search yields zero results.
  - Some navigation paths can leave `cursor` at `-1` (e.g., `PageDown` when `scope` empty then `cursor==l.cursor` branch), increasing panic risk in `Index()`.
- `SetCursor` clamp logic with empty `scope` (`max = -1`) normalizes to `0`, which may still be invalid for later direct indexing into empty `scope`.

**Study Notes**
- Identity-by-pointer design (`*interface{}`) is central: filtered entries remain referentially comparable to originals for `Index()`.
- Reflection-based constructor accepts any slice type, making this utility generic pre-generics.
- For robustness analysis, focus on call sites to confirm whether they avoid `Index()` when filtered results are empty and always set `Searcher` before `Search()`.

