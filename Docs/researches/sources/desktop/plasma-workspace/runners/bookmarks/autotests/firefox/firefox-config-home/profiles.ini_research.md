# Research: sources/desktop/plasma-workspace/runners/bookmarks/autotests/firefox/firefox-config-home/profiles.ini

Source group: `group-013115-7631414de84a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/runners/bookmarks/autotests/firefox/firefox-config-home/profiles.ini`

### Purpose
Test fixture `profiles.ini` for Firefox profile discovery in KDE Plasma bookmarks runner autotests. It defines a deterministic “installed + locked default profile” setup so tests can resolve the expected profile directory.

### Important symbols / configuration
- `[Install4F96D1932A9F858E]`
  - `Default=atnsd8ae.testmekde`: selected default profile directory key for this install ID.
  - `Locked=1`: indicates profile selection is locked to install mapping.
- `[Profile1]`
  - `Name=testmekde`: human-readable profile name.
  - `IsRelative=1`: `Path` is relative to Firefox config home.
  - `Path=atnsd8ae.testmekde`: on-disk profile folder used by tests.
- `[General]`
  - `StartWithLastProfile=1`: Firefox behavior flag; included for realistic config shape.
  - `Version=2`: `profiles.ini` format version.

### Dependencies
- Consumed by test code that parses Firefox `profiles.ini` semantics.
- Depends on matching fixture directory layout (the `atnsd8ae.testmekde` path must exist where tests expect it).

### Integration role
Acts as the root input for the Firefox bookmarks runner test path under `autotests/firefox/...`, driving which profile’s bookmarks DB/data gets read during test execution.

### Risks
- Parser fragility if tests assume exact section names/order rather than INI semantics.
- `Install*` section handling can differ across Firefox versions; tests may become stale if upstream behavior changes.
- Any mismatch between `Default` and actual fixture folder breaks test determinism.

### Study notes
- Verify whether production code prioritizes `Install* -> Default` over `ProfileN` scanning.
- Check companion fixture files in `atnsd8ae.testmekde` (likely bookmarks source) for end-to-end coverage.
- Good candidate for additional tests around missing `Install*`, `Locked=0`, or absolute `Path` (`IsRelative=0`).

