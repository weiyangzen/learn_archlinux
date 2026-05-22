# Research: sources/arch-packaging/mkinitcpio/tools/dist.sh

## Purpose
`dist.sh` is a Meson-oriented helper script for release/distribution tasks in `mkinitcpio`. It multiplexes three subcommands: deriving a version from git tags, rewriting the dist project version, and generating man pages during dist prep.

## Important symbols and configuration
- Entrypoint dispatch: `case "$1" in ... esac`
- `get-version`:
  - Runs `git -C "$MESON_SOURCE_ROOT" describe --abbrev=7`
  - Post-processes with `sed 's/-/./g;s/^v//;'`
  - Effect: converts values like `v39-12-gabcdef0` to `39.12.gabcdef0`
- `dist-version`:
  - Invokes `$MESONREWRITE --sourcedir="$MESON_PROJECT_DIST_ROOT" kwargs set project / version "$2"`
  - Uses Meson rewrite tool to set project version in the dist tree
- `gen-doc`:
  - Prefers `asciidoctor -b manpage "${MESON_PROJECT_DIST_ROOT}/man/$2"`
  - Falls back to `a2x -f manpages "${MESON_PROJECT_DIST_ROOT}/man/$2"`
- Unknown subcommand exits non-zero (`exit 1`)

## Dependencies
- Runtime tools: `git`, `sed`
- Documentation generator: `asciidoctor` preferred, `a2x` fallback
- Meson environment variables expected from caller:
  - `MESON_SOURCE_ROOT`
  - `MESON_PROJECT_DIST_ROOT`
  - `MESONREWRITE`

## Integration role
This script acts as a lightweight glue layer between Meson dist hooks and project-specific release/doc conventions. It centralizes version normalization and manpage build behavior so packaging/release paths can call a single tool with predictable subcommands.

## Risks and edge cases
- `get-version` depends on git tag availability and format; repositories without matching tags or shallow metadata can fail.
- Version normalization is opinionated (`-` to `.`, drop leading `v`) and may diverge from other tooling expectations.
- `gen-doc` assumes either `asciidoctor` or `a2x` exists; if both are missing, command fails.
- `dist-version` relies on caller-provided `$MESONREWRITE`; bad env setup causes hard failure.

## Study notes
- The script is intentionally minimal and defers most policy to Meson and upstream tooling.
- Behavior implies it is meant for controlled CI/release environments where required env vars are pre-populated.
