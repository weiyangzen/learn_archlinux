# Research: sources/base-system/btrfs-progs/.github/workflows/extended-build.yml

## Purpose
Run pre-release build matrix checks for various configure combinations using a dedicated helper script.

## Important Symbols/Config
- Workflow name: `Extended build tests`.
- Trigger: `push` on `release-test`.
- Core step: `./tests/build-tests.sh --ccache`.
- Installs extra crypto backends (`libgcrypt`, `libsodium`, `libkcapi`, `openssl`) to broaden configure-option coverage.

## Dependencies
- Actions: `actions/checkout@v6`.
- APT packages: standard build deps + `attr`, `ccache`, and multiple crypto dev libs.
- Internal script dependency: `tests/build-tests.sh` encapsulates test permutations.

## Integration Role
Acts as a pre-release compatibility gate for compile-time option combinations not always exercised in normal devel CI.

## Risks
- Real test breadth is hidden in external script logic; workflow alone does not expose all permutations.
- Triggered only on `release-test`, so issues can remain latent during normal development.

## Study Notes
- Script-centric workflow is concise and maintainable if `build-tests.sh` is actively curated.
