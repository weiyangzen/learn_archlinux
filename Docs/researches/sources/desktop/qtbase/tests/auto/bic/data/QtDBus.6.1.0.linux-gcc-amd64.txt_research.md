# Research: sources/desktop/qtbase/tests/auto/bic/data/QtDBus.6.1.0.linux-gcc-amd64.txt

Source group: `group-014886-daa3c4bb56e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/bic/data/QtDBus.6.1.0.linux-gcc-amd64.txt`

### Purpose
ABI baseline snapshot for QtDBus (`6.1.0`, `linux`, `gcc`, `amd64`) used by Qt’s BIC auto-tests.  
It records class layout and virtual dispatch metadata so later builds can be checked for binary-compatibility regressions.

### Important symbols / configuration
- Configuration is encoded in filename: Qt module/version + target OS + compiler + architecture.
- Data includes:
  - `Class ... size=... align=...` records (layout contract).
  - Inheritance trees, including base offsets and primary base selection.
  - `Vtable for ...` / `VTT for ...` entries (virtual ABI contract).
- Key QtDBus-facing types visible in this chunk:
  - `QDBusAbstractAdaptor`, `QDBusAbstractInterfaceBase`, `QDBusAbstractInterface`, `QDBusInterface`
  - `QDBusConnection`, `QDBusConnectionInterface`
  - `QDBusMessage`, `QDBusError`, `QDBusArgument`
  - `QDBusPendingCall`, `QDBusPendingReplyBase`, `QDBusPendingCallWatcher`
  - `QDBusServer`, `QDBusServiceWatcher`, `QDBusVirtualObject`, `QDBusMetaType`, `QDBusUnixFileDescriptor`
- Also includes many dependent ABI surfaces from `QtCore` and `libstdc++` (e.g., `QObject`, model classes, exceptions, threading primitives), which influence exported layout signatures.

### Dependencies
- Strongly tied to:
  - QtCore object model (`QObject`, metaobject/vtable shape).
  - Toolchain ABI (GCC + libstdc++).
  - Platform ABI (LP64 Linux AMD64 alignment/size rules).
- QtDBus classes inherit/compose QtCore classes, so QtCore ABI changes cascade into this baseline.

### Integration role
- Serves as golden reference in `tests/auto/bic` for automated diffing against newly generated dumps.
- Helps gate changes that would break binary compatibility for consumers of QtDBus shared libraries/plugins.

### Risks
- High sensitivity to environment drift:
  - Compiler/libstdc++ version changes can alter dump content without intentional Qt API changes.
  - Architecture/OS mismatch invalidates comparisons.
- ABI-break hotspots:
  - Changing virtual method order/signatures.
  - Changing class size/alignment/base order.
  - Modifying multiple-inheritance composition (notably `QDBusPendingCallWatcher` with `QDBusPendingCall` subobject offset).
- Noise risk from non-Qt symbols (stdlib/internal types) if baseline generation is not strictly normalized.

### Study notes
- For compatibility review, prioritize:
  - QtDBus exported classes’ `size/align`, base graph, and vtable slot order.
  - QObject-derived classes’ `metaObject/qt_metacast/qt_metacall` slot stability.
  - Abstract interfaces (`__cxa_pure_virtual` slots) and whether new virtuals are appended vs inserted.
- Use this file as a structural ABI contract, not as semantic behavior documentation.

