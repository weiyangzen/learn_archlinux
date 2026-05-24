# Folder Research: sources/arch-packaging/devtools/src/lib/repo

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/src/lib/repo/clean.sh`

- Status: `OK`
- - Purpose: Implements `pkgctl repo clean`, removing untracked and ignored files (`git clean -x -d`) from one or more package repository working trees.
- - Important symbols/config: `pkgctl_repo_clean_usage`, `pkgctl_repo_clean`; parses `--interactive` and `--dry-run`; defaults `paths=(".")` when no positional input; requires `PKGBUILD` and `.git` in each target.

### `sources/arch-packaging/devtools/src/lib/repo/clone.sh`

- Status: `OK`
- - Purpose: Implements `pkgctl repo clone`, cloning packaging repos from canonical GitLab namespace and then applying repo configuration (and optional version switch).
- - Important symbols/config: `pkgctl_repo_clone_usage`, `pkgctl_repo_clone`; supports `--maintainer`, `--universe`, `--protocol https`, `--switch`, and `--jobs`; defaults protocol to SSH (`GIT_PACKAGING_URL_SSH`) and j...

### `sources/arch-packaging/devtools/src/lib/repo/configure.sh`

- Status: `OK`
- - Purpose: Implements `pkgctl repo configure`, normalizing repo remotes, branch behavior, hooks/excludes, and signing identity based on distro spec + `makepkg.conf`.
- - Important symbols/config: `pkgctl_repo_configure_usage`, helper parsers `get_packager_name/get_packager_email`, validators `is_packager_name_valid/is_packager_email_official`, main `pkgctl_repo_configure`; uses `GIT...

### `sources/arch-packaging/devtools/src/lib/repo/create.sh`

- Status: `OK`
- - Purpose: Implements `pkgctl repo create`, creating new packaging projects in canonical GitLab namespace with optional immediate clone/configure follow-up.
- - Important symbols/config: `pkgctl_repo_create_usage`, `pkgctl_repo_create`; options `--clone`; autodetect mode when run inside a directory containing `PKGBUILD` (uses current basename as pkgbase and runs configure l...

### `sources/arch-packaging/devtools/src/lib/repo/switch.sh`

- Status: `OK`
- - Purpose: Implements `pkgctl repo switch`, checking out a target version/tag/branch (or previous ref via `-`) across one or more package repos.
- - Important symbols/config: `pkgctl_repo_switch_usage`, `pkgctl_repo_switch`; options `--discard-changes`/`--force`; resolves version input through `get_tag_from_pkgver` before `git checkout`.

### `sources/arch-packaging/devtools/src/lib/repo/web.sh`

- Status: `OK`
- - Purpose: Implements `pkgctl repo web`, opening or printing canonical HTTPS URLs for packaging repositories.
- - Important symbols/config: `pkgctl_repo_web_usage`, `pkgctl_repo_web`; option `--print` switches from `xdg-open` to stdout output; with no args, infers pkgbase from `origin` remote in current Git repo.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
