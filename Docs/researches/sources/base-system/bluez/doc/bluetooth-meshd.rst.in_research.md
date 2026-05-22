# Research: sources/base-system/bluez/doc/bluetooth-meshd.rst.in

- Purpose: Man page template for `bluetooth-meshd(8)`, the BlueZ Bluetooth Mesh daemon.
- Important symbols/config: Options `--io` (auto/generic/unit), `--config`, `--storage`, `--nodetach`, `--debug`, `--dbus-debug`; template paths `@CONFIGDIR@` and `@MESH_STORAGEDIR@`.
- Dependencies: Depends on kernel MGMT/raw HCI availability, mesh configuration file (`mesh-main.conf`), and persistent storage directory for mesh node state.
- Integration role: Core userspace daemon for mesh lifecycle and control-plane behavior on Linux.
- Risks: Wrong IO backend selection can break controller access; incorrect config/storage paths can lead to node state loss or startup failure.
- Study notes: Because this is `.rst.in`, packaging/build substitution determines real runtime paths; validate generated man page in distro builds.
