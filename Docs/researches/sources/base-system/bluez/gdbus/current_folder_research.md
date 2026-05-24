# Folder Research: sources/base-system/bluez/gdbus

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/gdbus/client.c`

- Status: `OK`
- Provides high-level client-side object/proxy abstraction over D-Bus services, including ObjectManager discovery, property cache management, and typed method/property helper calls.
- - Timeout constant:

### `sources/base-system/bluez/gdbus/gdbus.h`

- Status: `OK`
- Primary public API contract for BlueZ's internal GDBus helper layer. It defines the service-side registration API, client/proxy API, watch API, security hooks, and utility helpers for creating/sending D-Bus messages.
- - Core table types:

### `sources/base-system/bluez/gdbus/mainloop.c`

- Status: `OK`
- Bridges low-level libdbus watch/timeout/dispatch primitives into GLib mainloop sources, and provides connection setup helpers for shared/private buses.
- - Internal structs:

### `sources/base-system/bluez/gdbus/object.c`

- Status: `OK`
- Implements service-side object path registration, method dispatch, introspection XML generation, Properties interface handling, ObjectManager support, signal emission validation, and security gate integration.
- - Core state:

### `sources/base-system/bluez/gdbus/polkit.c`

- Status: `OK`
- Implements asynchronous PolicyKit authorization checks for D-Bus callers using `org.freedesktop.PolicyKit1.Authority.CheckAuthorization`.
- - Entry point: `polkit_check_authorization(...)`.

### `sources/base-system/bluez/gdbus/watch.c`

- Status: `OK`
- Implements a generalized watch/filter layer for D-Bus service-owner changes, arbitrary signals, and property-changed notifications with callback lifecycle management.
- - Global state:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
