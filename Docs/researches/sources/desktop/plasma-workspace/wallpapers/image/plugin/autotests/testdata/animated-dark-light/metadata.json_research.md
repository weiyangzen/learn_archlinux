# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/animated-dark-light/metadata.json

Source group: `group-013180-d69997e074d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/animated-dark-light/metadata.json`

### Purpose
This JSON is test fixture metadata for a Plasma wallpaper plugin entry used in `autotests` (`animated-dark-light` scenario). It defines a minimal `KPlugin` block that test code can parse and validate.

### Important symbols / configuration
- `KPlugin.Id`: `Next`
- `KPlugin.Name`: `Honeywave (For test purpose, don't translate!)`
- `KPlugin.License`: `CC-BY-SA-4.0`
- `KPlugin.Authors`: single author record with name/email (`Ken Vermette`)

### Dependencies
- Implicitly depends on KDE plugin metadata conventions (`KPlugin` schema expected by Plasma/KPackage/KPlugin loaders in tests).
- No runtime logic here; only data consumed by test code.

### Integration role
- Lives under `.../autotests/testdata/...`, so it is part of deterministic test input, not production behavior.
- Likely paired with image assets in the same testdata folder to verify handling of animated dark/light wallpapers and metadata parsing.

### Risks / gotchas
- Fixture string `"(For test purpose, don't translate!)"` suggests tests may assert exact text; localization or normalization changes could break tests.
- `Authors.Email` includes both name and email in one field (`"Ken Vermette <vermette@gmail.com>"`), which may be intentionally odd for parser robustness.
- Changing `Id`/`Name` can cause brittle test failures if expected values are hardcoded.

### Study notes
- Treat this file as contract data for tests: preserve key names/casing and exact values unless updating matching assertions.
- If investigating failures, compare this fixture with parser expectations for `KPlugin` metadata shape and author field handling.

