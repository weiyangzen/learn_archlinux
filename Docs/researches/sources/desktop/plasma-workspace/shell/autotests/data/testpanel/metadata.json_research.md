# Research: sources/desktop/plasma-workspace/shell/autotests/data/testpanel/metadata.json

Source group: `group-013137-b236bc9cdd01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/shell/autotests/data/testpanel/metadata.json`

**Purpose**
Defines package metadata for a Plasma test containment used in autotests, specifically a panel-type applet/containment (`Test Panel`) that should not appear in normal user-facing UI.

**Important Symbols / Configuration**
- `KPackageStructure: "Plasma/Applet"`: Declares this as a Plasma applet package format.
- `KPlugin.Id: "org.kde.plasma.testpanel"`: Unique plugin identifier used for lookup/loading in tests.
- `KPlugin.Name: "Test Panel"` + author/license metadata: Standard plugin descriptor fields.
- `NoDisplay: true`: Hides it from normal selection UIs; signals test/internal usage.
- `X-Plasma-API-Minimum-Version: "6.0"`: Requires Plasma 6 API compatibility.
- `X-Plasma-ContainmentType: "Panel"`: Marks containment semantics as panel rather than desktop/etc.

**Dependencies**
- KDE Plasma plugin infrastructure (`KPackage`, `KPlugin` metadata parsing).
- Plasma 6 runtime/API due to minimum version gate.

**Integration Role**
Sits in `shell/autotests/data/...`, so it is fixture data for automated tests validating panel containment/plugin loading behavior and related shell logic.

**Risks / Fragility**
- API/version drift: if test runtime is below Plasma 6, fixture becomes invalid.
- ID collisions (`org.kde.plasma.testpanel`) would break deterministic plugin resolution.
- Metadata schema/key changes in Plasma/KPackage can silently invalidate tests if not updated.

**Study Notes**
- Treat this as declarative test fixture, not production feature config.
- To understand behavior fully, pair with test code that loads this package and asserts containment type/visibility handling.
- `NoDisplay` + panel containment is likely intentional to test internal loading without exposing UI entries.

