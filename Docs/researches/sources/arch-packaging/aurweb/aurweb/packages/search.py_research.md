# Research: sources/arch-packaging/aurweb/aurweb/packages/search.py

## Purpose
Provides SQLAlchemy query-builder classes for package discovery and ordering:
- `PackageSearch` for web/UI search modes.
- `RPCSearch` for RPC API-specific `by` semantics and dependency/relation/group lookups.

## Important symbols/config
- `PackageSearch.FULL_SORT_ORDER`: short ordering map (`d` -> `desc`, `a` -> `asc`).
- Join helpers with idempotent flags:
  - `_join_user`, `_join_keywords`, `_join_comaint`.
- Search handlers (`search_by_cb`): name/description, exact variants, package base, keywords, maintainer, comaintainer, maintainer-or-comaintainer, submitter.
- Sort handlers (`sort_by_cb`): name, votes, popularity, voted-by-user, notify-state, maintainer, last-modified.
- `search_by(...)`: sanitizes invalid search key to default `nd`.
- `sort_by(...)`: sanitizes invalid sort key to default popularity and invalid ordering to descending.
- `RPCSearch`:
  - removes unsupported keys (`b`, `N`, `B`, `M`),
  - adds `depends`, `makedepends`, `optdepends`, `checkdepends`, `provides`, `conflicts`, `replaces`, `groups`,
  - overrides `search_by(...)` to avoid fallback coercion (invalid key should be handled by caller/RPC layer).

## Dependencies
- SQLAlchemy: `and_`, `or_`, `case`, `orm.Query`.
- Core models: `Package`, `PackageBase`, `User`, `Group`.
- Relational models: `PackageVote`, `PackageNotification`, `PackageKeyword`, `PackageGroup`, `PackageComaintainer`, dependency/relation tables.
- Constant IDs: dependency-type IDs and relation-type IDs.

## Integration role
- Main query composition layer between HTTP/RPC parameter parsing and DB retrieval.
- Encapsulates search/sort behavior so route handlers can remain thin.
- User-aware joins enable rendering of personalized states (voted/notified) in result sets.

## Risks
- Performance risks are explicitly noted in `_sort_by_voted` and `_sort_by_notify` comments (PHP path causing slower behavior).
- `RPCSearch.search_by` performs no key validation fallback; missing callback can lead to `NoneType` call errors if upstream validation fails.
- Multiple joins/grouping (especially keywords/comaintainer/dependency/relation searches) can produce heavier queries and potential duplicate-handling complexity.
- Partial type hints return `orm.Query` while methods often return `self`; may confuse static analysis and future refactors.

## Study notes
- Constructor-level left joins for user vote/notification are only enabled when `user` is passed, avoiding extra joins for anonymous traffic.
- `_search_by_keywords` in `PackageSearch` lowercases terms and groups by package name, while RPC keyword search is exact-match and single-term style.
- `count()` and `results()` expose the accumulated query object, allowing caller-controlled pagination/consumption.
