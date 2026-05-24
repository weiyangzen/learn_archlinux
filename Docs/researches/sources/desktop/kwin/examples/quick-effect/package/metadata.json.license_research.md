# Research: sources/desktop/kwin/examples/quick-effect/package/metadata.json.license

Source group: `group-010940-bbb0f0aca81d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/examples/quick-effect/package/metadata.json`

### Purpose
Plugin manifest for a KWin example effect package (“Quick Effect”). It declares how KWin should discover, categorize, identify, and load the effect, plus which API/runtime it targets.

### Important Symbols / Configuration
- `KPackageStructure: "KWin/Effect"`  
  Declares this package as a KWin effect package type.
- `KPlugin` block:
  - `Id: "quick-effect"`: stable plugin identifier used for lookup/enabling.
  - `Name`, `Description`, `Category`: user-facing metadata.
  - `EnabledByDefault: true`: effect auto-enabled when installed unless overridden.
  - `License: "MIT"`: code/plugin licensing metadata.
  - `Authors`: attribution info.
- `X-Plasma-API: "declarativescript"`  
  Indicates QML/Declarative scripted effect API, not a compiled C++ effect.
- `X-KDE-ConfigModule: "kcm_kwin4_genericscripted"`  
  Associates a generic KCM module for scripted effect configuration.
- `X-KDE-Ordering: 60`  
  Ordering hint among effects (load/display order semantics depend on KWin internals).

### Dependencies
- KWin effect plugin loader expecting `KWin/Effect` package structure.
- KDE Frameworks plugin metadata handling (`KPlugin` schema).
- Declarative/QML scripting runtime for `declarativescript` effects.
- Config module `kcm_kwin4_genericscripted` must exist in target environment for settings UI linkage.

### Integration Role
This file is the registration contract between the example effect package and KWin. Without it, KWin cannot correctly identify or present the effect, nor map it to the intended scripting API/config module.

### Risks / Gotchas
- `Id` collisions with other effects can cause ambiguous behavior.
- `EnabledByDefault: true` may be undesirable in production packaging/testing.
- Legacy-looking config module name (`kwin4`) may imply compatibility assumptions across KWin versions.
- Metadata drift (e.g., wrong API string) can silently break loading/discovery.

### Study Notes
- Compare this manifest against other modern KWin scripted effect examples to verify current key usage.
- Validate runtime behavior by checking KWin logs for plugin discovery and API mismatch warnings.
- Treat `Id`, API type, and package structure as the most critical fields for successful load.

---

## FILE: `sources/desktop/kwin/examples/quick-effect/package/metadata.json.license`

### Purpose
REUSE/SPDX sidecar license declaration for `metadata.json`.

### Important Symbols / Configuration
- `SPDX-License-Identifier: CC0-1.0`  
  States the metadata file itself is dedicated under CC0.
- `SPDX-FileCopyrightText: None`

### Dependencies
- REUSE/SPDX tooling in repo CI or compliance workflows that scans `*.license` sidecars.

### Integration Role
Provides machine-readable licensing for the JSON metadata file, separate from plugin runtime metadata (`KPlugin.License`), improving compliance automation.

### Risks / Gotchas
- Potential confusion: manifest says plugin license is MIT, sidecar says metadata file is CC0. This is usually valid (file-level vs project/component-level), but should be understood by maintainers.
- If REUSE policy expects non-`None` copyright text, this may trigger lint findings.

### Study Notes
- Distinguish runtime/plugin license fields from repository file-license annotations.
- Check project-wide REUSE conventions for whether `None` is accepted in similar sidecars.

