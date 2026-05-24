# Folder Research: sources/arch-packaging/aurweb/doc

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 9
- Recursive files: 18
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/aurweb/doc/repos`
- `sources/arch-packaging/aurweb/doc/specs`

## Direct File Signals

### `sources/arch-packaging/aurweb/doc/Makefile`

- Status: `OK`
- Tiny documentation build helper for the `doc/` subtree. It only defines how to generate `rpc.html` from `rpc.txt` via AsciiDoc and how to clean generated HTML.
- - `all: rpc.html`: default target builds only RPC HTML doc.

### `sources/arch-packaging/aurweb/doc/docker.md`

- Status: `OK`
- Operational guide for running aurweb with Docker Compose, covering local development and an `aur-dev` deployment profile, plus service-specific behavior.
- - Profiles:

### `sources/arch-packaging/aurweb/doc/git-archive.md`

- Status: `OK`
- Specification overview for aurweb-generated archive Git repositories created by `aurweb/scripts/git_archive.py`, including fetch/update workflow and spec module model.
- - Warning: implementation is experimental.

### `sources/arch-packaging/aurweb/doc/git-interface.txt`

- Status: `OK`
- Primary architecture document for aurweb’s Git/SSH interface: namespaced Git storage model, SSH authentication path, command shell behavior, update-hook policy, and admin tuning.
- - Storage model:

### `sources/arch-packaging/aurweb/doc/i18n.md`

- Status: `OK`
- Contributor workflow for creating and maintaining aurweb translations using GNU gettext files and Transifex project coordination.
- - External platform: Transifex aurweb project and language teams.

### `sources/arch-packaging/aurweb/doc/maintenance.txt`

- Status: `OK`
- Comprehensive maintenance playbook: component overview, upgrade procedure, scheduled jobs, and administrative controls for aurweb production operation.
- - Components documented:

### `sources/arch-packaging/aurweb/doc/rpc.txt`

- Status: `OK`
- Functional specification for aurweb RPC v5 query interface, including search/info semantics and argument-order edge cases for multi-arg requests.
- - Endpoint pattern: `/rpc?v=5&type=<search|info|multiinfo...>`.

### `sources/arch-packaging/aurweb/doc/sso.txt`

- Status: `OK`
- Quick-start setup guide for integrating aurweb with Keycloak-based OpenID Connect single sign-on in local/developer environments.
- - Keycloak install source: official Arch package (`pacman -S keycloak`).

### `sources/arch-packaging/aurweb/doc/web-auth.md`

- Status: `OK`
- Defines aurweb web-session authentication model: cookie attributes, login algorithm, session verification logic, and production-facing auth configuration assumptions.
- - Primary auth cookie: `AURSID`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
