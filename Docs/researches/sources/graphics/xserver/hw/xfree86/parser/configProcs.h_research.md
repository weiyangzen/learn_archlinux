# Research: sources/graphics/xserver/hw/xfree86/parser/configProcs.h

Source group: `group-022406-bb68b0205403`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xfree86/parser/Configint.h`
- **Purpose:** Internal parser-only glue header: shared lexer value type, parser helper macros, and standardized parse/validation error strings.
- **Important symbols/configuration:** `LexRec`/`xf86_lex_val`, `ParserNumType` (`PARSE_DECIMAL/OCTAL/HEX`), macros `parsePrologue`, `HANDLE_RETURN`, `HANDLE_LIST`, `Error`, `TestFree`, and many `*_MSG` constants.
- **Dependencies:** `xf86Parser.h`, `configProcs.h`, libc headers.
- **Integration role:** Every section parser includes this; enforces consistent allocation/error cleanup patterns.
- **Risks:** Macro-heavy control flow can hide returns/cleanup paths; wrong `CLEANUP` definition in a C file can cause leaks or double-free.
- **Study notes:** Start here to understand parser conventions and common failure behavior.

### `sources/graphics/xserver/hw/xfree86/parser/DRI.c`
- **Purpose:** Parse/print/free `Section "DRI"`.
- **Important symbols/configuration:** `DRITab`, `xf86parseDRISection`, `dri_group`/`dri_group_name`, `dri_mode` with enforced `PARSE_OCTAL`.
- **Dependencies:** token scanner (`xf86getToken`, `xf86getSubToken`), generic option/comment helpers.
- **Integration role:** Populates `conf_dri` in top-level config.
- **Risks:** Strict octal requirement may reject user configs that look valid in decimal; `Group` supports either string or number only.
- **Study notes:** Good minimal example of parser section lifecycle (parse/print/free).

### `sources/graphics/xserver/hw/xfree86/parser/Device.c`
- **Purpose:** Parse/print/free/find `Section "Device"`.
- **Important symbols/configuration:** `DeviceTab`, `xf86parseDeviceSection`, fields like `dev_driver`, `dev_busid`, `dev_clock[]`, `dev_dacSpeeds[]`, `match_seat`.
- **Dependencies:** option parsing (`xf86parseOption`), list helper (`xf86addListItem`), name matching (`xf86nameCompare`).
- **Integration role:** Builds `conf_device_lst`; later referenced by `Screen`/`Layout` validation.
- **Risks:** `free` path omits `match_seat` cleanup; fixed-size limits (`CONF_MAXCLOCKS`, `CONF_MAXDACSPEEDS`) hard-fail on overflow.
- **Study notes:** Observe conversion of real-valued MHz-like numbers into integer kHz units.

### `sources/graphics/xserver/hw/xfree86/parser/Extensions.c`
- **Purpose:** Parse/print/free `Section "Extensions"` as option list.
- **Important symbols/configuration:** `ExtensionsTab`, `ext_option_lst`, `extensions_comment`.
- **Dependencies:** shared option parser/printer.
- **Integration role:** Stores extension toggles in `conf_extensions`.
- **Risks:** Print function returns early when no options; comments-only section is not emitted on write.
- **Study notes:** Mostly a thin wrapper around option infrastructure.

### `sources/graphics/xserver/hw/xfree86/parser/Files.c`
- **Purpose:** Parse/print/free `Section "Files"` paths (`FontPath`, `ModulePath`, `LogFile`, `XkbDir`).
- **Important symbols/configuration:** `FilesTab`, comma-concatenation logic for repeated paths, obsolete-token handling (`rgbpath`, `inputdevices`).
- **Dependencies:** scanner, comment helper, libc string/memory APIs.
- **Integration role:** Populates singleton `conf_files`.
- **Risks:** Realloc results not null-checked; manual concat is fragile. `XKBDIR` reads subtoken using `&(ptr->file_xkbdir)` as comment sink (odd/inconsistent).
- **Study notes:** Print phase splits comma-joined strings back into repeated directives.

### `sources/graphics/xserver/hw/xfree86/parser/Flags.c`
- **Purpose:** Parse/print/free `Section "ServerFlags"` and host core option-list utilities.
- **Important symbols/configuration:** `ServerFlagsTab`, legacy keyword-to-option conversion, `xf86addNewOption`, `xf86parseOption`, `xf86optionListMerge`, `xf86findOptionValue`.
- **Dependencies:** `optionstr.h`, scanner helpers, list helpers, `asprintf`.
- **Integration role:** Central option-list implementation reused across many parser sections.
- **Risks:** Duplicate-option replacement mutates/free old fields; caller ownership assumptions must match. Memory ownership is subtle across add/merge/dup paths.
- **Study notes:** This file is both section parser and option library; treat as core infra.

### `sources/graphics/xserver/hw/xfree86/parser/Input.c`
- **Purpose:** Parse/print/free/find/validate `Section "InputDevice"`.
- **Important symbols/configuration:** `InputTab`, required `Identifier`, `Driver` normalization `"keyboard"` -> `"kbd"`, `xf86validateInput`.
- **Dependencies:** shared option parser, name compare, validation error reporter.
- **Integration role:** Builds `conf_input_lst`; referenced by layout and validation passes.
- **Risks:** Missing `Driver` allowed at parse time, rejected only in validation (late failure).
- **Study notes:** Distinguish parse-time syntax checks vs cross-reference validation stage.

### `sources/graphics/xserver/hw/xfree86/parser/InputClass.c`
- **Purpose:** Parse/print `Section "InputClass"` with match predicates and tri-state booleans.
- **Important symbols/configuration:** `InputClassTab`, `xf86MatchGroup`, negated matches (`NOMATCH_*`), `MATCH_IS_*`, token separator `|`.
- **Dependencies:** `xorg_list`, `xstrtokenize`, bool parser (`xf86getBoolValue`), option parser.
- **Integration role:** Populates `conf_inputclass_lst` for dynamic input matching policy.
- **Risks:** Print emits `IsKeyboard/IsPointer/...` while parser expects `MatchIsKeyboard/...`; round-trip compatibility risk. Free routine is static here (lifetime management depends on caller file coverage).
- **Study notes:** Match rules are multi-group, not a single flat string; negation is per-group.

### `sources/graphics/xserver/hw/xfree86/parser/Layout.c`
- **Purpose:** Parse/print/free/find/validate `Section "ServerLayout"` and wire screen/input/device references.
- **Important symbols/configuration:** `LayoutTab`, `AdjTab`, adjacency modes (`CONF_ADJ_*`), `xf86layoutAddInputDevices`, `AutoServerLayout`.
- **Dependencies:** `xf86findScreen`, `xf86findDevice`, `xf86findInput`, option APIs.
- **Integration role:** Connects parsed component lists into an active server layout graph.
- **Risks:** `xf86freeLayoutList` does not free inactive list/options/match-seat in shown code; likely leaks. `xf86layoutAddInputDevices` reuses existing identifier pointer instead of duplicating.
- **Study notes:** Validation both resolves pointers and auto-injects eligible input devices.

### `sources/graphics/xserver/hw/xfree86/parser/Module.c`
- **Purpose:** Parse/print/free `Section "Module"` and module load directives/subsections.
- **Important symbols/configuration:** `ModuleTab`, `SubModuleTab`, `xf86addNewLoadDirective`, load types (`XF86_LOAD_MODULE`, `XF86_LOAD_DRIVER`, `XF86_DISABLE_MODULE`).
- **Dependencies:** option parser for module suboptions.
- **Integration role:** Fills `conf_modules` load/disable directives.
- **Risks:** `xf86freeModules` shown does not free `load_opt` option lists for load directives (potential leak for subsection options).
- **Study notes:** Supports both simple `Load` lines and `SubSection`-scoped options.

### `sources/graphics/xserver/hw/xfree86/parser/Monitor.c`
- **Purpose:** Parse/print/free/find/validate `Monitor` and `Modes` sections including modelines/timing ranges.
- **Important symbols/configuration:** `MonitorTab`, `ModesTab`, `TimingTab`, `ModeTab`, `xf86parseModeLine`, `xf86parseVerboseMode`, `mon_hsync[]`, `mon_vrefresh[]`, `UseModes`.
- **Dependencies:** scanner/token tables, option parser, name resolution (`xf86findModes`).
- **Integration role:** Provides mode timing data consumed by `Screen` and later server mode setup.
- **Risks:** Complex token push/unget paths are error-prone; `Gamma` branch uses `xf86unGetToken(token)` after nested reads (token variable reuse is fragile). Free path does not show cleanup of `mon_modes_sect_lst`.
- **Study notes:** Two parallel mode syntaxes exist (`ModeLine` compact vs `Mode` verbose).

### `sources/graphics/xserver/hw/xfree86/parser/OutputClass.c`
- **Purpose:** Parse/print `Section "OutputClass"` for output/GPU driver matching.
- **Important symbols/configuration:** `OutputClassTab`, `match_driver` groups (`|` separator), optional repeated `ModulePath`.
- **Dependencies:** `xorg_list`, `xstrtokenize`, option parser.
- **Integration role:** Populates `conf_outputclass_lst` for per-output policy.
- **Risks:** Print function omits `ModulePath` and `Option` emission in shown code, so parse->write may lose data.
- **Study notes:** Similar pattern to `InputClass` but narrower match vocabulary.

### `sources/graphics/xserver/hw/xfree86/parser/Pointer.c`
- **Purpose:** Parse legacy `Section "Pointer"` into an implicit `InputDevice` record.
- **Important symbols/configuration:** `PointerTab`, `ZMapTab`, option remapping to modern names (`Protocol`, `Device`, `Emulate3Buttons`, etc.), implicit identifier/driver constants.
- **Dependencies:** option constructors and numeric-to-string helper (`xf86uLongToString`).
- **Integration role:** Backward-compat path: legacy pointer config lands in `conf_input_lst`.
- **Risks:** Legacy semantics (`AlwaysCore` ignored) may surprise users; relies on string option encoding for numeric values.
- **Study notes:** Useful bridge code showing config migration strategy inside parser.

### `sources/graphics/xserver/hw/xfree86/parser/Screen.c`
- **Purpose:** Parse/print/free/find/validate `Section "Screen"` and `SubSection "Display"`.
- **Important symbols/configuration:** `ScreenTab`, `DisplayTab`, `CONF_MAXGPUDEVICES`, `scrn_display_lst`, `scrn_adaptor_lst`, default depth/BPP fields.
- **Dependencies:** monitor/device/adaptor lookup functions, option parser.
- **Integration role:** Central binding between device(s), monitor, display modes, and adaptors.
- **Risks:** Parse allows missing referenced entities; failures deferred to validation. Adaptor forward-reference marker `va_fwdref` is stateful and can reject repeated use.
- **Study notes:** Supports old `Driver`-as-identifier compatibility (`scrn_obso_driver` path).

### `sources/graphics/xserver/hw/xfree86/parser/Vendor.c`
- **Purpose:** Parse/print/free `Section "Vendor"` and nested vendor subsections/options.
- **Important symbols/configuration:** `VendorTab`, `VendorSubTab`, `vnd_sub_lst`.
- **Dependencies:** option parser, list helper.
- **Integration role:** Stores vendor-specific option blocks in `conf_vendor_lst`.
- **Risks:** In `xf86parseVendorSubSection`, `if (xf86getSubToken(&(ptr->vs_comment)))` looks wrong (likely should compare to `STRING`), which can break identifier parsing. `xf86freeVendorList` frees only one node in shown implementation (list leak if multiple vendors).
- **Study notes:** Pay attention to subsection token checks; this file has suspicious correctness edges.

### `sources/graphics/xserver/hw/xfree86/parser/Video.c`
- **Purpose:** Parse/print/free/find `Section "VideoAdaptor"` and `SubSection "VideoPort"`.
- **Important symbols/configuration:** `VideoAdaptorTab`, `VideoPortTab`, required identifiers, nested per-port options.
- **Dependencies:** option parser and generic list support.
- **Integration role:** Builds `conf_videoadaptor_lst`; referenced by `Screen` validation.
- **Risks:** Standard manual memory ownership patterns; relies on strict subsection naming and token flow.
- **Study notes:** Straightforward nested-section parser with good structural symmetry.

### `sources/graphics/xserver/hw/xfree86/parser/configProcs.h`
- **Purpose:** Private cross-file function declarations for parser internals.
- **Important symbols/configuration:** parse/print/free/validate prototypes per section, scanner API (`xf86getToken`, `xf86parseError`, etc.), exported functions tagged `_X_EXPORT`.
- **Dependencies:** `Xfuncproto.h`, parser public types.
- **Integration role:** Contract tying all parser translation units together.
- **Risks:** Drift between prototypes and implementations can cause subtle ABI/API mismatches.
- **Study notes:** Good map of parser surface area and module boundaries.

### `sources/graphics/xserver/hw/xfree86/parser/meson.build`
- **Purpose:** Build recipe for parser static library and installed public headers.
- **Important symbols/configuration:** `srcs_xorg_parser`, `static_library('xorg_parser', ...)`, extra `c_args` with `DATADIR`, installs `xf86Parser.h`/`xf86Optrec.h`.
- **Dependencies:** `common_dep`, include dirs `inc`, `xorg_inc`.
- **Integration role:** Ensures parser is built as reusable static component.
- **Risks:** Omitted source here means feature silently missing at link time; compile-time `DATADIR` injects runtime search behavior.
- **Study notes:** Confirms this parser is intended as a linkable library, not just server-internal code.

### `sources/graphics/xserver/hw/xfree86/parser/read.c`
- **Purpose:** Top-level config reader/dispatcher plus global config allocation/free utilities.
- **Important symbols/configuration:** `xf86readConfigFile`, `TopLevelTab`, section dispatch chain, `xf86validateConfig`, list helpers (`xf86addListItem`, `xf86itemNotSublist`), `xf86allocateConfig`.
- **Dependencies:** all section parse functions + validation functions.
- **Integration role:** Entry point from opened token stream into populated `XF86ConfigRec`.
- **Risks:** `xf86freeConfig` (shown) does not free `conf_inputclass_lst`/`conf_outputclass_lst`; potential leaks. Dispatch chain is long and manual, so section-name regressions are easy.
- **Study notes:** Read this after `scan.c` to understand full read pipeline.

### `sources/graphics/xserver/hw/xfree86/parser/scan.c`
- **Purpose:** Lexer/tokenizer, config-file discovery/opening, section/error context, path-template substitution.
- **Important symbols/configuration:** global lexer state (`configBuf`, `configRBuf`, `pushToken`, `xf86_lex_val`), token readers (`xf86getToken`, `xf86getSubToken*`), path helpers (`xf86pathIsAbsolute/Safe`), template substitution (`%A/%R/%S/%X/%H/%E/%F/%G/%P/%C/%D`), config dir scan for `*.conf`.
- **Dependencies:** stdio/dirent/unistd, Xorg logging (`ErrorF`, `VErrorF`), compile-time paths (`PROJECTROOT`, `SYSCONFDIR`, `DATADIR`).
- **Integration role:** Front-end scanner used by all parser files; also manages multi-file config loading.
- **Risks:** Extensive global mutable state, non-reentrant; manual buffer growth and token pushback are delicate. Security-sensitive path handling depends on correct template/path checks.
- **Study notes:** Core for understanding parse errors and line/section/file reporting behavior.

### `sources/graphics/xserver/hw/xfree86/parser/write.c`
- **Purpose:** Serialize `XF86ConfigRec` back to config text.
- **Important symbols/configuration:** `doWriteConfigFile`, ordered section emission, `xf86writeConfigFile` privilege drop/restore with `seteuid`.
- **Dependencies:** all section print functions, POSIX uid APIs.
- **Integration role:** Completes round-trip parser (read/edit/write).
- **Risks:** Output fidelity depends on each section printer (missing fields there become write-time data loss). `seteuid` error handling logs but may still leave partial write outcomes.
- **Study notes:** Compare emitted order here with parser dispatch in `read.c` when checking round-trip equivalence.

### `sources/graphics/xserver/hw/xfree86/parser/xf86Optrec.h`
- **Purpose:** Public option-list API declarations shared between parser and modules.
- **Important symbols/configuration:** constructors/search/merge/free APIs (`xf86addNewOption`, `xf86findOptionValue`, `xf86optionListMerge`, etc.).
- **Dependencies:** `xf86Optionstr.h`, stdio/string, Xfuncproto export annotations.
- **Integration role:** Stable interface for option manipulation outside parser internals.
- **Risks:** Ownership conventions are pointer-based and implicit; misuse can double-free/leak.
- **Study notes:** Pair with `Flags.c` implementation to understand exact semantics.

### `sources/graphics/xserver/hw/xfree86/parser/xf86Parser.h`
- **Purpose:** Main public parser API + full config AST type definitions.
- **Important symbols/configuration:** all `XF86Conf*Rec` structs, limits (`CONF_MAX*`), flags (`XF86CONF_*`), public functions (`xf86readConfigFile`, `xf86writeConfigFile`, `xf86find*`, path helpers).
- **Dependencies:** `X11/Xdefs.h`, option API, `list.h`.
- **Integration role:** Contract consumed by server and external users linking `xorg_parser`.
- **Risks:** Many raw pointers and linked lists; lifecycle is manual and easy to misuse. Public structs expose internals, making ABI evolution hard.
- **Study notes:** Treat as schema of the config graph; use it to navigate section parser fields quickly.

