# Research: sources/arch-packaging/aurweb/aurweb/routers/__init__.py

## Purpose
Defines the router module registry for the FastAPI app. It centralizes which router modules are imported and exposed to application startup.

## Important Symbols / Config
- `APP_ROUTES`: Ordered list of router modules expected to expose a `.router` (`fastapi.APIRouter`).
- Module imports: `accounts`, `auth`, `html`, `package_maintainer`, `packages`, `pkgbase`, `requests`, `rpc`, `rss`, `sso`.

## Dependencies
- Internal router modules only; no DB/config logic in this file.

## Integration Role
Acts as the composition boundary between app bootstrap and feature routers. Startup code can iterate `APP_ROUTES` and include each route set without hardcoding each route path separately.

## Risks
- Missing module in `APP_ROUTES` silently drops endpoints from runtime.
- Order changes can affect route conflict resolution if overlapping patterns exist.

## Study Notes
- This file is intentionally minimal and serves as the authoritative route registration list for the AUR web application surface.
