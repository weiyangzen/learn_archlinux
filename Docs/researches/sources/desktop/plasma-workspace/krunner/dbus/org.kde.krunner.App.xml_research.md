# Research: sources/desktop/plasma-workspace/krunner/dbus/org.kde.krunner.App.xml

Source group: `group-012632-a27cff18dfea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/krunner/dbus/org.kde.krunner.App.xml`

### Purpose
Defines the D-Bus introspection contract for KRunner’s app-facing interface `org.kde.krunner.App`. It exposes methods for showing/hiding KRunner UI and triggering searches, including runner-scoped queries.

### Important Symbols / Configuration
- Interface: `org.kde.krunner.App`
- Methods:
  - `display()`: show KRunner.
  - `toggleDisplay()`: toggle visibility.
  - `displaySingleRunner(runnerName: s)`: open focused on a specific runner/plugin.
  - `displayWithClipboardContents()`: open prefilled from clipboard contents.
  - `query(term: s)`: run a global query.
  - `querySingleRunner(runnerName: s, term: s)`: run query constrained to one runner.
- All methods are fire-and-forget style here (no return args declared).

### Dependencies
- D-Bus introspection DTD (`freedesktop` standard).
- Runtime dependency on a service implementing `org.kde.krunner.App` (likely KRunner process in Plasma workspace).
- Implicit dependency on runner naming conventions for `runnerName`.

### Integration Role
Acts as the IPC API boundary for external callers (scripts, shortcuts, desktop components) to control KRunner behavior and dispatch queries. This file is likely used for:
- Interface documentation,
- Stub/proxy generation in build tooling,
- Consistent ABI contract between clients and KRunner service.

### Risks / Constraints
- No explicit error/return contract in XML: clients must rely on D-Bus call success/failure only.
- `runnerName` is stringly-typed; invalid names may fail silently or produce inconsistent UX depending on implementation.
- Interface evolution risk: changing method names/signatures would break existing automation clients.
- Clipboard-based display can surface sensitive data if triggered unexpectedly.

### Study Notes
- Cross-check implementation handlers for each method in KRunner source to confirm side effects and error behavior.
- Locate service name/object path definitions to complete client-call examples.
- Verify whether any methods are deprecated/replaced in newer Plasma versions.
- Document canonical runner IDs expected by `displaySingleRunner` / `querySingleRunner` for reliable automation.

