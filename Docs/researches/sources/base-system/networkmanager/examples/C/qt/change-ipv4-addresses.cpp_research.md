# Research: sources/base-system/networkmanager/examples/C/qt/change-ipv4-addresses.cpp

Source group: `group-003903-c8e9864c016c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/examples/C/qt/add-connection-wired.cpp`
- **Purpose:** Minimal Qt/DBus example that creates a new wired (`802-3-ethernet`) NetworkManager connection via `org.freedesktop.NetworkManager.Settings.AddConnection`.
- **Important symbols/config:**
  - `typedef QMap<QString, QMap<QString, QVariant>> Connection` as the DBus settings payload shape.
  - `qDBusRegisterMetaType<Connection>()` is required before sending the custom map type.
  - Uses `NM_DBUS_SERVICE`, `NM_DBUS_PATH_SETTINGS`, `NM_DBUS_INTERFACE_SETTINGS` from `nm-dbus-interface.h`.
  - Sets `connection.uuid`, `connection.id`, `connection.type`, and `ipv4.method=auto`.
- **Dependencies:** QtCore (`QUuid`, `QVariant`, `QMap`), QtDBus (`QDBusInterface`, `QDBusReply`), NetworkManager DBus interface header.
- **Integration role:** Demonstrates write-path into NM system settings store; useful as template for provisioning code.
- **Risks:** No validation of existing IDs/UUID conflicts, no authorization handling (PolicyKit), no explicit `ipv6` or other settings, limited error handling.
- **Study notes:** Good reference for DBus payload shape and method call pattern; note empty `connection["802-3-ethernet"];` creates the setting section.

### `sources/base-system/networkmanager/examples/C/qt/change-ipv4-addresses.cpp`
- **Purpose:** Finds an existing connection by UUID and updates it to manual IPv4 addressing with multiple addresses/gateways.
- **Important symbols/config:**
  - `getConnection(uuid, &connection)` calls `ListConnections` then per-path `GetSettings`.
  - Registers `Connection`, `QList<uint>`, `QList<QList<uint>>` meta-types for DBus marshalling.
  - Writes `connection["ipv4"]["method"] = "manual"` and `connection["ipv4"]["addresses"] = QVariant::fromValue(addresses)`.
  - Address tuples use `htonl(QHostAddress(...).toIPv4Address())` plus prefix and gateway.
- **Dependencies:** QtCore/QtDBus/QtNetwork, libc `arpa/inet.h`, NM DBus constants header.
- **Integration role:** Shows read-modify-write lifecycle against `org.freedesktop.NetworkManager.Settings.Connection.Update`.
- **Risks:** Uses legacy `ipv4.addresses` format (array-of-uint triplets) that can be version-sensitive; hardcoded addresses/prefixes; no check for preserving DNS/routes; allocates/deletes interface in loop (not RAII); minimal error checks on intermediate DBus replies.
- **Study notes:** Useful for understanding per-connection object-path workflow and endianness handling for IPv4 integers over DBus.

### `sources/base-system/networkmanager/examples/C/qt/list-connections.cpp`
- **Purpose:** Prints all known NetworkManager connection object paths via `ListConnections`.
- **Important symbols/config:** Calls `interface.call("ListConnections")` on settings object and iterates `QList<QDBusObjectPath>`.
- **Dependencies:** QtDBus + QtCore logging, NM DBus constants header.
- **Integration role:** Discovery utility; often first step before per-connection operations (`GetSettings`, `Update`, `Delete`).
- **Risks:** No handling for invalid DBus reply; outputs only object paths (not IDs/UUIDs), so not user-friendly alone.
- **Study notes:** Clean baseline for verifying DBus connectivity to NM on system bus.

### `sources/base-system/networkmanager/examples/C/qt/meson.build`
- **Purpose:** Build definition for Qt-based C examples, including one source needing `moc` generation.
- **Important symbols/config:**
  - `examples` list drives executable creation.
  - `moc` resolution tries `moc-qt4`, fallback `qt_core_dep.get_variable(pkgconfig: 'moc_location')`.
  - `custom_target` generates `monitor-nm-running.moc` from `monitor-nm-running.cpp`.
  - All executables link against `dbus_dep`, `qt_core_dep`, `qt_dbus_dep`, `qt_network_dep`.
- **Dependencies:** Meson, Qt toolchain (`moc`), project-provided deps/includes (`libnm_core_public_inc`).
- **Integration role:** Encodes reproducible build for sample programs inside the NetworkManager tree.
- **Risks:** `moc-qt4` fallback logic may be brittle on newer Qt packaging layouts; all examples depend on `qt_network_dep` even if not required.
- **Study notes:** Demonstrates handling Q_OBJECT-in-.cpp pattern by explicit `moc` custom target and `link_depends`.

### `sources/base-system/networkmanager/examples/C/qt/monitor-nm-running.cpp`
- **Purpose:** Event-loop watcher that reports when NM’s DBus well-known name is acquired/released.
- **Important symbols/config:**
  - `QDBusServiceWatcher(NM_DBUS_SERVICE, QDBusConnection::systemBus())`.
  - Slot handlers `serviceRegistered` / `serviceUnregistered` in `NMWatcher` (`Q_OBJECT` class).
  - Uses old SIGNAL/SLOT string-based connect syntax.
  - Includes generated `monitor-nm-running.moc`.
- **Dependencies:** QtCore app/event loop, QtDBus service watcher, C++ iostream.
- **Integration role:** Runtime observability sample for NM availability, useful in apps that must react to NM startup/shutdown.
- **Risks:** Uses manual `new/delete` for watcher; no initial state query (only change notifications); legacy connect syntax loses compile-time signal/slot checks.
- **Study notes:** Good reference for DBus name-owner monitoring pattern; requires proper moc generation/build wiring (see `meson.build`).

