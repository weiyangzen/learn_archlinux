# Research: sources/arch-packaging/aurweb/templates/errors/detail.html

## Purpose
Renders a generic detailed error page showing status code, phrase, and exception detail text.

## Important Symbols and Config
- Template inheritance: `{% extends 'partials/layout.html' %}` and `pageContent` block.
- Dynamic fields:
- `exc.status_code` formatted as integer in the heading.
- `phrase` rendered in heading (reason phrase/summary).
- `exc.detail` rendered as paragraph body.
- No explicit translation wrappers in this template.

## Dependencies
- Depends on `partials/layout.html`.
- Depends on context object `exc` with `status_code` and `detail` attributes.
- Depends on `phrase` string supplied by exception handler.

## Integration Role
Likely used by centralized exception handling for structured HTTP errors (for example, framework-raised HTTP exceptions) where a more specific detail payload is available than in fixed 404/500/503 templates.

## Risks
- Displaying `exc.detail` can expose sensitive internal messages if upstream exceptions are not sanitized.
- Lack of i18n may create mixed-language UX compared with other error templates.
- Assumes `exc` attributes exist; missing attributes can cause template-render failures.

## Study Notes
- Escaping is default Jinja behavior here (no `safe`), which helps reduce injection risk.
- This file is a key boundary between backend exception policy and user-visible diagnostics.
