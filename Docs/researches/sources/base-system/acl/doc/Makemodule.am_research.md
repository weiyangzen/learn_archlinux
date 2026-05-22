# Research: sources/base-system/acl/doc/Makemodule.am

## Purpose
Automake fragment declaring which documentation files are installed/distributed with ACL package tarballs.

## Important Symbols / Config / Interfaces
- `dist_doc_DATA +=` includes:
  - `doc/CHANGES`
  - `doc/COPYING`
  - `doc/COPYING.LGPL`
  - `doc/extensions.txt`
  - `doc/libacl.txt`
- `EXTRA_DIST +=` includes:
  - `doc/INSTALL`
  - `doc/TODO`

## Dependencies
- Consumed by automake build composition; expects parent makefiles to aggregate module fragments.
- Depends on file presence under `doc/` during distribution generation.

## Integration Role
Controls documentation payload in `make dist` and install documentation sets, affecting what downstream packagers/users receive.

## Risks / Watchpoints
- Missing entries here can silently omit critical legal/docs files from dist artifacts.
- `EXTRA_DIST` files are shipped but not necessarily installed as docs; downstream assumptions can diverge.

## Study Notes
- If adding new authoritative docs or compliance files, update this fragment to ensure distribution coverage.
