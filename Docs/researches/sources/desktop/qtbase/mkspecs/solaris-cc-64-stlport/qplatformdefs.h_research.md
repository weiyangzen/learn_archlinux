# Research: sources/desktop/qtbase/mkspecs/solaris-cc-64-stlport/qplatformdefs.h

Source group: `group-013842-430d5144b688`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/solaris-cc-64-stlport/qmake.conf`

- **Purpose**: Defines a Solaris 64-bit Qt mkspec variant that switches C++ standard library linkage to STLport while inheriting the base Solaris CC 64-bit toolchain settings.
- **Important symbols/configuration**:
  - `include(../solaris-cc-64/qmake.conf)`: pulls in the parent platform/compiler defaults.
  - `QMAKE_CXXFLAGS += -library=stlport4`: adds STLport selection for C++ compilation.
  - `QMAKE_LFLAGS += -library=stlport4`: ensures linker uses the same STLport runtime.
- **Dependencies**:
  - Hard dependency on `../solaris-cc-64/qmake.conf` for all non-STLport settings.
  - Assumes Sun/Oracle Studio compiler semantics for `-library=...`.
- **Integration role**: Acts as a thin override layer in Qt’s mkspec hierarchy; used when building Qt/apps on Solaris with Studio CC and STLport ABI/runtime expectations.
- **Risks**:
  - ABI/runtime mismatch if any objects/libs are built against a different C++ stdlib.
  - Potential obsolescence: STLport is legacy; modern toolchains may not provide/validate `stlport4`.
  - Flag compatibility risk if compiler version changes behavior for `-library`.
- **Study notes**:
  - This file intentionally minimizes drift by inheriting base spec and only appending stdlib-related flags.
  - Verify downstream third-party libs use the same stdlib choice to avoid subtle link/runtime failures.

## FILE: `sources/desktop/qtbase/mkspecs/solaris-cc-64-stlport/qplatformdefs.h`

- **Purpose**: Reuses platform-level macro/type/system-call definitions from the base Solaris CC 64-bit spec without STLport-specific changes.
- **Important symbols/configuration**:
  - Single include: `#include "../solaris-cc-64/qplatformdefs.h"`.
- **Dependencies**:
  - Fully dependent on the parent `qplatformdefs.h` for all platform definitions.
- **Integration role**: Keeps platform ABI/OS definitions identical to base Solaris-CC-64 while only toolchain library selection is changed in `qmake.conf`.
- **Risks**:
  - If STLport mode required platform-header adjustments, they are not present here.
  - Coupling risk: any change in parent header directly affects this spec.
- **Study notes**:
  - Clear signal that STLport variant is a build-flag delta, not a platform-definitions fork.
  - Maintenance-friendly design: avoids duplication and divergence across Solaris mkspec variants.

