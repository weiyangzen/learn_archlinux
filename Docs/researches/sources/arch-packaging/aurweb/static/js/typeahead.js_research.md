# Research: sources/arch-packaging/aurweb/static/js/typeahead.js

## Purpose
Defines reusable client-side autocomplete module (`typeahead`) for package/package-base suggestions, including RPC fetch, dropdown rendering, keyboard navigation, and optional submit-on-select behavior.

## Important Symbols / Config
- Module state: `input`, `form`, `suggest_type`, `list`, `submit` (closure-scoped mutable globals).
- `init(type, inputfield, formfield, submitdata=true)`: entrypoint; sets state and binds listeners.
- `fetchData(letter)`: calls `/rpc?v=5&type=<suggest_type>&arg=<letter>` then feeds `loadData`.
- `loadData(letter, data)`:
- Caps to first 10 results.
- Renders `<ul class="pkgsearch-typeahead">` with `<li data-value="...">`.
- Highlights matched substring via `replace(letter, '<b>'+letter+'</b>')` and `innerHTML`.
- `onListClick`: reads `data-value`, writes to input, optionally submits form.
- `onKeyDown`: handles Enter/Up/Down for list navigation and submit behavior.
- `setListLocation`: positions dropdown using `input.getClientRects()[0]`; updated on resize via debounced listener.
- Utility: local `debounce(func, wait, immediate)` implementation.

## Dependencies
- Fetch API + backend RPC endpoint returning JSON list of suggestion strings.
- DOM/CSS expectations for `.pkgsearch-typeahead` and `.active` navigation state.
- Global singleton usage pattern (one active binding context at a time).

## Integration Role
Core shared JS abstraction used by multiple page-specific bootstrap files (`typeahead-home`, `typeahead-pkgbase-merge`, `typeahead-pkgbase-request`, `typeahead-requests`) to standardize suggestion UX and backend interaction.

## Risks
- Singleton mutable state can break if multiple forms initialize concurrently; listeners reference overwritten `input/form`.
- `replace(letter, ...)` is not escaped; suggestion strings containing HTML-like chars can become unsafe when inserted through `innerHTML`.
- Matching/highlight is case-sensitive and only first occurrence.
- No network error handling (`fetchData` lacks catch), leaving silent failures.
- `ul.addEventListener('click', onListClick)` is added on each load; potential repeated binding over time.
- Document-level click listener always resets results, which may interfere with complex interaction patterns.

## Study Notes
- Architecture favors minimal dependencies and server-driven suggestion lists.
- For hardening, consider rendering text nodes instead of `innerHTML`, per-instance class/object design instead of singleton closure state, and explicit `AbortController` for stale queries.
