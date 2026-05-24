# Research: sources/virtualization-containers/podman/vendor/github.com/Azure/go-ansiterm/winterm/win_event_handler.go

Source group: `group-035111-da7c7769d791`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/Azure/go-ansiterm/winterm/ansi.go`
- **Purpose**: Utility/parsing layer for ANSI command bytes and Windows std-handle resolution used by the Windows terminal handler.
- **Important symbols/config**: `ansiCommand`, `newAnsiCommand`, `paramAsSHORT`, `isAnsiCommandChar`, `isXtermOscSequence`, `isCharacterSelectionCmdChar`, `ensureInRange`, `GetStdFile`; large constant blocks for virtual-key and modifier flags.
- **Dependencies**: `github.com/Azure/go-ansiterm` constants for escape grammar; `golang.org/x/sys/windows` + `syscall` for std handles; `os`, `strconv`, `strings`, `fmt`.
- **Integration role**: Feeds parsed CSI/OSC/special command metadata into higher-level event handling, and normalizes stdin/stdout/stderr lookup for Windows/Go syscall differences.
- **Risks**: `GetStdFile` panics on invalid handle instead of returning error; parser assumes valid command slice shape (indexing `command[1]` in special-path logic); mixed `windows` vs `syscall` constants can be brittle across runtime changes.
- **Study notes**: Pay attention to OSC termination (`BEL`/`ST`) handling and “double-escape” parameter start offset in `newAnsiCommand`.

### `sources/virtualization-containers/podman/vendor/github.com/Azure/go-ansiterm/winterm/api.go`
- **Purpose**: Low-level Win32 console interop wrappers and type definitions for cursor/mode/buffer/input operations.
- **Important symbols/config**: lazy procs (`kernel32DLL.NewProc(...)`), console mode constants (`ENABLE_*`), color/attribute masks, structs (`CONSOLE_SCREEN_BUFFER_INFO`, `COORD`, `SMALL_RECT`, `CHAR_INFO`, `INPUT_RECORD`), wrappers like `SetConsoleCursorPosition`, `WriteConsoleOutput`, `ScrollConsoleScreenBuffer`, `WaitForSingleObject`; GC-liveness helper `use`.
- **Dependencies**: `syscall`, `unsafe`, Win32 kernel32 APIs.
- **Integration role**: Provides the syscall boundary consumed by all higher helper files (`cursor_helpers`, `erase_helpers`, `scroll_helper`, main event handler).
- **Risks**: Heavy `unsafe` usage with manual lifetime management; wrappers generally pass through raw Win32 semantics (caller must validate bounds/slice non-empty); potential panics if callers pass empty buffers to methods using `&buffer[0]`.
- **Study notes**: `checkError` treats `r1==0` as failure (standard Win32 convention); `coordToPointer` packs two `int16`s via reinterpret cast, so layout assumptions are critical.

### `sources/virtualization-containers/podman/vendor/github.com/Azure/go-ansiterm/winterm/attr_translation.go`
- **Purpose**: Maps ANSI SGR attributes to Windows console attribute bits, including reverse-video handling.
- **Important symbols/config**: `collectAnsiIntoWindowsAttributes`, `invertAttributes`, `FOREGROUND_COLOR_MASK`, `BACKGROUND_COLOR_MASK`.
- **Dependencies**: `github.com/Azure/go-ansiterm` SGR constants; local color/intensity masks from `api.go`.
- **Integration role**: Called from `windowsAnsiEventHandler.SGR` to keep current console attributes synchronized with parsed ANSI style commands.
- **Risks**: Only classic 8-color SGR set is handled; extended color modes (e.g., 256/truecolor) are not represented here.
- **Study notes**: Inversion is stateful (`inverted` bool) rather than immediate bit swap until final attribute application.

### `sources/virtualization-containers/podman/vendor/github.com/Azure/go-ansiterm/winterm/cursor_helpers.go`
- **Purpose**: Cursor movement primitives with bounds checking and origin-mode awareness.
- **Important symbols/config**: `getCursorWindow`, `setCursorPosition`, `moveCursor{Vertical,Horizontal,Line,Column}`, mode constants `horizontal`/`vertical`.
- **Dependencies**: `GetConsoleScreenBufferInfo`, `SetConsoleCursorPosition`, `ensureInRange`, handler state (`originMode`, `fd`).
- **Integration role**: Backing implementation for ANSI cursor commands (`CUU/CUD/CUF/CUB/CNL/CPL/CHA/VPA/CUP`).
- **Risks**: Relies on accurate window info cache freshness; column/line arithmetic is 1-based externally and converted manually, so off-by-one bugs are a recurring maintenance hazard.
- **Study notes**: `originMode` narrows cursor operations to effective scroll region vertical bounds.

### `sources/virtualization-containers/podman/vendor/github.com/Azure/go-ansiterm/winterm/erase_helpers.go`
- **Purpose**: Implements rectangle/range clearing by writing fill characters into console regions.
- **Important symbols/config**: `clearRange`, `clearRect`, `ansiterm.FILL_CHARACTER`.
- **Dependencies**: `WriteConsoleOutput`, `CHAR_INFO`, `COORD`, `SMALL_RECT`.
- **Integration role**: Used by `ED` (erase display) and `EL` (erase line) operations in the event handler.
- **Risks**: Region math depends on inclusive coordinates; invalid width/height can silently no-op; large region clears allocate full `[]CHAR_INFO` buffer (memory spike potential on huge buffers).
- **Study notes**: `clearRange` intentionally decomposes into leading partial line, full middle block, trailing partial line for efficiency/shape correctness.

### `sources/virtualization-containers/podman/vendor/github.com/Azure/go-ansiterm/winterm/scroll_helper.go`
- **Purpose**: Scroll-region logic for vertical/horizontal content shifts, line insert/delete, character insert/delete.
- **Important symbols/config**: `effectiveSr`, `scrollUp/Down`, `deleteLines/insertLines`, `scroll`, `scrollLine`.
- **Dependencies**: `GetConsoleScreenBufferInfo`, `ScrollConsoleScreenBuffer`, handler state (`sr`, `attributes`), `addInRange`.
- **Integration role**: Executes ANSI scrolling/editing commands (`SU/SD/IL/DL/ICH/DCH/RI` behavior paths).
- **Risks**: Negative `param` semantics are overloaded for inverse operations; correctness depends on Win32 clipping behavior when destination origin moves outside region; subtle interactions with active scroll region bounds.
- **Study notes**: Fill character for vacated cells uses current handler attributes, preserving active style during scroll edits.

### `sources/virtualization-containers/podman/vendor/github.com/Azure/go-ansiterm/winterm/utilities.go`
- **Purpose**: Small numeric helper.
- **Important symbols/config**: `addInRange`.
- **Dependencies**: `ensureInRange` from `ansi.go`.
- **Integration role**: Shared clamp+increment utility for scroll-region coordinate calculations.
- **Risks**: None significant; behavior is straightforward.
- **Study notes**: Name in comment says `AddInRange`, exported style, but function is unexported `addInRange` (minor naming drift).

### `sources/virtualization-containers/podman/vendor/github.com/Azure/go-ansiterm/winterm/win_event_handler.go`
- **Purpose**: Core Windows implementation of `ansiterm.AnsiEventHandler`; interprets parsed ANSI events and mutates console state/output.
- **Important symbols/config**: `windowsAnsiEventHandler` state (`attributes`, `inverted`, `wrapNext`, `originMode`, `sr`, buffered output), constructor `CreateWinEventHandler`, control handlers (`Print`, `Execute`, `CU*`, `ED/EL`, `SGR`, `DECSTBM`, `DECCOLM`, `RI`, `IND`, `Flush`), caching helpers (`getCurrentInfo`, `updatePos`, `clearWrap`), optional logging via `WithLogf` and `ansiterm.LogEnv`.
- **Dependencies**: Internal helpers across this package (`cursor_helpers`, `erase_helpers`, `scroll_helper`, attr translation, Win32 API wrappers), `github.com/Azure/go-ansiterm`, `os/log/bytes/strconv`.
- **Integration role**: Main bridge from ANSI parser events to Win32 console operations inside Podman’s vendored terminal stack on Windows.
- **Risks**: Complex wrap simulation and cursor-cache invalidation can regress easily; `EL` uses `info.Size.X` endpoints (not `Size.X-1`) which may indicate boundary off-by-one risk; many operations depend on flushing order for correctness; unsupported sequences (e.g., `DA`) intentionally no-op.
- **Study notes**: Key design pattern is “buffer printable/control bytes when safe, flush before direct Win32 cursor/buffer mutations”; scroll-region + origin-mode behavior is implemented to approximate VT semantics on non-VT-native consoles.

