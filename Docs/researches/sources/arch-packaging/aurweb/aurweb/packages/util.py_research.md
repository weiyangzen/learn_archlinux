# Research: sources/arch-packaging/aurweb/aurweb/packages/util.py

## Purpose
Holds package-domain utility functions and template filters for dependency display, package/source linking, package lookup helpers, cached package updates, reverse dependency queries, and dependency-provider resolution across AUR + official repositories.

## Important symbols/config
- Template filters (`@register_filter`):
  - `dep_extra`, `dep_extra_desc` (dependency annotation rendering)
  - `pkgname_link`, `package_link` (URL routing decisions)
  - `provides_markup` (provider link markup)
  - `out_of_date` (query filter)
  - `source_uri` (source display and URI construction)
- Dependency annotation helpers:
  - `dep_extra_with_arch`, type-specific wrappers (`dep_makedepends_extra`, etc.).
- Lookup/retrieval helpers:
  - `get_pkg_or_base(...)` and `get_pkgbase_comment(...)` raise 404 `HTTPException` on misses.
- Cache-backed recent updates:
  - `updated_packages(limit=0, cache_ttl=600)` uses Redis key `package_updates` and `orjson` serialization.
- Vote/notification state projection:
  - `query_voted`, `query_notified` return `dict[PackageBase.ID -> bool]` via `defaultdict(bool)`.
- Dependency queries:
  - `query_package_dependencies`, `pkg_required`, `query_required_by_package_dependencies` support limit vs full-count paths.
- Dependency provider resolver:
  - `lookup_aur_packages`, `lookup_dependencies` merge AUR `PackageRelation(PROVIDES)` and official provider data.
- Source normalization:
  - `strip_vcs_prefix` and `source_uri` handle `name::uri`, plain URI, and fallback `options.source_file_uri` formatting.

## Dependencies
- External libs: `orjson`, FastAPI exceptions, SQLAlchemy query primitives.
- Internal systems: `aurweb.db`, `aurweb.config`, `aurweb.templates.register_filter`, Redis connector (`aurweb.aur_redis.redis_connection`).
- Domain models: package, dependency, relation, official provider, vote/notification/comment/source entities.
- Constants: `OFFICIAL_BASE`, `PROVIDES_ID`.

## Integration role
- Shared helper layer reused by templates, package detail pages, and request handlers needing package/dependency metadata.
- Bridges web rendering with persistence and caching (DB + Redis).
- Normalizes how links and source URIs are generated, improving consistency across UI surfaces.

## Risks
- `dep_extra` dynamically resolves function by dependency type name using `globals()`; unexpected/mismatched names can yield `NoneType` call failures.
- `updated_packages` cache key is global (`package_updates`) and not parameterized by `limit`; mixed callers can receive stale/wrongly-sized cached payloads.
- `provides_markup` builds HTML via string concatenation without explicit escaping at this layer; safety depends on template engine escaping contract.
- `pkg_required` docstring mentions `limit` parameter that function does not accept (documentation drift).
- `source_uri` assumes config format string compatibility with `(source, pkgbase)` tuple; malformed config can break URL rendering.

## Study notes
- `lookup_dependencies` intentionally excludes official providers where `Provides == Name` from provider-map entries while still tracking the package in `official_packages`.
- `query_*_dependencies` optimize total counting by doing `count()` only when limited fetch reaches `max_listing` threshold.
- Reverse dependency and provider lookup logic is central for package detail dependency UX and should be benchmarked for large dependency sets.
