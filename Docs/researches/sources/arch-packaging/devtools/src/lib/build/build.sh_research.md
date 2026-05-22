# Research: `sources/arch-packaging/devtools/src/lib/build/build.sh`

## Purpose
This library script implements `pkgctl build` orchestration for Arch packaging workflows in clean chroots. It parses build/release/install/versioning options, resolves repository/architecture targets, optionally edits and mutates `PKGBUILD`, executes local or offloaded builds, and handles post-build release, host install, and repo DB update actions.

## Important symbols and configuration
- Include guard: `DEVTOOLS_INCLUDE_BUILD_SH`.
- Library root: `_DEVTOOLS_LIBRARY_DIR` (defaults to `@pkgdatadir@`).
- Main entry points:
  - `pkgctl_build_usage`: CLI help text.
  - `pkgctl_build_check_option_group_repo`: enforces mutual exclusion for `--repo`, `--testing`, `--staging`.
  - `pkgctl_build_check_option_group_ver`: enforces mutual exclusion for `--pkgver`, `--pkgrel`, `--rebuild`.
  - `pkgctl_build`: full option parsing and build pipeline.
- Key options/state in `pkgctl_build`:
  - Build mode: `OFFLOAD`, `OFFLOAD_HOST`, `BUILD_OPTIONS`, `MAKECHROOT_OPTIONS`, `MAKEPKG_OPTIONS`.
  - Targeting: `REPO`, `STAGING`, `TESTING`, `BUILD_ARCH`.
  - PKGBUILD mutation: `PKGVER`, `PKGREL`, `REBUILD`, `UPDATE_CHECKSUMS`, `EDIT`.
  - Release/install: `RELEASE`, `DB_UPDATE`, `MESSAGE`, `INSTALL_TO_HOST`, `INSTALL_HOST_PACKAGES`.
  - Worker identity: `WORKER_SLOT` -> `WORKER="${USER}-${WORKER_SLOT}"`.

## Dependencies
- Sourced devtools modules:
  - `lib/common.sh`
  - `lib/build/offload.sh`
  - `lib/db/update.sh`
  - `lib/release.sh`
  - `lib/util/git.sh`
  - `lib/util/makepkg.sh`
  - `lib/util/srcinfo.sh`
  - `lib/util/pacman.sh`
  - `lib/util/pkgbuild.sh`
  - validation modules (`valid-build-install.sh`, `valid-repos.sh`, `valid-tags.sh`, `valid-inspect.sh`)
- makepkg messaging API: `/usr/share/makepkg/util/message.sh`.
- External tools: `b2sum`, `awk`, `tty`, `sed`, `nproc`, `pacman`, `sudo`, repository-specific `*-build` tools.

## Integration role
- Core coordinator for package build lifecycle in this repo’s vendored `devtools` source tree.
- Integrates with:
  - Repo detection/cache (`update_pacman_repo_cache`, `get_pacman_repo_from_pkgbuild`).
  - PKGBUILD manipulation (`pkgbuild_set_pkgver`, `pkgbuild_set_pkgrel`, `pkgbuild_update_checksums`).
  - Build execution path:
    - local: direct `${pkgrepo}-${arch}-build`
    - remote: `pkgctl_build_offload_client`
  - Post-build metadata update: `write_srcinfo_file`.
  - Release pipeline: `pkgctl_release`, optionally `pkgctl_db_update`.

## Risks and edge cases
- Running `PKGBUILD` via shell source (`. ./PKGBUILD`) executes shell code; this is expected in Arch tooling but remains a trust boundary.
- `--install-to-chroot` warns reproducibility can be broken; stateful chroot mutation may affect deterministic builds.
- `--nocheck` is allowed but warned as policy-sensitive for official packages.
- Worker slot auto-resolution uses `tty`; non-interactive contexts may fallback to random slot, impacting reproducibility of chroot naming.
- Rebuild increment logic assumes numeric-leading `pkgrel`; non-standard formats hard-fail.
- Offload vs local path handling differs (`realpath` usage for chroot installs), so path semantics can vary by mode.

## Study notes
- Repository target resolution policy is conservative:
  - For known official packages, explicit `--repo` is rejected unless target ends with `unstable`.
  - `core` defaults to `core-testing` when no explicit staging/testing mode is set.
- Architecture resolution rules:
  - `multilib*` leads to empty `arch` marker for build tool naming.
  - `arch=(any)` maps to primary valid arch entry.
- PKGBUILD is checksum-tracked and re-sourced after potential edits or build-side mutations, ensuring subsequent steps operate on current metadata.
- Host install in `auto` mode is selective: only split packages already installed on host are upgraded.
