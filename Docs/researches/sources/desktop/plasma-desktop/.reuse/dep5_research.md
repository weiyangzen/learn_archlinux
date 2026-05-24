# Research: sources/desktop/plasma-desktop/.reuse/dep5

Source group: `group-011728-1e4026006ddb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/.reuse/dep5`

### Purpose
This is a DEP5-format copyright/license metadata file used by REUSE tooling.  
It declares upstream project identity and maps specific file globs/paths to their copyright and license.

### Important Symbols / Configuration
- `Format`: points to Debian copyright format 1.0 spec.
- `Upstream-Name`: `plasma-desktop`
- `Upstream-Contact`: `KDE <community@kde.org>`
- `Source`: upstream repo URL.
- File-specific licensing blocks:
  - `Files: emojier/data/*.dict`  
    - `Copyright: Unicode, Inc.`
    - `License: Unicode-DFS-2016`
  - `Files: kcms/runners/plugininstaller/autotests`  
    - `Copyright: Alexander Lohnau`
    - `License: CC0-1.0`

### Dependencies
- Depends on REUSE/DEP5-compatible compliance tooling to interpret this metadata.
- License IDs must match SPDX/recognized identifiers expected by compliance pipelines.

### Integration Role
- Repository-level compliance artifact for license auditing and distribution packaging.
- Complements per-file license headers by documenting exceptions/special cases for selected paths.

### Risks
- Path drift risk: if files move/rename, mappings may become stale and compliance checks can fail or misreport.
- Scope precision risk: `autotests` entry is a directory path without wildcard; tool behavior depends on parser/path matching rules.
- Missing coverage risk: only two path groups are declared here; other files require separate metadata/headers elsewhere.

### Study Notes
- Verify whether this file is additive to other REUSE metadata in the repo (`LICENSES/`, file headers, other `.reuse/dep5` files).
- Confirm how the project’s CI/license checker resolves directory-only `Files:` entries versus globbed entries.
- If updating, preserve SPDX-consistent license identifiers and exact path patterns.

