# Research: sources/arch-packaging/archinstall/.github/workflows/iso-build.yaml

## Purpose
Builds an Arch Linux live ISO embedding current repository state and uploads the resulting ISO artifact.

## Important Symbols / Config
- Workflow name: `Build Arch ISO with ArchInstall Commit`.
- Triggers:
  - Pushes to `master` and `main`.
  - PRs excluding docs/metadata-only patterns.
  - Release creation (`types: created`).
- Job `build`:
  - Privileged Arch container.
  - Debug context steps (`pwd`, `find .`, `cat /etc/os-release`).
  - Keyring init + refresh.
  - Executes `./build_iso.sh`.
  - Uploads `/tmp/archlive/out/*.iso` as artifact `Arch Live ISO` via pinned upload action.

## Dependencies
- Executable `build_iso.sh` script and its internal dependencies.
- Privileged container capabilities needed by ISO tooling.
- Artifact path contract `/tmp/archlive/out/*.iso`.

## Integration Role
Produces distributable installation/testing media aligned with code changes and release events.

## Risks
- Build may be heavy/slow and sensitive to host/container privilege constraints.
- If script output path changes, artifact upload silently fails or misses files.
- Broad `find .` output can leak unnecessary context into logs.

## Study Notes
- Trigger filters avoid expensive ISO rebuilds for docs-only changes.
