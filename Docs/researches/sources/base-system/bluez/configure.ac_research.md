# Research: `sources/base-system/bluez/configure.ac`

## Purpose
`configure.ac` is BlueZ's Autotools configuration entrypoint. It defines package metadata (`bluez` version `5.86`), compiler/toolchain requirements, hard runtime prerequisites, optional feature flags, install-path derivations, and the list of template files expanded at `configure`/`make` time.

## Important symbols and configuration
- Package/init macros:
  - `AC_INIT(bluez, 5.86)`
  - `AM_INIT_AUTOMAKE(...)`
  - `AC_CONFIG_HEADERS(config.h)`
  - `LT_INIT([disable-static])`
- Mandatory low-level capability checks (hard-fail on absence):
  - `signalfd` (`AC_CHECK_FUNC`)
  - `clock_gettime` in `-lrt`
  - `pthread_create` in `-lpthread`
  - `dlopen` in `-ldl`
- Core dependency checks:
  - `glib-2.0 >= 2.36`
  - `dbus-1 >= 1.10`
- Major feature toggles (`--enable/--disable-*`) mapped to automake conditionals:
  - Profiles/services: `A2DP`, `AVRCP`, `NETWORK`, `HID`, `HOG`, `BAP`, `BASS`, `MCP`, `CCP`, `VCP`, `MICP`, `CSIP`, `TMAP`, `GMAP`, `ASHA`, `HFP`, `OBEX`, `MESH`, `MIDI`
  - Tooling/components: `TOOLS`, `MONITOR`, `CLIENT`, `TEST`, `TESTING`, `EXPERIMENTAL`, `DEPRECATED`, `LOGGER`, `ADMIN`, `HID2HCI`, `SIXAXIS`
  - Integration switches: `UDEV`, `SYSTEMD`, `CUPS`, `EXTERNAL_PLUGINS`, `EXTERNAL_ELL`
- Preprocessor defines set by feature selection:
  - `HAVE_A2DP`, `HAVE_AVRCP`, `HAVE_VCP`, `HAVE_TMAP`, `HAVE_GMAP`, `HAVE_ASHA`, `HAVE_HFP`
  - `HAVE_UDEV`, `HAVE_BACKTRACE_SUPPORT`, `EXTERNAL_PLUGINS`
  - Runtime storage/config path defines: `STORAGEDIR`, `CONFIGDIR`, `MESH_STORAGEDIR`
- Substituted install/config variables:
  - `DBUS_CONFDIR`, `DBUS_SYSTEMBUSDIR`, `DBUS_SESSIONBUSDIR`
  - `UDEV_DIR`, `CUPS_SERVERBIN`
  - `SYSTEMD_SYSTEMUNITDIR`, `SYSTEMD_USERUNITDIR`
  - `PKGBINDIR`, `PKGLIBEXECDIR`, `CONFIGDIR`, `MESH_STORAGEDIR`
  - `PLUGIN_PHONEBOOK`

## Dependencies
- Build tooling/macros:
  - Autoconf/Automake/Libtool stack and BlueZ custom compiler flag macros (`COMPILER_FLAGS`, `MISC_FLAGS`, sanitizer helpers).
- Required packages:
  - `glib-2.0`, `dbus-1`.
- Conditional packages:
  - `libudev` (udev support), `json-c` (mesh), `alsa` (midi), `libical` (obex), `ell >= 0.39` (external ELL), `libebook` + `libedataserver` (ebook phonebook plugin), `elfutils/libdwfl` (backtrace), `readline` headers (client/mesh), `systemd` pkg-config vars, `cups` pkg-config vars.
- Tool dependencies (conditional):
  - `rst2man` for manpage generation.
  - `lcov`, `dbus-run-session`, `valgrind` in maintainer mode.

## Integration role in repository
- Drives generation of multiple build/runtime artifacts via `AC_CONFIG_FILES`, including:
  - `Makefile`, `lib/bluez.pc`
  - service units (`src/bluetooth.service`, mesh and obex services, logger/mpris units)
  - documentation templates (`doc/bluetoothd.rst`, `doc/bluetooth-meshd.rst`)
- Serves as the policy layer deciding which subcomponents are compiled/installed through `AM_CONDITIONAL` gates consumed by Makefile fragments.
- Normalizes install prefixes into concrete absolute directories to avoid unresolved `${prefix}`-style literals in binaries/docs.

## Risks and edge cases
- Feature matrix complexity: many independently toggled profiles can produce rarely-tested combinations.
- Hard-fail checks (`signalfd`, pthread, rt clock, dlopen, D-Bus path discovery, systemd dirs, rst2man when enabled) can break portability on non-standard systems.
- ELL handling is subtle:
  - If mesh or btpclient is enabled and external ELL is disabled, source-tree ELL headers must exist in expected relative locations.
- Some toggles define compile-time macros while others only gate Automake conditionals; downstream code assumptions must match this asymmetry.
- Prefix/path rewriting logic is correctness-critical for packaging; mis-set `prefix/exec_prefix/localstatedir/sysconfdir` can redirect runtime state unexpectedly.

## Study notes
- This file is the best map of BlueZ build-time capability boundaries: start here before changing profile availability or packaging layout.
- For debugging “feature not built” issues, inspect matching `AC_ARG_ENABLE` + `AM_CONDITIONAL` pair and any required `PKG_CHECK_MODULES` block.
- For install-path bugs, trace the post-prefix normalization block that computes `PKGBINDIR`, `PKGLIBEXECDIR`, `STORAGEDIR`, and `CONFIGDIR`.
