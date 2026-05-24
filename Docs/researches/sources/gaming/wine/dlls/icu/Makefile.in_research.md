# Research: sources/gaming/wine/dlls/icu/Makefile.in

Source group: `group-018893-fef8a613c25b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/icu/Makefile.in`
- **Purpose:** Build definition for Wine’s `icu.dll` module and its import library.
- **Important symbols/config:**
  - `MODULE = icu.dll`: output DLL name.
  - `IMPORTLIB = icu`: creates the import lib consumers link against.
  - `IMPORTS = $(ICUI18N_PE_LIBS) $(ICUCOMMON_PE_LIBS) $(CXX_PE_LIBS) advapi32`: links against ICU i18n/common PE libs, C++ runtime PE libs, and Win32 `advapi32`.
- **Dependencies:** Strong dependency on ICU-provided PE import libs and C++ runtime availability in Wine’s build environment.
- **Integration role:** This file wires Wine’s ICU-facing shim DLL into the wider Wine build/link graph.
- **Risks:**
  - Misconfigured ICU/C++ PE lib variables will break link or runtime symbol resolution.
  - Any ABI mismatch between imported ICU libs and exported `icu.spec` signatures can cause hard-to-debug runtime failures.
- **Study notes:** Track where `ICUI18N_PE_LIBS`/`ICUCOMMON_PE_LIBS` are defined to confirm exact ICU version and binary source.

## FILE: `sources/gaming/wine/dlls/icu/icu.spec`
- **Purpose:** Export table contract for `icu.dll`; defines which symbols Wine exposes and with what calling convention.
- **Important symbols/config:**
  - `@ stub ...`: explicitly unimplemented exports (`CloseDefaultICUGroupingLetters`, `GetDefaultICUGroupingLetters`, `GetICUGroupingLetter`, `Sort*`).
  - `@ cdecl ...`: very large set of ICU C API exports, spanning Unicode core (`u_*`), bidi (`ubidi_*`), break iterators (`ubrk_*`), calendars (`ucal_*`), converters (`ucnv_*`), collation (`ucol_*`), regex (`uregex_*`), sets (`uset_*`), spoof/security (`uspoof_*`), text (`utext_*`), transliteration (`utrans_*`), etc.
  - `@ varargs ...`: vararg-sensitive APIs (`u_formatMessage`, `umsg_format`, etc.) that are ABI-fragile if declared incorrectly.
- **Dependencies:** Depends on underlying ICU libraries actually providing compatible implementations for this wide API surface.
- **Integration role:** Acts as Wine’s ICU ABI boundary so Windows-targeted software can resolve expected ICU exports through Wine.
- **Risks:**
  - Stubbed exports can cause feature gaps or app-specific failures when those functions are called.
  - Signature drift (especially `varargs` and pointer/length params) can lead to stack corruption or incorrect marshaling.
  - Large manually maintained export surface is prone to omissions/version skew against upstream ICU/Windows expectations.
- **Study notes:**
  - Audit which exports are backed by real implementations vs forwarding/wrappers elsewhere in `dlls/icu`.
  - Prioritize testing call paths touching stubbed `Sort*`/grouping-letter APIs.
  - Compare this export set against the target ICU version baseline used by the build macros in `Makefile.in`.

