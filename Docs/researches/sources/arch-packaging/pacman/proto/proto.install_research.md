# Research: sources/arch-packaging/pacman/proto/proto.install

## Purpose
Skeleton `.install` scriptlet template for package lifecycle hooks executed by pacman during install, upgrade, and removal.

## Important Symbols and Configuration
- Hook function stubs (commented): `pre_install`, `post_install`, `pre_upgrade`, `post_upgrade`, `pre_remove`, `post_remove`.
- Documented positional arguments:
- `$1` new package version for install/upgrade hooks.
- `$2` old package version for upgrade hooks.
- Guidance header explicitly instructs packagers to keep only needed functions.

## Dependencies
- Invoked by pacman scriptlet runner when referenced from `install=` in a PKGBUILD.
- Requires POSIX shell-compatible commands for any inserted logic.

## Integration Role
Provides the post-build operational extension point for package maintainers to run migration, cache, user-message, or service-adjustment logic tied to package transactions.

## Risks and Footguns
- Scriptlets run with elevated transaction context; unsafe commands can break system state.
- Overusing hooks for tasks better handled by systemd/tmpfiles/alpm hooks can create fragile upgrades.
- Missing idempotency checks in `post_upgrade` or removal hooks can cause repeated side effects.

## Study Notes
- Keep scriptlets minimal and deterministic.
- Verify argument handling (`$1`, `$2`) when writing version-gated migrations.
- Treat this file as optional; many packages should omit `install=` entirely.
