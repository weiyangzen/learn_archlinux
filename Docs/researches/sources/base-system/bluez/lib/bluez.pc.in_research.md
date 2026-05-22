# Research: sources/base-system/bluez/lib/bluez.pc.in

## Purpose
`bluez.pc.in` is a `pkg-config` template (`.pc.in`) used during BlueZ build/configure steps to generate the final `bluez.pc` metadata file. It provides consumers with compiler and linker flags for BlueZ's Bluetooth library.

## Important Symbols and Config
- `prefix=@prefix@`
- `exec_prefix=@exec_prefix@`
- `libdir=@libdir@`
- `includedir=@includedir@`
- `Version: @VERSION@`
- `Libs: -L${libdir} -lbluetooth`
- `Cflags: -I${includedir}`

Key behavior:
- `@...@` placeholders are substituted by the configure/build system.
- Consumers using `pkg-config --cflags --libs bluez` get include path and link target (`-lbluetooth`).

## Dependencies
- Build-time: autotools/configure-style substitution machinery (or equivalent in BlueZ build system) to replace `@prefix@`, `@libdir@`, etc.
- Runtime/consumer side: `pkg-config` tooling in downstream builds.
- Link target dependency exposed: `libbluetooth`.

## Integration Role
This file is a packaging/integration boundary artifact:
- Bridges BlueZ install layout (`libdir`, `includedir`) to third-party software build systems.
- Standardizes how external projects discover and link BlueZ.
- Impacts distro packaging correctness and developer build UX.

## Risks
- Incorrect substitution values (especially `libdir`/`includedir`) will break downstream compile/link discovery.
- Minimal `Libs` line only exports `-lbluetooth`; if future ABI or transitive link needs grow, missing flags could cause hidden integration failures.
- If install prefixes vary (multiarch, cross-compile sysroots), wrong resolved paths can create hard-to-debug mismatches.

## Study Notes
- File is very small (217 bytes) and ASCII text.
- It intentionally avoids extra metadata fields (`Requires`, `Libs.private`), indicating a lean exported dependency surface.
- Best place to inspect integration bugs: generated `bluez.pc` in install artifacts and output of `pkg-config --debug bluez` in consumer builds.
