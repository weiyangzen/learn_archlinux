# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/go-ansiterm/winterm/win_event_handler.go

Source group: `group-032887-5e5925700dd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/go-ansiterm/winterm/ansi.go`
- **Purpose:** ANSI command parsing/helpers plus Windows std-handle resolution utilities for the Windows terminal backend.
- **Important symbols/configuration:** `ansiCommand` (`newAnsiCommand`, `paramAsSHORT`), ANSI terminator detection (`isAnsiCommandChar`, `isXtermOscSequence`, `isCharacterSelectionCmdChar`), keyboard/control constants (`VK_*`, `*_PRESSED`), bounds helper `ensureInRange`, `GetStdFile`.
- **Dependencies:** `github.com/Azure/go-ansiterm` constants; `golang.org/x/sys/windows` and `syscall` std-handle constants/APIs.
- **Integration role:** Feeds parsed command metadata to handler logic; normalizes stdio handles used by the event handler and Win32 wrappers.
- **Risks:** `GetStdFile` panics on invalid handle instead of returning errors; handle constant duality (`windows` vs `syscall`) is brittle; parser assumes escape sequence shape when indexing `command[1]`.
- **Study notes:** Command parsing distinguishes CSI vs non-CSI/special sequences; parameter parsing defaults silently on malformed numeric params.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/go-ansiterm/winterm/api.go`
- **Purpose:** Thin Win32 console API bindings and type definitions used by higher-level ANSI handling.
- **Important symbols/configuration:** `kernel32` proc table (`SetConsoleMode`, `WriteConsoleOutputW`, `ScrollConsoleScreenBufferA`, etc.); console mode/attribute/event constants; structs (`COORD`, `SMALL_RECT`, `CONSOLE_SCREEN_BUFFER_INFO`, `CHAR_INFO`, `INPUT_RECORD`); helpers (`checkError`, `coordToPointer`, `use`).
- **Dependencies:** `syscall` + `unsafe`, direct calls into `kernel32.dll`.
- **Integration role:** Core syscall layer for cursor movement, screen buffer queries, scrolling, text attribute updates, and input waiting.
- **Risks:** Heavy `unsafe` usage and layout assumptions (`coordToPointer`, struct packing); wrappers using `&buffer[0]` require non-empty slices; `checkError` treats `r1==0` as failure universally (correct for these APIs, but easy to misuse for others).
- **Study notes:** `use(...)` is an explicit liveness hack to avoid premature GC around unsafe pointers; this is central to maintaining old syscall call safety patterns.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/go-ansiterm/winterm/attr_translation.go`
- **Purpose:** Translate ANSI SGR style/color codes into Windows console attribute bitmasks.
- **Important symbols/configuration:** `collectAnsiIntoWindowsAttributes`, `invertAttributes`, masks `FOREGROUND_COLOR_MASK`, `BACKGROUND_COLOR_MASK`.
- **Dependencies:** ANSI SGR constants from `go-ansiterm`; Windows attribute constants from `api.go`.
- **Integration role:** Used by `SGR(...)` in the event handler to compute and apply `SetConsoleTextAttribute`.
- **Risks:** Limited to classic Windows attribute model (no truecolor/256-color mapping); unsupported SGR codes are ignored silently.
- **Study notes:** Reverse video is modeled as separate `inverted` state, then applied via `invertAttributes` at write time.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/go-ansiterm/winterm/cursor_helpers.go`
- **Purpose:** Cursor positioning/movement helpers with scroll-region/origin-mode awareness.
- **Important symbols/configuration:** `getCursorWindow`, `setCursorPosition`, movement helpers (`moveCursorVertical`, `moveCursorHorizontal`, `moveCursorLine`, `moveCursorColumn`), axis constants (`horizontal`, `vertical`).
- **Dependencies:** `GetConsoleScreenBufferInfo`, `SetConsoleCursorPosition`, range clamp `ensureInRange`.
- **Integration role:** Shared implementation behind cursor-control escape commands (CUU/CUD/CUF/CUB/CNL/CPL/CHA/VPA/CUP).
- **Risks:** Horizontal window is forced to full buffer width (`Left=0`, `Right=Size.X-1`) rather than `Window.Left/Right`; behavior may diverge from strict viewport semantics.
- **Study notes:** Column/row operations are effectively 1-based at ANSI entrypoints, then converted/clamped to console coordinates.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/go-ansiterm/winterm/erase_helpers.go`
- **Purpose:** Erase/fill primitives for ANSI ED/EL behavior.
- **Important symbols/configuration:** `clearRange` (splits erase into head/middle/tail regions), `clearRect` (fills rectangle using `CHAR_INFO` and `WriteConsoleOutput`), `ansiterm.FILL_CHARACTER`.
- **Dependencies:** Win32 output API wrapper `WriteConsoleOutput`; console types `COORD`, `SMALL_RECT`, `CHAR_INFO`.
- **Integration role:** Backend for screen/line erase operations in `win_event_handler.go`.
- **Risks:** Off-by-one sensitivity in coordinates (callers must provide inclusive bounds); `size` computed from signed width/height cast to `uint32` can become huge if bad bounds slip through; large clears allocate proportional temporary buffers.
- **Study notes:** Design prioritizes semantic correctness across partial/full lines over minimal allocations.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/go-ansiterm/winterm/scroll_helper.go`
- **Purpose:** Vertical/horizontal scrolling and insert/delete line/character helpers.
- **Important symbols/configuration:** `effectiveSr`, `scrollUp`/`scrollDown`, `insertLines`/`deleteLines`, `insertCharacters`/`deleteCharacters`, core routines `scroll` and `scrollLine`.
- **Dependencies:** `GetConsoleScreenBufferInfo`, `ScrollConsoleScreenBuffer`, `addInRange`, handler state (`h.sr`, `h.attributes`).
- **Integration role:** Implements DECSTBM-driven scroll-region behavior and CSI editing commands (IL/DL/ICH/DCH/SU/SD/RI pathways).
- **Risks:** Sign convention (`scrollDown` delegates with negative param) is easy to break during refactors; correctness depends on Win32 `ScrollConsoleScreenBuffer` clipping semantics.
- **Study notes:** `effectiveSr` rebases logical region to current window top and falls back to full window for invalid regions.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/go-ansiterm/winterm/utilities.go`
- **Purpose:** Small numeric helper for bounded coordinate arithmetic.
- **Important symbols/configuration:** `addInRange(n, increment, min, max)`.
- **Dependencies:** `ensureInRange` from `ansi.go`.
- **Integration role:** Used by scroll-region calculations to keep region endpoints valid.
- **Risks:** Minimal; behavior is only as correct as passed bounds.
- **Study notes:** Comment says `AddInRange` while function is unexported `addInRange` (minor doc/name drift).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/go-ansiterm/winterm/win_event_handler.go`
- **Purpose:** Main Windows implementation of `ansiterm.AnsiEventHandler`; converts parsed ANSI events into console state mutations and buffered output.
- **Important symbols/configuration:** `windowsAnsiEventHandler` state (`attributes`, `inverted`, `wrapNext`, `originMode`, `sr`, cursor cache); constructor `CreateWinEventHandler`; option `WithLogf`; control handlers (`Print`, `Execute`, `CUP`, `ED`, `EL`, `SGR`, `DECSTBM`, `RI`, etc.); buffering via `Flush`; cursor-cache helpers `getCurrentInfo`, `updatePos`, `clearWrap`.
- **Dependencies:** `go-ansiterm` interface/constants, all local Win32 wrappers/helpers, `os` env/logging.
- **Integration role:** Central orchestration point used by parser runtime; maintains terminal emulation state and calls low-level Win32 APIs to emulate VT behavior.
- **Risks:** Some VT features are partial/no-op (`DECTCEM`, `DA`); line-wrap emulation is byte-based and can be tricky near right margin; behavior differences from native terminals around LF/CR and custom scroll regions; constructor returns `nil` on initial info failure without explicit error path.
- **Study notes:** Key design pattern is “buffer text writes, flush before structural cursor/screen operations”; wrap handling (`wrapNext` + deferred margin-byte draw) is critical to preserving Windows console edge semantics.

