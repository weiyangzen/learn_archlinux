# Research: sources/desktop/plasma-workspace/applets/systemtray/autotests/data/mediacontroller/metadata.json

Source group: `group-012482-a3553936b790`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/applets/systemtray/autotests/data/mediacontroller/metadata.json`

### Purpose
Test fixture plugin metadata for a Plasma System Tray media controller applet (`org.kde.plasma.mediacontroller.test`) used in autotests. It describes how Plasma should identify, categorize, and activate the applet in a controlled test context.

### Important Symbols / Configuration
- `KPlugin` block:
- `Id`: `org.kde.plasma.mediacontroller.test` (test plugin identity).
- `Name` / `Description` (+ `pl` translations): user-facing labels.
- `Category`: `Multimedia`.
- `EnabledByDefault`: `true`.
- `Icon`: `applications-multimedia`.
- `License`: `GPL-2.0+`.
- `Website`, `Authors`: metadata for attribution/docs.
- Plasma-specific keys:
- `X-Plasma-DBusActivationService`: `org.mpris.MediaPlayer2.*` (wildcard MPRIS service matching for activation).
- `X-Plasma-NotificationAreaCategory`: `ApplicationStatus` (System Tray grouping/category behavior).
- `X-Plasma-Provides`: `org.kde.plasma.multimediacontrols` (capability/interface contract).
- `X-Plasma-API-Minimum-Version`: `6.0` (targets Plasma 6 API baseline).
- `KPackageStructure`: `Plasma/Applet` (package type contract).

### Dependencies
- Plasma plugin metadata loader (`KPlugin`/KPackage handling).
- Plasma System Tray applet infrastructure.
- D-Bus MPRIS namespace (`org.mpris.MediaPlayer2.*`) for media player discovery/activation semantics.
- Plasma 6 API compatibility due to minimum version gate.

### Integration Role
Acts as declarative wiring between test applet package and Plasma runtime expectations:
- Identifies the applet as multimedia controls.
- Declares tray category and provided feature.
- Enables D-Bus-driven activation rules for media player services.
- Ensures tests emulate real metadata-driven plugin registration paths.

### Risks / Fragility
- `X-Plasma-API-Minimum-Version: 6.0` can break tests on older runtime assumptions.
- Wildcard D-Bus activation pattern may match broad services; tests relying on strict service selection may be sensitive.
- Metadata drift from production plugin keys/values can produce false confidence in autotests.
- Localization fields are partial (`pl` only shown), so tests should not over-assume translation coverage.

### Study Notes
- Compare this fixture against the non-test media controller metadata to detect intentional vs accidental divergence.
- Validate which autotests consume `X-Plasma-Provides` and `X-Plasma-DBusActivationService`, since these keys likely drive discovery and activation behavior under test.
- Treat this file as declarative contract data; behavior is primarily determined by Plasma loaders/parsers consuming these fields.

