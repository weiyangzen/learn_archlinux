# Folder Research: sources/arch-packaging/aurweb/aurweb/routers

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 11
- Recursive files: 11
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/aurweb/routers/__init__.py`

- Status: `OK`
- Defines the router module registry for the FastAPI app. It centralizes which router modules are imported and exposed to application startup.
- - `APP_ROUTES`: Ordered list of router modules expected to expose a `.router` (`fastapi.APIRouter`).

### `sources/arch-packaging/aurweb/aurweb/routers/accounts.py`

- Status: `OK`
- Implements account lifecycle and account-admin pages: password reset, registration, profile editing/viewing, account search/delete, and Terms of Service acceptance workflows.
- - Routes:

### `sources/arch-packaging/aurweb/aurweb/routers/auth.py`

- Status: `OK`
- Implements classic login/logout endpoints and cookie session setup for AUR local authentication.
- - Routes:

### `sources/arch-packaging/aurweb/aurweb/routers/html.py`

- Status: `OK`
- Holds core site-level HTML routes: favicon redirect, language switching, homepage/dashboard rendering, archive checksum retrieval, Prometheus metrics endpoint, and a test 503 endpoint.
- - Routes:

### `sources/arch-packaging/aurweb/aurweb/routers/package_maintainer.py`

- Status: `OK`
- Implements Package Maintainer (PM) governance workflows: proposal listing, proposal detail/voting, and proposal creation (`/addvote`).
- - Constants:

### `sources/arch-packaging/aurweb/aurweb/routers/packages.py`

- Status: `OK`
- Handles package listing/search, single package detail views, and bulk package actions from package list UI.
- - Routes:

### `sources/arch-packaging/aurweb/aurweb/routers/pkgbase.py`

- Status: `OK`
- Implements package-base centric workflows: view/redirect logic, comments lifecycle, votes/notifications, flag/unflag, adopt/disown, co-maintainer management, request submission, deletion, and merging.
- - Broad route surface including:

### `sources/arch-packaging/aurweb/aurweb/routers/requests.py`

- Status: `OK`
- Provides package-request listing/filtering and request-closing workflows for authenticated users.
- - Routes:

### `sources/arch-packaging/aurweb/aurweb/routers/rpc.py`

- Status: `OK`
- Implements AUR RPC API routing, including legacy query style (`/rpc`) and OpenAPI-style versioned endpoints (`/rpc/v{version}/...`).
- - Core functions:

### `sources/arch-packaging/aurweb/aurweb/routers/rss.py`

- Status: `OK`
- Generates RSS feeds for newest and recently modified AUR packages, with server-side caching and HTTP cache headers.
- - Routes:

### `sources/arch-packaging/aurweb/aurweb/routers/sso.py`

- Status: `OK`
- Implements OpenID Connect SSO login/authentication/logout flows and maps SSO identities to existing AUR user accounts.
- - OAuth client setup via `authlib`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
