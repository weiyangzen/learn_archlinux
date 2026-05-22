# Research: sources/base-system/bluez/doc/bluetoothd.rst.in

- Purpose: Man page template for `bluetoothd(8)`, the core BlueZ daemon.
- Important symbols/config: Runtime flags include `--nodetach`, `--configfile`, `--debug`, `--plugin`, `--noplugin`, `--compat`, `--experimental`, `--testing`, `--kernel`.
- Dependencies: D-Bus system bus, kernel Bluetooth stack features, runtime config (`@CONFIGDIR@/main.conf`), plugin availability.
- Integration role: Central userspace Bluetooth manager exposing D-Bus APIs and orchestrating controller/device behavior.
- Risks: Enabling deprecated/experimental/testing/kernel flags can destabilize API compatibility and production behavior.
- Study notes: Template placeholders indicate build-time substitution; verify generated man page paths/options against packaged daemon version.
