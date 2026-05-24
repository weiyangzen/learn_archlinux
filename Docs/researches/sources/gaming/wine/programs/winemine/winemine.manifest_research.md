# Research: sources/gaming/wine/programs/winemine/winemine.manifest

Source group: `group-020454-bb685ce0a60c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/winemine/Makefile.in`
- **Purpose:** Build recipe for `winemine.exe` in Wine’s build system.
- **Key config:** `MODULE = winemine.exe`, `SOURCES` includes `dialog.c`, `main.c`, resources (`.rc`, `.svg`, man page input).
- **Dependencies:** Imports `user32`, `gdi32`, `advapi32`, `comctl32`; delay-imports `shell32`; links as GUI Unicode app via `-mwindows -municode`.
- **Integration role:** Defines the executable composition and Win32 DLL link surface used by runtime code.
- **Risk/study notes:** Delay-loaded `shell32` means About-box/icon paths using `ShellAboutW` are late-bound; useful when debugging startup/link issues.

### `sources/gaming/wine/programs/winemine/dialog.c`
- **Purpose:** Implements modal dialog procedures for custom game settings, win-name entry, and fastest-times view/reset.
- **Important symbols:** `CustomDlgProc`, `CongratsDlgProc`, `TimesDlgProc`; uses `BOARD`, `CheckLevel`, `ResetResults`, `SaveBoard`.
- **Dependencies:** Win32 dialog/message APIs (`WM_INITDIALOG`, `WM_COMMAND`, `SetDlgItem*`, `GetDlgItem*`, `MessageBoxW`, `LoadStringW`), resource IDs from `resource.h`.
- **Integration role:** UI control-plane for mutable game config and persisted high-score data.
- **Risks:** Static `BOARD *p_board` in each proc is non-reentrant/shared per dialog proc instance style; input parsing ignores `IsRet` validity after `GetDlgItemInt`; confirmation strings loaded with `NULL` module handle rely on current process resource lookup behavior.

### `sources/gaming/wine/programs/winemine/faces.bmp`
- **Purpose:** Bitmap sprite sheet for face button states (smile/ooh/dead/cool/pressed).
- **Important mapping:** Consumed via `IDI_FACES` resource and `FACE_BMP` enum offsets in `DrawFace`.
- **Dependencies:** Loaded by `LoadBitmapW`, rendered by `BitBlt` with `FACE_HEIGHT`-based vertical frame offsets.
- **Integration role:** Core visual feedback for game status and mouse press behavior.
- **Risk/study notes:** Binary asset; frame order must stay aligned with `FACE_BMP` enum ordering.

### `sources/gaming/wine/programs/winemine/leds.bmp`
- **Purpose:** Bitmap sprite sheet for 3-digit LED-style counters (timer and mines left).
- **Important mapping:** `DrawLeds` indexes frames 0–9 plus sign/overflow frame (`10`) from this sheet.
- **Dependencies:** `IDI_LEDS` resource, `LED_WIDTH/LED_HEIGHT` constants, `BitBlt`.
- **Integration role:** Displays game timer and remaining-mine counter.
- **Risk/study notes:** Binary asset; sheet layout must match `DrawLeds` frame-index assumptions.

### `sources/gaming/wine/programs/winemine/main.c`
- **Purpose:** Main game logic, rendering, input handling, persistence, and process entrypoint.
- **Important symbols/config:**  
  `CheckLevel`, `LoadBoard`/`SaveBoard`, `CreateBoard`, `PlaceMines`, `Draw*` family, `CompleteBox`/`CompleteBoxes`, `MainProc`, `wWinMain`; fixed window style strips resize/maximize.
- **Dependencies:**  
  Win32 (`user32/gdi32/advapi32/comctl32/shell32`), registry path `HKCU\Software\Microsoft\WinMine`, dialogs from `dialog.c`, resources from `winemine.rc`.
- **Integration role:** Central orchestrator connecting assets/resources, UI events, game-state transitions, and persisted settings/high scores.
- **Risks:**  
  `RegOpenKeyExW` return is not checked before subsequent queries; recursive `CompleteBox` flood-fill can grow call depth (bounded by board size); RNG reseeded per game with `time(NULL)` (predictable/coarse); many redraws are immediate (`RDW_UPDATENOW`) and can be paint-heavy.

### `sources/gaming/wine/programs/winemine/main.h`
- **Purpose:** Shared game constants, enums, `BOARD` state struct, and cross-file prototypes.
- **Important symbols:** Difficulty constants/sizes, sprite dimensions, enums (`FACE_BMP`, `GAME_STATUS`, `MINEBMP_OFFSET`, `DIFFICULTY`), `BOARD.box` bitfields, flag-type macros.
- **Dependencies:** Win32 types (`windows.h`), consumed by both `main.c` and `dialog.c`.
- **Integration role:** Defines the canonical in-memory model and sprite-index contract for rendering/logic.
- **Risk/study notes:** Bitfield layout/packing is compiler-sensitive in general; here it is internal-only but still worth noting for portability assumptions.

### `sources/gaming/wine/programs/winemine/mines.bmp`
- **Purpose:** Bitmap sprite sheet for mine-cell visuals (covered, numbers, flags, mine/explode/wrong/question states).
- **Important mapping:** Used by `DrawMine` with `MINEBMP_OFFSET` enum and `MINE_HEIGHT` vertical offsets.
- **Dependencies:** `IDI_MINES` resource, `DrawMine/DrawMines` in `main.c`.
- **Integration role:** Primary board tile rendering asset.
- **Risk/study notes:** Binary asset; enum/frame ordering mismatch would corrupt board visuals and state cues.

### `sources/gaming/wine/programs/winemine/resource.h`
- **Purpose:** Numeric IDs for menus, dialogs, strings, controls, accelerators, timer, and image/icon resources.
- **Important symbols:** `IDM_*`, `IDC_*`, `IDS_*`, `IDI_*`, `DLG_*`, `ID_TIMER`, `IDA_WINEMINE`.
- **Dependencies:** Included by C sources and `.rc`; IDs must remain synchronized with resource script and code.
- **Integration role:** Contract layer between compiled resources and runtime message/control handling.
- **Risk/study notes:** ID collisions or renumbering without synchronized code updates will cause silent UI misbinding.

### `sources/gaming/wine/programs/winemine/winemine.ico`
- **Purpose:** Application icon bundle (multi-resolution/depth ICO payload).
- **Dependencies:** Referenced as `IDI_WINEMINE` in `winemine.rc`; used in window class and About dialog.
- **Integration role:** Branding/desktop integration asset for titlebar/task switcher/About.
- **Risk/study notes:** Binary asset; multiple image formats inside ICO should be kept to preserve scaling quality.

### `sources/gaming/wine/programs/winemine/winemine.man.in`
- **Purpose:** Unix manpage source describing the `winemine` program.
- **Important content:** Name, synopsis, game description, bug tracker/WineHQ links.
- **Dependencies:** Built as documentation artifact via Wine build tooling (`@PACKAGE_STRING@` substitution).
- **Integration role:** CLI/documentation surface, not runtime gameplay.
- **Risk/study notes:** Static dated text (“November 2010”); links and wording may age independently of code.

### `sources/gaming/wine/programs/winemine/winemine.manifest`
- **Purpose:** Windows application manifest for runtime metadata.
- **Important config:** Requests `Microsoft.Windows.Common-Controls` v6 and sets `<dpiAware>true</dpiAware>`.
- **Dependencies:** Embedded as `RT_MANIFEST` via `winemine.rc`.
- **Integration role:** Enables themed common controls and DPI behavior for process.
- **Risk/study notes:** `dpiAware=true` (system-DPI style) can still have scaling limitations on mixed-DPI/multi-monitor setups.

### `sources/gaming/wine/programs/winemine/winemine.rc`
- **Purpose:** Resource script defining strings, menu, dialogs, accelerator, manifest, icon, and bitmap bindings.
- **Important symbols/config:** `IDM_WINEMINE` menu structure, `DLG_TIMES`/`DLG_CONGRATS`/`DLG_CUSTOM` layouts, F2 accelerator, language blocks, `@makedep` annotations.
- **Dependencies:** `resource.h` IDs; assets `winemine.manifest`, `winemine.ico`, `faces.bmp`, `leds.bmp`, `mines.bmp`.
- **Integration role:** Declarative UI/resource layer consumed by runtime logic in `main.c`/`dialog.c`.
- **Risks:** Hard-coded English strings/layout dimensions; localization or font/DPI changes can clip legacy dialog layouts.

### `sources/gaming/wine/programs/winemine/winemine.svg`
- **Purpose:** Source vector artwork for Winemine icon/theme assets.
- **Important content:** Multiple embedded raster icon variants and complex gradient/filter vector definitions.
- **Dependencies:** Included in source list/build metadata; related to icon asset generation/maintenance.
- **Integration role:** Upstream/editable art source complementing binary `winemine.ico`.
- **Risk/study notes:** Large, tool-generated SVG (Inkscape) is hard to diff manually; editing should preserve IDs/structure if build tooling expects them.

