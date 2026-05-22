# Research: `requests.html`

## Purpose
Renders tabular view of package requests (e.g., deletion/merge/orphan-related workflow requests) with package linkage, filer, date, and status.

## Important Symbols / Config
- Iteration object: `requests` with fields `PackageBase`, `PackageBaseName`, `RequestType`, `MergeBaseName`, `Comments`, `User`, `RequestTS`.
- Conditional merge suffix when `RequestType.ID == 3` and merge target exists.
- Status output via `request.status_display()`.

## Dependencies
- Routes: `/pkgbase/<name>`, `/account/<username>`.
- Formatting and i18n: `datetime_display`, `tr`.

## Integration Role
Administrative/community review surface for pending and historical package governance actions.

## Risks
- Free-text `Comments` rendered directly; escaping relies on template engine defaults.
- Logic ties merge behavior to literal ID `3`; if enum IDs change, presentation can break silently.

## Study Notes
- Gracefully handles deleted package base by falling back to unlinked name display.
