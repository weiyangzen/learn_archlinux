# Research: `sources/arch-packaging/aurweb/templates/partials/pager.html`

## Purpose
Reusable pagination/status widget for result lists.

## Important Symbols And Config
- Required inputs documented in-file:
- `prefix`, `singular`, `plural`, `PP`, `O`, `total`.
- Derived state:
- `page = int(O / PP)`
- `pages = ceil(total / PP)`
- Display logic:
- Total count sentence via `tn(singular, plural)` and `format(total)`.
- Page indicator (`Page X of Y`) when pages exist.
- Navigation HTML via `pager_nav(total, prefix) | safe` when `pages > 1`.

## Dependencies
- Jinja filters/functions: `tn`, `tr`, `pager_nav`, `ceil`.
- Calling templates must pass numeric paging parameters consistently.

## Integration Role
Standardizes pagination math and display semantics for package/account/request list views.

## Risks
- HTML output from `pager_nav` is injected as `safe`; correctness and security rely on server-side helper implementation.
- Bad `PP` or `O` values from callers can produce misleading page numbers.

## Study Notes
- Contains clear embedded contract comments, making reuse and migration easier.
