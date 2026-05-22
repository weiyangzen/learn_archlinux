# Research: sources/arch-packaging/devtools/src/lib/repo/switch.sh

- Purpose: Implements `pkgctl repo switch`, checking out a target version/tag/branch (or previous ref via `-`) across one or more package repos.
- Important symbols/config: `pkgctl_repo_switch_usage`, `pkgctl_repo_switch`; options `--discard-changes`/`--force`; resolves version input through `get_tag_from_pkgver` before `git checkout`.
- Dependencies: Sources `lib/common.sh` and makepkg message helpers; relies on `git`, `realpath`, and `get_tag_from_pkgver` from shared library code.
- Integration role: Version-navigation utility used standalone and by `repo clone --switch` to land freshly cloned repos at a specific release point.
- Risks: `--force` discards local changes; missing/invalid refs fail per repository. Path validation is mixed strict/soft (`die` on missing path, `error`+continue on non-git dirs), so batch runs can partially succeed.
- Study notes: If no paths are passed, command requires current dir to look like a package repo (`PKGBUILD` present) before defaulting to `.`.
