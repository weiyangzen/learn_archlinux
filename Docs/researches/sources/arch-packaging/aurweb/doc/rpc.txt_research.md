# Research: sources/arch-packaging/aurweb/doc/rpc.txt

## Purpose
Functional specification for aurweb RPC v5 query interface, including search/info semantics and argument-order edge cases for multi-arg requests.

## Important Symbols / Config
- Endpoint pattern: `/rpc?v=5&type=<search|info|multiinfo...>`.
- Search fields (`by=`): `name`, `name-desc`, `maintainer`, `depends`, `makedepends`, `optdepends`, `checkdepends`.
- `by` default is `name-desc`.
- Maintainer search with empty `arg` returns orphan packages.
- Info form supports repeated `arg[]` names.
- Method behavior notes:
- `GET` historical `multiinfo` parsing is order-sensitive in query-string scanning.
- `POST` (experimental) supports `arg` and `arg[]` in unison.
- JSONP callback example present (`callback=`).

## Dependencies
- HTTP layer supporting GET (and experimental POST for this path).
- Backend parser logic with compatibility behavior for historical clients.
- Package metadata database queried by search/info calls.

## Integration Role
- Public machine interface for package metadata consumption by tools, web clients, and automation.
- Forms a stable-ish API contract while documenting legacy quirks clients may rely on.

## Risks
- GET argument-order quirks can produce surprising results for naive client builders.
- Experimental POST semantics can diverge from historical multiinfo assumptions.
- JSONP callback support has security and modernity considerations if used carelessly.

## Study Notes
- Consumers should normalize on explicit, deterministic argument construction and test against both empty and repeated argument cases.
