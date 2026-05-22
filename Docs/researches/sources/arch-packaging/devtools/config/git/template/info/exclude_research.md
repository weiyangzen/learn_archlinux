# Research: `sources/arch-packaging/devtools/config/git/template/info/exclude`

## Purpose
This file is a Git template `info/exclude` pattern list used by Arch `devtools` packaging workflows. It defines repository-local ignore rules that apply without requiring entries in `.gitignore`.

## Important Symbols / Config
- `/pkg`, `/src`: Ignore standard build output directories at repository root.
- `/*/` with exceptions `!/keys/` and `!/LICENSES/`: Ignore top-level directories by default, but keep signing keys and license metadata tracked.
- Archive and artifact patterns at root (`/*.tar.*`, `/*.zst`, `/*.whl`, `/*.deb`, `/*.iso`, etc.): prevent accidental commits of generated packages and release artifacts.
- Signature/checksum files (`/*.asc`, `/*.sig`, `/*.SHA256SUMS`, `/*.sha256`): treat generated verification outputs as untracked by default.

## Dependencies
- Consumed by Git itself via the repository template mechanism (`.git/info/exclude` semantics).
- Operationally coupled to Arch package build tools that emit outputs in `/pkg` and `/src`.

## Integration Role
- Acts as local hygiene guardrails for packagers and CI workers using this template.
- Complements shared ignore policy by keeping environment- and workflow-specific artifacts out of version control.

## Risks
- Broad `/*/` ignore can hide new top-level directories unless explicitly un-ignored.
- If project layout changes (new required top-level directories), contributors may think files are missing because Git silently ignores them.
- Root-anchored patterns only: generated artifacts in nested paths are not covered unless separately ignored.

## Study Notes
- The file is short (213 bytes), ASCII text, and intentionally conservative for packaging repos.
- Exception rules (`!/keys/`, `!/LICENSES/`) suggest these directories are expected to exist at top level and are intentionally trackable.
