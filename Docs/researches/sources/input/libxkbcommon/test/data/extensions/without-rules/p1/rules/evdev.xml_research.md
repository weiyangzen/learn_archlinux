# Research: sources/input/libxkbcommon/test/data/extensions/without-rules/p1/rules/evdev.xml

Source group: `group-022768-14579828c6e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/test/data/extensions/without-rules/p1/rules/evdev.xml`

### Purpose
Test fixture XML for libxkbcommon’s config-registry parsing in an extension scenario (`without-rules/p1`). It defines a minimal `evdev.xml` layout registry entry and intentionally includes data that should be ignored when a versioned file is preferred.

### Important symbols / configuration
- XML declaration + doctype:
  - `<?xml version="1.0" encoding="UTF-8"?>`
  - `<!DOCTYPE xkbConfigRegistry SYSTEM "xkb.dtd">`
- Root:
  - `<xkbConfigRegistry version="1.1">`
- Layout structure:
  - `<layoutList><layout><configItem>`
  - `<name>a</name>`
  - `<description>🍍🍍🍍</description>` with inline comment:
    - “not used, since versioned file has priority”

### Dependencies
- Schema/DTD dependency on `xkb.dtd` (for validation/structure expectations).
- Consumed by libxkbcommon test logic that loads registry/rules data from test directories.

### Integration role
- Acts as a lower-priority baseline `evdev.xml` in test data.
- The comment indicates expected behavior: a corresponding versioned registry file should override this file’s description/content during tests.

### Risks / edge cases
- Uses non-ASCII emoji in `<description>`; useful for encoding/UTF-8 handling checks, but could expose parser or locale handling issues if assumptions are ASCII-only.
- If file-priority logic regresses, tests may accidentally use this entry and produce visible mismatch (emoji description showing up unexpectedly).

### Study notes
- This fixture is intentionally minimal: one layout (`a`) and one `configItem`.
- The key behavioral assertion is precedence, not semantic richness of layout metadata.
- Useful anchor when tracing tests around “versioned file priority” in registry/rules loading.

