# Research: `sources/arch-packaging/aurweb/aurweb/rpc.py`

## Purpose
Implements the aurweb RPC API core: request validation, handler dispatch, package search/info/suggestion queries, and JSON response shaping.

## Important Symbols / Config
- `documentation()`: returns static RPC HTML docs from `doc/rpc.html`.
- `RPC` class:
- `EXPOSED_VERSIONS = {5}`.
- `EXPOSED_TYPES`: `info`, `multiinfo`, `search`, `msearch`, `suggest`, `suggest-pkgbase`.
- type alias map `TYPE_ALIASES = {"info": "multiinfo"}`.
- accepted `by` fields and aliases (`name-desc->nd`, `maintainer->m`, etc.).
- Validation/dispatch pipeline:
- `_verify_inputs`, `_enforce_args`, `_handle_callback`, `handle`.
- Data shaping:
- `get_json_data` includes package base metadata and popularity normalization.
- `get_info_json_data` extends with dependency/relations/licenses/keywords/comaintainers.
- Query construction:
- `entities(query)` adds joins/entities/grouping.
- `subquery(ids)` unions multiple subqueries for enriched info.
- Handlers:
- `_handle_multiinfo_type`
- `_handle_search_type` (+ special `provides` union behavior)
- `_handle_msearch_type`
- `_handle_suggest_type`
- `_handle_suggest_pkgbase_type`
- Output modes:
- normal: dict with `version/type/resultcount/results`
- suggestions: bare list of names.
- Config-driven limits: `[options] max_rpc_results`, `[options] snapshot_uri`.

## Dependencies
- SQLAlchemy ORM and expressions.
- Internal: `aurweb.db`, `aurweb.models`, `aurweb.packages.search.RPCSearch`, `aurweb.defaults`, `aurweb.time`, `aurweb.filters.number_format`, `aurweb.exceptions.RPCError`.

## Integration Role
Core backend contract for external RPC consumers. It encapsulates API semantics and enforces result limits to protect backend resources.

## Risks
- Query complexity is high, especially in `subquery` union paths; performance regressions are likely if schema/index assumptions change.
- Mutable default args (`args=[]`) appear in many methods; currently used safely but still a Python footgun pattern.
- Response schema differences for suggestion types require careful client handling.

## Study Notes
Trace route-layer argument parsing and rate-limit enforcement to see full end-to-end RPC request lifecycle.
