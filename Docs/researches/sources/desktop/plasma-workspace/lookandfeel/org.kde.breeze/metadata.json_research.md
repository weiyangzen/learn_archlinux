# Research: sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/metadata.json

Source group: `group-012674-e11d03bd0d02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/Messages.sh`

**Purpose**
- Translation extraction helper script for this Look-and-Feel package.
- Generates a `.pot` catalog from QML sources.

**Important symbols / configuration**
- `#!/usr/bin/env bash`: executed as Bash.
- `$XGETTEXT`: external gettext extractor command provided by build/localization tooling.
- ``find . -name \*.qml``: discovers translatable QML files recursively.
- `-o $podir/plasma_lookandfeel_org.kde.lookandfeel.pot`: output POT path/name, controlled by `podir`.

**Dependencies**
- Runtime tools: `bash`, `find`, `xgettext` (via `$XGETTEXT`).
- Environment variables must be set correctly (`XGETTEXT`, `podir`) by the surrounding build/l10n system.

**Integration role**
- Fits into KDE localization workflow; likely invoked by translation/update targets to keep message catalogs synchronized with QML UI text.

**Risks**
- If `XGETTEXT`/`podir` is unset, script fails or writes to wrong location.
- Backtick command substitution is legacy style; harder to read/quote safely than `$(...)`.
- Only `.qml` files are scanned; strings in other file types are excluded by design.

**Study notes**
- Verify where this script is called (CMake/l10n tooling) to confirm env contract.
- Compare with sibling `Messages.sh` files to validate expected POT naming conventions.

---

### FILE: `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/metadata.json`

**Purpose**
- KPackage metadata manifest for the Breeze desktop Look-and-Feel package.
- Declares plugin identity, localization-visible strings, discoverability keywords, and API compatibility.

**Important symbols / configuration**
- `KPackageStructure: "Plasma/LookAndFeel"`: binds package type to Plasma Look-and-Feel.
- `KPlugin.Id: "org.kde.breeze.desktop"`: canonical plugin/package ID.
- `KPlugin.Name`, `Description`, `Authors`, `License`, `Website`: user-facing and legal metadata.
- Large set of locale-qualified keys (`Name[xx]`, `Description[xx]`, `Keywords[xx]`) for i18n.
- `Keywords`: searchable terms for settings/discovery.
- `X-Plasma-APIVersion: "2"`: compatibility contract with Plasma API version.

**Dependencies**
- Consumed by KDE Plasma/KPackage plugin infrastructure.
- Depends on correct JSON schema/field expectations used by Plasma settings and package loaders.
- Localization ecosystem depends on these translatable metadata fields being consistent.

**Integration role**
- Primary registration point so Plasma can list/select Breeze look-and-feel and present localized metadata in UI.
- Supports search in configuration tools via localized `Keywords`.

**Risks**
- ID/API-version mismatches can prevent loading or visibility.
- Inconsistent or malformed localization entries can degrade search/discoverability or UI quality.
- Metadata drift (license, URLs, naming) can create packaging/compliance confusion.

**Study notes**
- Cross-check `Id` against installation path/package naming to ensure consistent resolution.
- Confirm how `X-Plasma-APIVersion` maps to current Plasma runtime expectations in this repo branch.
- For research continuity: track whether translations here are manually maintained vs extracted/merged by tooling.

