# Research: sources/desktop/qtbase/mkspecs/common/rtems/qplatformdefs.h

Source group: `group-013742-594f037657f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/common/rtems/qplatformdefs.h`

### Purpose
RTEMS-specific Qt platform definitions shim. It pulls in POSIX baseline platform defs, ensures key POSIX/system headers are visible, and overrides file-open largefile behavior for RTEMS builds.

### Important Symbols / Configuration
- Include guard: `Q_RTEMS_PLATFORMDEFS_H`
- Base Qt config include: `#include "qglobal.h"`
- RTEMS/POSIX headers explicitly included (`pthread.h`, `dirent.h`, `fcntl.h`, `signal.h`, `sys/select.h`, `sys/types.h`, `sys/ioctl.h`, `sys/time.h`, `pwd.h`, `grp.h`, `errno.h`)
- `__LINUX_ERRNO_EXTENSIONS__` defined before `<errno.h>` to expose Linux-style errno extensions where available
- Inherits common POSIX behavior via:
  - `#include "../posix/qplatformdefs.h"`
- ANSI mode tweak:
  - If `__STRICT_ANSI__` is set, it is undefined
- Large file open override:
  - `QT_OPEN_LARGEFILE` explicitly set to `0` (after undef)

### Dependencies
- Qt core config header: `qglobal.h`
- POSIX shared spec header: `../posix/qplatformdefs.h`
- Toolchain/libc behavior for `__STRICT_ANSI__` and `__LINUX_ERRNO_EXTENSIONS__`

### Integration Role
Part of Qt mkspecs platform layer for RTEMS. It customizes low-level compile-time platform macros used across QtBase so higher-level Qt code can compile consistently against RTEMS libc/headers while reusing POSIX defaults.

### Risks / Caveats
- Undefining `__STRICT_ANSI__` can change visible APIs/macros and may affect portability assumptions in strict C/C++ modes.
- Forcing `QT_OPEN_LARGEFILE 0` may limit >2GB file handling depending on ABI/toolchain.
- `__LINUX_ERRNO_EXTENSIONS__` may be toolchain/libc-sensitive; behavior could differ across RTEMS libc variants.

### Study Notes
- Compare with neighboring mkspec platformdefs (other embedded/posix targets) to see what RTEMS uniquely disables/enables.
- Trace where `QT_OPEN_LARGEFILE` is consumed in QtBase I/O paths to understand practical impact.
- Check RTEMS toolchain docs for `__STRICT_ANSI__` and errno-extension interactions to validate why these overrides exist.

