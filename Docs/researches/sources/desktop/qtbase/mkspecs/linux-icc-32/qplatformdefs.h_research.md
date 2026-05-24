# Research: sources/desktop/qtbase/mkspecs/linux-icc-32/qplatformdefs.h

Source group: `group-013820-31ba78b7f788`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/linux-icc-32/qmake.conf`

**Purpose**
- Defines the Qt `mkspec` variant for Intel C++ on Linux targeting 32-bit (`IA-32`) builds, specifically on 64-bit Intel hosts.

**Important symbols/configuration**
- `include(../linux-icc/qmake.conf)` is the only active directive.
- All effective toolchain flags/settings are inherited from `linux-icc`; this file acts as a thin specialization marker.
- Header comments document intended compiler generation: Intel C++ Compiler 10.x.

**Dependencies**
- Directly depends on sibling spec: `mkspecs/linux-icc/qmake.conf`.
- Implicitly depends on qmake mkspec resolution/inheritance behavior.

**Integration role**
- Serves as a compatibility entrypoint so build selection can explicitly request `linux-icc-32` while reusing shared ICC Linux configuration.
- Keeps spec hierarchy DRY by delegating concrete settings to base spec.

**Risks**
- Commented compiler target (`10.x`) is legacy; modern environments may not match assumptions.
- No local overrides means any missing 32-bit-specific flags in base spec will propagate silently.
- Cross/bi-arch builds can fail if host lacks required 32-bit runtime/dev libs.

**Study notes**
- To understand real behavior, inspect `../linux-icc/qmake.conf` first.
- Verify where 32-bit ABI flags are actually introduced (this file itself does not set them).

---

### FILE: `sources/desktop/qtbase/mkspecs/linux-icc-32/qplatformdefs.h`

**Purpose**
- Provides platform definitions for `linux-icc-32` by reusing Linux GNU C++ platform defs.

**Important symbols/configuration**
- Single include: `#include "../linux-g++/qplatformdefs.h"`.
- No ICC-specific or 32-bit-specific macro overrides are declared here.

**Dependencies**
- Directly depends on `mkspecs/linux-g++/qplatformdefs.h`.
- Inherits POSIX/Linux macro and type behavior from the GNU-flavored platform header.

**Integration role**
- Avoids duplication by sharing established Linux platform definitions across compiler specs.
- Ensures `linux-icc-32` participates in the same low-level platform API contract as `linux-g++` unless overridden elsewhere.

**Risks**
- If ICC-specific quirks require macro differences, this passthrough header will not handle them.
- Changes in `linux-g++/qplatformdefs.h` directly affect ICC 32-bit builds.

**Study notes**
- Any platform-level behavior questions for this spec should be traced to `../linux-g++/qplatformdefs.h`.
- Check for ICC conditionals in upstream included headers rather than in this file.

