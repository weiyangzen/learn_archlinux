# Research: sources/arch-packaging/pacman/build-aux/meson-make-symlink.sh

- Purpose: Creates/refreshes symlinks during install steps, handling optional `DESTDIR` prefix and parent directory creation.
- Important symbols/config:
  - `set -eu`: fail fast on unset vars or command errors.
  - `mkdir -vp "$(dirname "${DESTDIR:-}$2")"`: ensures destination directory exists.
  - `rm -f "${DESTDIR:-}$2"` then `ln -vs "$1" "${DESTDIR:-}$2"`: replace destination atomically enough for build/install usage.
- Dependencies: POSIX shell tools (`mkdir`, `dirname`, `rm`, `ln`) and Meson/Ninja install environment variables.
- Integration role: Helper invoked by Meson install logic where direct symlink rules need destination path construction with staging roots.
- Risks:
  - Removes existing destination path unconditionally; wrong `$2` could delete unintended file in staging tree.
  - No path sanitization; relies on caller correctness.
- Study notes:
  - Size/type: 229 bytes, POSIX shell executable, ASCII text.
  - Comment explains primary rationale: Meson provides `DESTDIR` as variable, so wrapper handles target dir creation.
