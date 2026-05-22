# Research: sources/arch-packaging/aurweb/templates/requests.html

## Purpose
Implements the package request listing and triage UI, including aggregate statistics, filter controls, paginated results, and privileged accept/close actions.

## Important Symbols / Config
- Top-level counters: `total_requests`, `pending_requests`, `closed_requests`, `accepted_requests`, `rejected_requests`.
- Filtering inputs: `filter_pending`, `filter_closed`, `filter_accepted`, `filter_rejected`, `filter_maintainer_requests`, `filter_pkg_name`.
- Result iteration: `results` entries with fields like `PackageBase`, `PackageBaseName`, `RequestType`, `Comments`, `User`, `RequestTS`, `Status`, `ClosedTS`, `MergeBaseName`, `ID`.
- Time policy config: `config_getint("options", "request_idle_time")`; due/lock logic based on `utcnow - result.RequestTS`.
- Permission checks: `request.user.is_elevated()` gates accept actions.
- Dynamic actions by request type ID:
- `1` => `delete`
- `2` => `disown`
- `3` => `merge` (+ query `into`)
- Includes script `/static/js/typeahead-requests.js`.

## Dependencies
- Extends `partials/layout.html`.
- Includes `partials/pager.html` (top and bottom).
- Relies on helper filters/functions: `tr`, `tn`, `datetime_display`, `extend_query`, `urlencode`, `round`.
- Route coupling: `/requests`, `/requests/{id}/close`, `/pkgbase/{name}/{action}`.

## Integration Role
This is the operational moderation surface for package requests, combining search/filter UX with policy-driven escalation timing and role-based actions for maintainers/developers.

## Risks
- Business logic in template is substantial (status gating, lock timing, action selection), increasing maintenance risk and making behavior harder to unit test versus moving logic into view-model preparation.
- Displays raw `result.Comments` without explicit escaping in this file; safety depends on global autoescape or pre-sanitization.
- Uses numeric request type IDs inline; enum changes could silently break behavior.

## Study Notes
- Lock UX for orphan requests communicates remaining time in day/hour granularity, reflecting workflow policy transparency.
- Preserves traceability by linking each request to an external mailing-list message URL via `ml_message_url()` and PRQ identifier.
