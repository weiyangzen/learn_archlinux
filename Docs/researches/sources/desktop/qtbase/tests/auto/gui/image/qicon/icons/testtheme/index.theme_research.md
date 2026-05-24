# Research: sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/testtheme/index.theme

Source group: `group-016128-2299526c9959`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/testtheme/index.theme`

### Purpose
Defines a synthetic icon theme (`Test`) used by Qt `QIcon`/theme-resolution tests. It provides broad coverage across many sizes, contexts, and scalable/fixed directory types so tests can validate lookup, fallback, and size matching behavior.

### Important symbols and configuration
- `[Icon Theme]` root metadata:
  - `_Name`, `_Comment`: localized-display keys (underscore form).
  - `Inherits=themeparent`: explicit parent-theme fallback chain for missing icons.
  - `Example=x-directory-normal`: sample icon name.
- KDE-specific extension keys:
  - `DisplayDepth`, `LinkOverlay`, `LockOverlay`, `ZipOverlay`.
  - Size presets like `DesktopDefault`, `ToolbarDefault`, `PanelDefault` and corresponding `*Sizes`.
- `Directories=` lists all registered subdirs used by lookup logic (fixed pixel grids + `scalable/*`).
- Per-directory sections:
  - Fixed dirs: `Type=Fixed`, `Size=<N>`, `Context=<...>`.
  - Scalable dirs: `Type=Scalable`, with `MinSize`/`MaxSize` bounds and nominal `Size=48`.
- Context coverage includes `Actions`, `Applications`, `Categories`, `Devices`, `Emblems`, `Emotes`, `MimeTypes`, `Places`, `Status`.

### Dependencies
- Consumed by Qt icon-theme parsing/lookup code in `qtbase` tests.
- Depends on matching on-disk folder structure and icon assets under the listed directories.
- Semantics align with freedesktop icon theme spec, with optional KDE extensions included.

### Integration role
Acts as fixture data for automated tests under `tests/auto/gui/image/qicon`, enabling deterministic checks for:
- exact-size directory selection,
- scalable fallback behavior,
- inherited-theme resolution (`themeparent`),
- context/path parsing robustness across many directory entries.

### Risks and edge cases
- `Inherits=themeparent` requires that parent fixture exists and is discoverable; otherwise fallback tests may fail or change meaning.
- One key uses `Minsize=32` (lowercase `s`) in `[scalable/emotes]`, unlike `MinSize` elsewhere; parser case-sensitivity determines whether this is a deliberate robustness test or a latent typo.
- Large `Directories` list is easy to drift from actual filesystem contents, causing false negatives in lookup tests.
- KDE-specific keys may be ignored by non-KDE parsers; tests must avoid assuming cross-implementation behavior for those fields.

### Study notes
- This file is primarily a coverage matrix, not product configuration.
- Read alongside test code that asserts chosen icon paths/sizes to see which fields are behaviorally significant vs incidental.
- The mixed fixed+scalable definitions and inheritance hint that tests likely exercise priority ordering rules (best match, then parent theme).

