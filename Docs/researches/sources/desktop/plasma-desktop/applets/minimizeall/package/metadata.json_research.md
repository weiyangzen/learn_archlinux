# Research: sources/desktop/plasma-desktop/applets/minimizeall/package/metadata.json

Source group: `group-011754-3b9b8ce3672b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/applets/minimizeall/package/metadata.json`

**Purpose**
- Declares the Plasma applet package metadata for the “Minimize All Windows” widget (`org.kde.plasma.minimizeall`).
- Defines this applet as a window-management utility that “shows desktop” by minimizing all windows.

**Important Symbols / Configuration**
- `KPackageStructure: "Plasma/Applet"`: marks this as a Plasma applet package.
- `KPlugin.Id: "org.kde.plasma.minimizeall"`: stable plugin identity used by Plasma.
- `KPlugin.Name` / `Description`: user-facing strings with extensive i18n translations.
- `EnabledByDefault: true`: applet is available by default in relevant Plasma contexts.
- `Category: "Windows and Tasks"` and `Icon: "user-desktop"`: UI categorization/presentation.
- `X-Plasma-API-Minimum-Version: "6.0"`: requires Plasma 6+ API compatibility.
- `X-Plasma-Provides: ["org.kde.plasma.windowmanagement"]`: capability contract for window management.
- `X-Plasma-RootPath: "org.kde.plasma.showdesktop"`: runtime root path for applet resources/implementation.
- `BugReportUrl`, `Website`, `License`, `Authors`: governance/support/licensing metadata.

**Dependencies**
- Depends on KDE Plasma plugin loading and metadata conventions (`KPackage`, `KPlugin` schema).
- Depends on Plasma 6 API due to minimum version gate.
- Implicitly depends on window-management interfaces because it advertises `org.kde.plasma.windowmanagement`.

**Integration Role**
- Serves as the manifest that enables discovery, loading, categorization, localization, and compatibility gating of the applet.
- Connects UI shell behavior (show desktop/minimize-all action) to Plasma’s plugin ecosystem through ID, provided capability, and root path mapping.

**Risks**
- `X-Plasma-RootPath` differs from plugin ID namespace (`showdesktop` vs `minimizeall`), which is likely intentional but can confuse maintainers if implementation paths are reorganized.
- Any mismatch between declared `X-Plasma-Provides` and actual behavior could break integrations expecting window-management capability.
- Large translation surface increases maintenance burden; stale/missing localized strings can degrade UX quality.

**Study Notes**
- Verify where `org.kde.plasma.showdesktop` is implemented to understand runtime behavior and action wiring.
- Cross-check other Plasma applet metadata files for the same capability to understand shared contracts and compatibility patterns.
- Confirm how Plasma 6 enforces `X-Plasma-API-Minimum-Version` during applet loading and fallback behavior.

