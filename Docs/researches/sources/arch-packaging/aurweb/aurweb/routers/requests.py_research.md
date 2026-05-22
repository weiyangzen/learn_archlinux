# Research: sources/arch-packaging/aurweb/aurweb/routers/requests.py

## Purpose
Provides package-request listing/filtering and request-closing workflows for authenticated users.

## Important Symbols / Config
- Routes:
- `GET /requests`
- `GET /requests/{id}/close`
- `POST /requests/{id}/close`
- Constants:
- `FILTER_PARAMS` set for detecting whether explicit status filters were supplied.
- Status IDs used: `PENDING_ID`, `CLOSED_ID`, `ACCEPTED_ID`, `REJECTED_ID`.

## Dependencies
- Query joins with `PackageBase`, requester `User`, and aliased maintainer `User`.
- Utilities: `util.sanitize_params`, `get_pkgreq_by_id`, `get_request_counts`.
- Permission model: elevated users vs request owners, plus `creds.PKGREQ_CLOSE` for close action.
- Notifications: `notify.RequestCloseNotification`.

## Integration Role
Acts as the package-request inbox and closure endpoint, with role-aware filtering (non-elevated users only see own requests).

## Risks
- Parameter naming mismatch exists: `FILTER_PARAMS` contains `filter_maintainers_requests`, while route param is `filter_maintainer_requests`; default-filter detection may misfire.
- Close action unconditionally sets status to rejected; if “closed” semantics diverge in business logic, this coupling can surprise downstream consumers.

## Study Notes
- When no status filter is present, pending is default; with package-name filter and no status filter, all statuses are enabled for broader search.
