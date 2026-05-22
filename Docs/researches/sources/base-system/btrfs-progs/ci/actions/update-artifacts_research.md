## File
`sources/base-system/btrfs-progs/ci/actions/update-artifacts`

## Purpose
Uploads static binary artifacts from the latest `Static binaries` workflow run on `master` to a specified GitHub release tag in `kdave/btrfs-progs`.

## Important Symbols / Config
- Required argument: `tag="$1"`.
- `repo="kdave/btrfs-progs"`
- Latest run lookup:
  - `gh run list --limit 1 --workflow 'Static binaries' --branch 'master' --json databaseId`
- Asset groups processed sequentially:
  - x86 binaries: `btrfs.box.static`, `btrfs.static`
  - x86 checksums: `.sha256` files
  - arm binaries/checksums with compatibility `mv ... || true` rename attempts
- Upload command: `gh release -R "$repo" upload "$tag" "$asset"`

## Dependencies
- `gh` with release subcommand/extension support and sufficient permissions.
- `jq`, `chmod`, `mv`, `rm`.
- Network/auth to download run artifacts and upload release assets.

## Integration Role
Bridge between CI-produced static artifacts and release distribution; operational release-maintenance tool.

## Risks
- TODO left unresolved: tag existence is not validated before upload attempts.
- Assumes artifact names and run branch/workflow conventions remain stable.
- Existing release assets with same names may trigger upload conflicts.
- Rename logic with `|| true` can mask mismatch issues.

## Study Notes
- Tightly coupled to artifact naming conventions from static-binary workflow.
- Explicit cleanup (`rm`) keeps workspace tidy after each upload step.
