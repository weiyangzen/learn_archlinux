# Research: sources/desktop/plasma-workspace/applets/systemtray/autotests/data/devicenotifier/metadata.json

Source group: `group-012481-efc0938a3820`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/systemtray/autotests/data/devicenotifier/metadata.json`

**Purpose**
- Test fixture plugin metadata for a Plasma applet (`Device Notifier`) used by system tray autotests.
- Simulates a removable-device notifier plugin registration in a controlled test data path.

**Important Symbols / Configuration**
- `KPlugin.Id`: `org.kde.plasma.devicenotifier.test`  
  - Distinct test plugin ID (separate from production plugin IDs).
- `KPackageStructure`: `Plasma/Applet`  
  - Declares this package as a Plasma applet.
- `X-Plasma-Provides`: `org.kde.plasma.removabledevices`  
  - Capability contract likely consumed by tray/container logic to locate device-related providers.
- `X-Plasma-NotificationAreaCategory`: `Hardware`  
  - Classifies placement/grouping in notification area logic.
- `X-Plasma-API-Minimum-Version`: `6.0`  
  - Requires Plasma API v6+ for compatibility checks.
- `KPlugin.EnabledByDefault`: `true`  
  - Indicates default activation behavior in discovery/loading paths.
- Localized fields (`Description[pl]`, `Name[pl]`) validate i18n metadata handling in tests.

**Dependencies**
- KDE plugin metadata loader (`KPlugin` semantics).
- Plasma package/appet infrastructure expecting `Plasma/Applet` structure.
- System tray / notification area code paths that filter by `X-Plasma-*` keys.

**Integration Role**
- Acts as declarative input for autotests under `systemtray/autotests/data/...`.
- Enables tests to verify plugin discovery, categorization, capability matching, API-version gating, and default-enabled behavior without requiring real hardware events.

**Risks / Fragility**
- Metadata drift vs real production plugin schema can make tests pass while runtime behavior diverges.
- Hardcoded `X-Plasma-API-Minimum-Version: 6.0` may become stale across framework transitions.
- Combined author names in one `Name` field may not reflect typical author-entry formatting; could hide parser edge cases if tests assume ideal shape.
- Localization coverage is minimal (only `pl`), so broader locale handling is not exercised by this fixture alone.

**Study Notes**
- Compare this fixture with production `devicenotifier` metadata to identify intentional test simplifications.
- Trace where `X-Plasma-Provides` is consumed in system tray code to confirm exact lookup behavior.
- Check autotest assertions around category (`Hardware`) and enabled-by-default semantics to understand what behavior is actually enforced.

