# Folder Research: sources/arch-packaging/aurweb/aurweb

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 24
- Recursive files: 117
- Direct child folders: 11

## Direct Child Folders

- `sources/arch-packaging/aurweb/aurweb/archives`
- `sources/arch-packaging/aurweb/aurweb/auth`
- `sources/arch-packaging/aurweb/aurweb/git`
- `sources/arch-packaging/aurweb/aurweb/models`
- `sources/arch-packaging/aurweb/aurweb/packages`
- `sources/arch-packaging/aurweb/aurweb/pkgbase`
- `sources/arch-packaging/aurweb/aurweb/requests`
- `sources/arch-packaging/aurweb/aurweb/routers`
- `sources/arch-packaging/aurweb/aurweb/scripts`
- `sources/arch-packaging/aurweb/aurweb/testing`
- `sources/arch-packaging/aurweb/aurweb/users`

## Direct File Signals

### `sources/arch-packaging/aurweb/aurweb/__init__.py`

- Status: `OK`
- Empty package marker for the `aurweb` Python package.
- No symbols, constants, imports, or runtime side effects.

### `sources/arch-packaging/aurweb/aurweb/asgi.py`

- Status: `OK`
- Primary FastAPI application bootstrap and middleware hub for aurweb. It configures startup behavior, tracing, metrics instrumentation, exception handling, response security headers, TOS gating, and ID-based redirect b...
- - `app = FastAPI(lifespan=lifespan)`: exported ASGI app entrypoint.

### `sources/arch-packaging/aurweb/aurweb/aur_logging.py`

- Status: `OK`
- Centralized logging bootstrap. Ensures logging config file is loaded on import and provides a thin `get_logger` wrapper.
- - Import-time setup:

### `sources/arch-packaging/aurweb/aurweb/aur_redis.py`

- Status: `OK`
- Provides shared Redis connection abstraction with a fake in-memory fallback when Redis caching is not enabled.
- - Global `pool` memo for persistent pool/handle reuse.

### `sources/arch-packaging/aurweb/aurweb/benchmark.py`

- Status: `OK`
- Minimal utility class for simple elapsed-time measurement.
- - `Benchmark.start()`: records current UTC timestamp (float seconds).

### `sources/arch-packaging/aurweb/aurweb/cache.py`

- Status: `OK`
- Redis-backed caching helpers for callable results and SQLAlchemy query outcomes.
- - Module-global `_redis = redis_connection()`.

### `sources/arch-packaging/aurweb/aurweb/captcha.py`

- Status: `OK`
- Implements aurweb CAPTCHA generation/verification helpers and registers Jinja filters used by templates.
- - `get_captcha_salts()`: derives six salts from current user count (`aurweb-{count-i}`).

### `sources/arch-packaging/aurweb/aurweb/config.py`

- Status: `OK`
- Global configuration loader/accessor for aurweb, supporting defaults merge, runtime mutation, and persistent save.
- - Lazy singleton parser `_parser` built by `_get_parser()`.

### `sources/arch-packaging/aurweb/aurweb/cookies.py`

- Status: `OK`
- Single-responsibility helper for cookie `SameSite` policy value.
- - `samesite() -> "lax"`: hard-coded cookie same-site mode.

### `sources/arch-packaging/aurweb/aurweb/db.py`

- Status: `OK`
- Database abstraction layer combining SQLAlchemy engine/session management with helper CRUD utilities and legacy raw-connection compatibility wrappers.
- - Driver map: `DRIVERS = {"mysql": "mysql+mysqldb"}`.

### `sources/arch-packaging/aurweb/aurweb/defaults.py`

- Status: `OK`
- Defines centralized default constants for pagination and RPC search behavior.
- - `O = 0`: default offset.

### `sources/arch-packaging/aurweb/aurweb/exceptions.py`

- Status: `OK`
- Defines domain-specific exception hierarchy and form-exception helper decorator for FastAPI POST routes.
- - Base class: `AurwebException`.

### `sources/arch-packaging/aurweb/aurweb/filters.py`

- Status: `OK`
- Registers Jinja2 filters/functions for pagination, i18n, datetime formatting, query manipulation, and presentation utilities.
- - Pagination:

### `sources/arch-packaging/aurweb/aurweb/initdb.py`

- Status: `OK`
- CLI utility to initialize aurweb database schema and seed required reference data; optionally sync Alembic migration state.
- - `feed_initial_data(conn)`: inserts bootstrap rows for `AccountTypes`, `DependencyTypes`, `RelationTypes`, `RequestTypes`.

### `sources/arch-packaging/aurweb/aurweb/l10n.py`

- Status: `OK`
- Localization layer that defines supported languages and provides cached gettext translators selected per request context.
- - `SUPPORTED_LANGUAGES`: ordered map of locale code to display name.

### `sources/arch-packaging/aurweb/aurweb/prometheus.py`

- Status: `OK`
- Defines Prometheus metrics and instrumentation callbacks for HTTP and RPC traffic in FastAPI.
- - Global instrumentator: `_instrumentator = Instrumentator()` and accessor `instrumentator()`.

### `sources/arch-packaging/aurweb/aurweb/ratelimit.py`

- Status: `OK`
- Implements API rate-limit accounting and threshold checks with dual backend modes: Redis cache or database fallback.
- - Redis path `_update_ratelimit_redis(request, pipeline)`:

### `sources/arch-packaging/aurweb/aurweb/rpc.py`

- Status: `OK`
- Implements the aurweb RPC API core: request validation, handler dispatch, package search/info/suggestion queries, and JSON response shaping.
- - `documentation()`: returns static RPC HTML docs from `doc/rpc.html`.

### `sources/arch-packaging/aurweb/aurweb/schema.py`

- Status: `OK`
- Declarative SQLAlchemy schema definition for aurweb database tables, indexes, and backend-specific type compilation behavior.
- - `metadata = MetaData()` and many `Table(...)` declarations for core domain entities.

### `sources/arch-packaging/aurweb/aurweb/spawn.py`

- Status: `OK`
- Developer/test utility to spawn an aurweb ASGI server and nginx reverse proxy together, with lifecycle management for child processes.
- - Global runtime state: `children`, `temporary_dir`, `verbosity`, `asgi_backend`, `workers`.

### `sources/arch-packaging/aurweb/aurweb/statistics.py`

- Status: `OK`
- Computes and caches site-level package/user/request statistics for homepage counters and Prometheus gauges.
- - `cache_expire` from `[cache] expiry_time_statistics` (default 300s).

### `sources/arch-packaging/aurweb/aurweb/templates.py`

- Status: `OK`
- Jinja2 templating infrastructure: environment setup, filter/function registration, request context assembly, and HTML rendering.
- - Global Jinja environment `_env` with `FileSystemLoader(<aurwebdir>/templates)`, `autoescape=True`, i18n extension.

### `sources/arch-packaging/aurweb/aurweb/time.py`

- Status: `OK`
- Time and timezone helper module for request-specific timezone selection and display support.
- - `tz_offset(name)`: computes textual UTC offset (`+HH:MM`/`-HH:MM`).

### `sources/arch-packaging/aurweb/aurweb/util.py`

- Status: `OK`
- General utility toolbox spanning validation, random generation, query hashing, shell/process helpers, SSH key parsing, and request error wrapping.
- - Security/random:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
