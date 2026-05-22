# Research: `sources/arch-packaging/aurweb/aurweb/pkgbase/util.py`

## Purpose
Provides shared pkgbase utilities for view-context assembly and comaintainer lifecycle management (add/remove/priority rotation), including notification creation and dispatch helpers.

## Important Symbols / Config
- `make_context(request, pkgbase, context=None)`: builds template context with:
  - pagination (`O`, `PP`) via `util.sanitize_params`,
  - clone URIs from config (`git_clone_uri_anon`, `git_clone_uri_priv`),
  - comaintainers ordered by ascending `Priority`,
  - comments and pinned comments queries,
  - request/vote/notify flags depending on authentication,
  - current popularity computed by `popularity(pkgbase, time.utcnow())`.
- `remove_comaintainer(comaint)`: in-transaction helper that deletes one comaintainer, rotates priorities, returns `ComaintainerRemoveNotification`.
- `remove_comaintainers(pkgbase, usernames)`: batch remove by username with deadlock retry, then rotate and send notifications.
- `latest_priority(pkgbase)`: retrieves highest priority or `0`.
- `NoopComaintainerNotification`: null-object return when attempting to add maintainer as comaintainer.
- `add_comaintainer(pkgbase, comaintainer)`: inserts new row at `latest_priority + 1`.
- `add_comaintainers(request, pkgbase, usernames)`: validates usernames, accumulates notifications, and sends.
- `rotate_comaintainers(pkgbase)`: compacts priorities to sequential `1..n` preserving current order.

## Dependencies
- Framework/data layer: `fastapi.Request`, SQLAlchemy `and_`, `joinedload`.
- AUR internals: `config`, `db`, `defaults`, `l10n`, `time`, `util`.
- Models: `PackageBase`, `User`, `PackageComaintainer`, `PackageComment`, `PackageRequest`, `PackageVote`.
- Request constants/functions: `PENDING_ID`, `popularity`.
- Notifications and templates: `notify`, `_make_context`.

## Integration Role
- Central utility layer consumed by pkgbase endpoints/actions and template rendering.
- Keeps UI state derivation (`make_context`) consistent across package-base pages.
- Encodes comaintainer ordering invariants used by disown/promotion flows in `actions.py`.

## Risks
- `add_comaintainers` silently returns localized error string on unknown username instead of raising; callers must handle mixed return contract correctly.
- `remove_comaintainer` requires existing transaction but cannot enforce it programmatically; misuse can create inconsistent priority ordering.
- Multiple DB round-trips for context assembly may be expensive on large comment/request sets if not cached/paginated carefully upstream.
- Priority computation/add flow can race under concurrent additions despite deadlock retry; uniqueness/invariant safety depends on DB constraints and retry outcomes.

## Study Notes
- Clear split exists between transaction-scoped primitives (`remove_comaintainer`) and externally safe wrappers (`remove_comaintainers`).
- Null-object notification design avoids branching in downstream notification dispatch loops.
- Authentication gates in `make_context` intentionally reduce sensitive per-user query work for anonymous views.
