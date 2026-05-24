# Research: sources/desktop/glib/glib/dirent/dirent-zip

Source group: `group-009857-87f142c72f34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/dirent/README`
- **Purpose:** States provenance: this `dirent` implementation is extracted from `mingw-runtime-3.3` for MSVC users.
- **Important symbols/config:** None.
- **Dependencies:** None directly; contextual dependency on MinGW-origin codebase.
- **Integration role:** Documentation anchor explaining why a non-native `dirent` exists in this tree.
- **Risks:** Very sparse metadata (no version pin details beyond name), so maintenance/audit traceability is limited.
- **Study notes:** Treat this directory as a compatibility vendored component, not GLib-native logic.

### `sources/desktop/glib/glib/dirent/dirent-zip`
- **Purpose:** Shell script to build a small developer zip package containing `dirent.h` and `dirent.lib`.
- **Important symbols/config:** `ZIP=/tmp/dirent.zip`; stages under `dist/include` and `dist/lib`; uses `zip -@` manifest input.
- **Dependencies:** POSIX shell, `mkdir`, `cp`, `rm`, `zip`; assumes `dirent.lib` already exists.
- **Integration role:** Packaging/distribution helper for consumers needing header + import/static library.
- **Risks:** Hardcoded output path in `/tmp`; unquoted vars/paths; deletes any preexisting file at same path; no build step for `dirent.lib`.
- **Study notes:** Useful for release artifact creation, not for compilation/testing.

### `sources/desktop/glib/glib/dirent/dirent.c`
- **Purpose:** Implements POSIX-like directory APIs on Windows (`opendir/readdir/closedir/...`) for ANSI and wide-char modes.
- **Important symbols/config:** `_UNICODE` macro switch maps generic `_t*` names to narrow/wide implementations; `SUFFIX="*"` and `SLASH="\\"`; state fields `dd_handle` and `dd_stat`.
- **Dependencies:** CRT (`_findfirst`, `_findnext`, `_findclose`, `_tfullpath`, string/tchar APIs), Win32 (`GetFileAttributes`, `GetLastError`, `ERROR_NO_MORE_FILES`), `dirent.h`.
- **Integration role:** Core compatibility layer that emulates `dirent` behavior on Win32 for code expecting POSIX directory iteration.
- **Risks:**  
  - Fixed `MAX_PATH` buffer for full path construction.  
  - `dd_name[1]` trailing storage pattern relies on careful allocation math.  
  - `seekdir` is replay-based and can drift if directory contents change.  
  - Error mapping is partial (`GetLastError` mostly collapsed to `errno` values like `ENOENT/ENOTDIR`).
- **Study notes:** `readdir` mutates and returns an internal struct pointer; caller must not free it and must copy data if persistence is needed.

### `sources/desktop/glib/glib/dirent/dirent.h`
- **Purpose:** Public header declaring `DIR`, `dirent`, and narrow/wide API surface for Windows.
- **Important symbols/config:** `struct dirent`, `DIR`, `_wdirent`, `_WDIR`; `INTPTR` differs on `_WIN64`; prototypes for `opendir/readdir/closedir/rewinddir/telldir/seekdir` and `_w*` variants.
- **Dependencies:** `<stdio.h>`, `<io.h>` for `_finddata_t` / `_wfinddata_t` and filename constants.
- **Integration role:** ABI/API contract for consumers and for `dirent.c`; enables both multibyte and Unicode directory enumeration.
- **Risks:**  
  - Non-standard fields (`d_ino`, `d_reclen` always zero) may surprise POSIX-assuming code.  
  - `dd_name[1]` flexible-tail idiom is pre-C99 style and easy to misuse outside provided functions.
- **Study notes:** Thread-safety note is per-`DIR` instance only; shared use of one handle across threads is unsafe.

### `sources/desktop/glib/glib/dirent/wdirent.c`
- **Purpose:** Builds wide-char implementation by defining `_UNICODE/UNICODE` then including `dirent.c`.
- **Important symbols/config:** `#define _UNICODE 1`, `#define UNICODE 1`, followed by textual include of implementation.
- **Dependencies:** `dirent.c` compile unit and its dependencies.
- **Integration role:** Produces the `_w*` API object code without duplicating logic.
- **Risks:** Include-based implementation sharing can complicate debugging/build flags and may cause macro-coupling surprises.
- **Study notes:** This pattern means narrow/wide behavior parity is high by construction; differences come mainly from CRT/WinAPI wide vs narrow calls.

