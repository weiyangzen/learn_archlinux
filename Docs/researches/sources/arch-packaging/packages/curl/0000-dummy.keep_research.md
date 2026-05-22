# Research: sources/arch-packaging/packages/curl/0000-dummy.keep

## Purpose
Placeholder file retained for licensing/compliance annotation coverage.

## Important Symbols / Config
- Single comment: `Keep this file to have licensing in place!`.
- Referenced in `REUSE.toml` with SPDX attribution to curl contributors under MIT.

## Dependencies
- Depends on REUSE compliance tooling that expects a concrete file path to annotate.

## Integration Role
Provides a minimal tracked artifact to carry explicit licensing metadata for package context where generated/empty paths may otherwise be untracked.

## Risks
- Easy to delete as “unused,” which would break compliance expectations.
- Meaning is externalized; without `REUSE.toml`, intent is ambiguous.

## Study Notes
- Operational/compliance helper, not used by build functions directly.
- Very small but intentionally preserved file.
