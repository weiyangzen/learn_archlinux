# Research: sources/gaming/wine/loader/wine_info.plist.in

Source group: `group-020300-db6d88da36dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/loader/Makefile.in`
- **Purpose:** Build recipe for Wine loader artifacts (`wine`, `wine_preloader`) plus packaging assets (`wine.desktop`, `wine.inf.in`, `wine_info.plist.in`).
- **Important symbols/config:** `PROGRAMS=$(WINELOADER_PROGRAMS)`, `UNIX_CFLAGS=-fPIE`, `preloader_EXTRADEFS=-fno-builtin`, per-target object/dependency/ldflags blocks (`wine_*`, `wine_preloader_*`).
- **Dependencies:** Build-system variables from higher-level Wine make infrastructure (`WINELOADER_DEPENDS`, `WINEPRELOADER_LDFLAGS`, `PTHREAD_LIBS`).
- **Integration role:** Connects loader C sources and metadata templates into installable binaries and runtime files.
- **Risks:** Heavy reliance on externally defined make variables; incorrect upstream flags can break loader/preloader ABI assumptions.
- **Study notes:** Confirm where `WINELOADER_PROGRAMS` and `HAVE_WINE_PRELOADER` are set when tracing platform-specific build paths.

## `sources/gaming/wine/loader/main.c`
- **Purpose:** Runtime entry for `wine`; reserves critical VA ranges when needed, locates/loads `ntdll.so`, and transfers control to `__wine_main`.
- **Important symbols/config:** `wine_main_preload_info` (exported), `init_reserved_areas()`, `get_self_exe()`, `try_dlopen()`, `main()`. Apple x86_64 path uses large zerofill sections to pre-reserve memory.
- **Dependencies:** `dlopen/dlsym/dlerror`, `mmap`, platform APIs (`sysctl`, `_NSGetExecutablePath`), `main.h` preload struct contract.
- **Integration role:** Bridge between OS process start and Wine userland (`ntdll` startup); consumes preloader-provided reservation info when available.
- **Risks:** Hardcoded address ranges are platform-sensitive; path-based `dlopen` fallback can fail in nonstandard install layouts; startup errors are fatal.
- **Study notes:** Track two boot paths: with preloader (`wine_main_preload_info` injected) vs. Apple x86_64 fallback reservation in-process.

## `sources/gaming/wine/loader/main.h`
- **Purpose:** Shared definition for preload reservation ranges.
- **Important symbols/config:** `struct wine_preload_info { void *addr; size_t size; }`.
- **Dependencies:** `size_t` from included standard headers in consumers.
- **Integration role:** ABI contract between loader main binary and preloader binaries.
- **Risks:** Struct layout stability is critical across compilation units/architectures.
- **Study notes:** Any change here requires coordinated updates in both `main.c` and preloader sources.

## `sources/gaming/wine/loader/preloader.c`
- **Purpose:** Linux-only custom ELF preloader that reserves Wine-critical virtual address ranges, loads the target binary + ELF interpreter, rewrites auxv/stack, then jumps into loader.
- **Important symbols/config:** `preload_info[]`, arch-specific `_start` and syscall shims, `map_so_lib()`, `find_symbol()`, `preload_reserve()`, `set_auxiliary_values()`, `wld_start()`, `WINEPRELOADRESERVE` parsing.
- **Dependencies:** Linux ELF/auxv conventions, direct syscall numbers per arch (`i386/x86_64/aarch64/arm`), `wine/asm.h`, no libc startup (`-nostartfiles -nodefaultlibs` assumptions).
- **Integration role:** Executes before normal Wine loader to enforce memory layout guarantees and export reservation table into `wine_main_preload_info`.
- **Risks:** Extremely architecture- and kernel-behavior-sensitive; fixed-address mappings can fail under stricter VA policies; manual stack/auxv surgery is brittle; private symbol lookup in loaded binary is critical path.
- **Study notes:** Read `wld_start()` end-to-end first; it is the control-plane function coordinating reservation, ELF mapping, auxv patching, argv rewrite, and handoff.

## `sources/gaming/wine/loader/preloader_mac.c`
- **Purpose:** macOS preloader variant performing early VA reservation, dynamic loading of Wine binary, entrypoint extraction (Mach-O), stack/program-vars fixups, and control transfer.
- **Important symbols/config:** `zerofill_sections`, `preload_info[]`, `ProgramVars`/`__program_vars` section, arch `start` stubs, `get_entry_point()`, `map_region()`, `fixup_stack()`, `set_program_vars()`, `wld_start()`.
- **Dependencies:** Mach-O headers/load commands, dyld lookup hooks (`_dyld_func_lookup`), `dlopen/dlsym/dladdr` indirection, raw syscalls.
- **Integration role:** macOS counterpart to Linux preloader; ensures Wine gets reserved memory and correct process argument/environment metadata across dyld/runtime differences.
- **Risks:** Depends on dyld behavior and private interfaces that vary across macOS releases; mapping failures degrade guarantees; compatibility hacks (`__program_vars`) indicate fragile OS-version interactions.
- **Study notes:** Focus on Monterey+/Sonoma compatibility comments and the `__program_vars` + `set_program_vars()` path for why runtime vars are explicitly repaired.

## `sources/gaming/wine/loader/wine.desktop`
- **Purpose:** Desktop entry for launching Windows executables via Wine from Linux desktop environments.
- **Important symbols/config:** `Exec=wine start /unix %f`, MIME associations for `.exe/.msi/.lnk/.bat` and WinURL, `NoDisplay=true`, localized `Name[...]`.
- **Dependencies:** Freedesktop desktop entry + MIME systems, installed `wine` launcher and icon.
- **Integration role:** User-facing integration layer enabling “Open with Wine” flows.
- **Risks:** Broad MIME claim can conflict with other handlers; hidden entry (`NoDisplay`) may make discoverability/debugging harder.
- **Study notes:** Check downstream packaging overrides for MIME defaults and visibility policy.

## `sources/gaming/wine/loader/wine.inf.in`
- **Purpose:** Core setup INF template for initializing Wine’s Windows-like registry/files/services/fake DLL layout across architectures and WoW64 modes.
- **Important symbols/config:** Install phases (`PreInstall`, `BaseInstall`, `DefaultInstall*`, `Wow64Install*`), massive `AddReg` trees, `WineFakeDlls` sections, `RegisterDllsSection`, service definitions, `DestinationDirs`, version/product identity keys.
- **Dependencies:** SetupAPI-style INF processing (`InstallHinfSection`), Wine-specific INF extensions (`WineFakeDlls`), presence of many Wine DLL/EXE/sys assets and NLS/WinMD payloads.
- **Integration role:** Foundational bootstrap of a Wine prefix/system image; establishes compatibility-critical registry defaults and service scaffolding.
- **Risks:** Very large, order-sensitive config surface (notably fake DLL and registration order); static Windows-version claims may impact app compatibility heuristics; arch-specific branches can drift.
- **Study notes:** Treat as policy data, not code: map by section family (registry baseline, fake DLL provisioning, services, versioning, Wow64 links) before editing.

## `sources/gaming/wine/loader/wine_info.plist.in`
- **Purpose:** macOS app bundle plist template for Wine loader app packaging.
- **Important symbols/config:** `CFBundleExecutable=wine`, `CFBundleIdentifier=org.winehq.wine`, version placeholders `@PACKAGE_VERSION@`, `NSPrincipalClass=WineApplication`, `LSUIElement=1`.
- **Dependencies:** Build-time substitution for `@PACKAGE_VERSION@`; macOS LaunchServices/Bundle metadata handling.
- **Integration role:** Enables proper app-bundle identity and launch behavior on macOS.
- **Risks:** `LSUIElement=1` suppresses normal UI presence (menu/Dock expectations); bundle ID collisions possible across parallel installs.
- **Study notes:** Verify packaging scripts that consume this template and how `WineApplication` principal class is provided at runtime.

