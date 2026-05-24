# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/FEATURE207976-dark-wallpaper/metadata.desktop

Source group: `group-013190-0d001b3f3ba1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/FEATURE207976-dark-wallpaper/metadata.desktop`

### Purpose
Legacy `.desktop` plugin metadata fixture for a **dark wallpaper** test case (`FEATURE207976`) in Plasma wallpaper autotests.

### Important Symbols / Configuration
- `[Desktop Entry]`: required section header.
- `Name=Dark Wallpaper (For test purpose, don't translate!)`: explicit non-translatable test string.
- `X-KDE-PluginInfo-Name=F36`: plugin ID-like key used by older KDE metadata conventions.
- Author/contact/license keys:
  - `X-KDE-PluginInfo-Author=Fedora KDE-SIG`
  - `X-KDE-PluginInfo-Email=kde@lists.fedoraproject.org`
  - `X-KDE-PluginInfo-License=CC-BY-SA`

### Dependencies
- Consumers that parse KDE `.desktop` plugin metadata (`X-KDE-PluginInfo-*` fields).
- Test harness expecting this file under the specific fixture path.

### Integration Role
Serves as part of test data validating wallpaper plugin metadata handling, likely alongside JSON metadata to ensure compatibility/mapping behavior.

### Risks
- Drift between `.desktop` and `metadata.json` values can cause inconsistent test results.
- Accidental translation/localization of `Name` would break intent of this fixture.
- Reusing short ID (`F36`) outside fixture context could collide semantically in broader datasets.

### Study Notes
- This file mirrors key identity fields found in `metadata.json`; compare field mapping (`X-KDE-PluginInfo-Name` ↔ `KPlugin.Id`).
- Location under `autotests/testdata/default` indicates fixture, not production package metadata.

---

## FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/FEATURE207976-dark-wallpaper/metadata.json`

### Purpose
Modern KPlugin JSON metadata fixture for the same dark-wallpaper test scenario (`FEATURE207976`).

### Important Symbols / Configuration
- Root object: `"KPlugin"`.
- Core fields:
  - `"Id": "F36"`
  - `"Name": "Dark Wallpaper (For test purpose, don't translate!)"`
  - `"License": "CC-BY-SA"`
- Author list:
  - `"Authors"[0].Name = "Fedora KDE-SIG"`
  - `"Authors"[0].Email = "kde@lists.fedoraproject.org"`

### Dependencies
- KPlugin JSON metadata readers in Plasma/KF stack.
- Autotest logic that loads/parses `metadata.json` from this fixture directory.

### Integration Role
Companion metadata source to `.desktop` fixture, supporting tests around plugin discovery/metadata interpretation in current JSON-based format.

### Risks
- Field mismatch vs `metadata.desktop` can invalidate compatibility assumptions.
- Any future schema expectation changes (e.g., required keys) could break fixture usefulness.
- Non-translatable name text must remain exact for deterministic assertions.

### Study Notes
- This fixture appears intentionally minimal: identity, authorship, license only.
- Useful for studying migration parity between legacy `.desktop` metadata and JSON `KPlugin` metadata in Plasma tests.

