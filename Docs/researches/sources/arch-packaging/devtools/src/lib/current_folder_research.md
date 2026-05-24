# Folder Research: sources/arch-packaging/devtools/src/lib

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 19
- Recursive files: 55
- Direct child folders: 10

## Direct Child Folders

- `sources/arch-packaging/devtools/src/lib/api`
- `sources/arch-packaging/devtools/src/lib/aur`
- `sources/arch-packaging/devtools/src/lib/auth`
- `sources/arch-packaging/devtools/src/lib/build`
- `sources/arch-packaging/devtools/src/lib/db`
- `sources/arch-packaging/devtools/src/lib/issue`
- `sources/arch-packaging/devtools/src/lib/license`
- `sources/arch-packaging/devtools/src/lib/repo`
- `sources/arch-packaging/devtools/src/lib/util`
- `sources/arch-packaging/devtools/src/lib/version`

## Direct File Signals

### `sources/arch-packaging/devtools/src/lib/archroot.sh`

- Status: `OK`
- Provides root escalation and btrfs subvolume helpers used by chroot-related tooling.
- - `CHROOT_VERSION='v6'`: library compatibility marker.

### `sources/arch-packaging/devtools/src/lib/aur.sh`

- Status: `OK`
- Implements `pkgctl aur` command dispatch and help text for AUR-related operations.
- - Include guard: `DEVTOOLS_INCLUDE_AUR_SH`.

### `sources/arch-packaging/devtools/src/lib/auth.sh`

- Status: `OK`
- Implements `pkgctl auth` command family for authentication workflows.
- - Include guard: `DEVTOOLS_INCLUDE_AUTH_SH`.

### `sources/arch-packaging/devtools/src/lib/cache.sh`

- Status: `OK`
- Centralizes XDG cache location and safe cache-file initialization.
- - Include guard: `DEVTOOLS_INCLUDE_CACHE_SH`.

### `sources/arch-packaging/devtools/src/lib/common.sh`

- Status: `OK`
- Core shared runtime for devtools: environment defaults, colorized logging, traps, locks, package parsing, and general utilities.
- - Include guard stores/restores nounset mode: `DEVTOOLS_INCLUDE_COMMON_SH="$(set +o|grep nounset)"`.

### `sources/arch-packaging/devtools/src/lib/config.sh`

- Status: `OK`
- Handles persisted devtools configuration, currently focused on GitLab token management.
- - Include guard: `DEVTOOLS_INCLUDE_CONFIG_SH`.

### `sources/arch-packaging/devtools/src/lib/db.sh`

- Status: `OK`
- Implements `pkgctl db` command dispatcher for repository database operations.
- - Include guard: `DEVTOOLS_INCLUDE_DB_SH`.

### `sources/arch-packaging/devtools/src/lib/license.sh`

- Status: `OK`
- Implements `pkgctl license` command family to check/setup package license compliance tooling.
- - Include guard: `DEVTOOLS_INCLUDE_LICENSE_SH`.

### `sources/arch-packaging/devtools/src/lib/release.sh`

- Status: `OK`
- Coordinates package release: target repo resolution, commit/tag/upload via `commitpkg`, and optional DB update.
- - Include guard: `DEVTOOLS_INCLUDE_RELEASE_SH`.

### `sources/arch-packaging/devtools/src/lib/repo.sh`

- Status: `OK`
- Implements `pkgctl repo` command dispatch for packaging repository lifecycle operations.
- - Include guard: `DEVTOOLS_INCLUDE_REPO_SH`.

### `sources/arch-packaging/devtools/src/lib/search.sh`

- Status: `OK`
- Provides `pkgctl search` across Arch packaging GitLab projects with `pretty`, `plain`, and `json` output modes.
- - Include guard: `DEVTOOLS_INCLUDE_SEARCH_SH`.

### `sources/arch-packaging/devtools/src/lib/valid-build-install.sh`

- Status: `OK`
- Defines allowed values for build-install mode selection.
- - `DEVTOOLS_VALID_BUILD_INSTALL=(none auto all)`.

### `sources/arch-packaging/devtools/src/lib/valid-inspect.sh`

- Status: `OK`
- Defines accepted modes for post-build/package inspection behavior.
- - `DEVTOOLS_VALID_INSPECT_MODES=(never always failure)`.

### `sources/arch-packaging/devtools/src/lib/valid-issue.sh`

- Status: `OK`
- Collects canonical value sets used for issue creation/search/update workflows.
- - `DEVTOOLS_VALID_ISSUE_SEVERITY=(lowest low medium high critical)`.

### `sources/arch-packaging/devtools/src/lib/valid-repos.sh`

- Status: `OK`
- Defines valid official and build-target repository names.
- - `DEVTOOLS_VALID_REPOS`: includes stable, staging/testing, and unstable repos (`core`, `extra`, `multilib`, `gnome-unstable`, `kde-unstable` families).

### `sources/arch-packaging/devtools/src/lib/valid-search.sh`

- Status: `OK`
- Defines supported output formats for `pkgctl search`.
- - `valid_search_output_format=(pretty plain json)`.

### `sources/arch-packaging/devtools/src/lib/valid-tags.sh`

- Status: `OK`
- Defines valid architecture and repo-tag combinations for release/build metadata.
- - `DEVTOOLS_VALID_BINARY_ARCHES=(x86_64)`.

### `sources/arch-packaging/devtools/src/lib/valid-version.sh`

- Status: `OK`
- Defines accepted output formats for version-checking commands.
- - `DEVTOOLS_VALID_VERSION_OUTPUT_FORMAT=(pretty json)`.

### `sources/arch-packaging/devtools/src/lib/version.sh`

- Status: `OK`
- Implements `pkgctl version` command dispatch for upstream version checking and upgrade/setup flows.
- - Include guard: `DEVTOOLS_INCLUDE_VERSION_SH`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
