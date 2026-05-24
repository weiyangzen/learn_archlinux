# Research: sources/gaming/wine/dlls/mfmp4srcsnk/mfmp4srcsnk.spec

Source group: `group-019015-4e0db2ce3210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mfmp4srcsnk/Makefile.in`
- **Purpose**: Defines how `mfmp4srcsnk.dll` is built in Wine.
- **Important symbols/configuration**:
  - `MODULE = mfmp4srcsnk.dll`
  - `PARENTSRC = ../mfsrcsnk` (shared parent source tree/config)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when available)
  - `SOURCES`: `media_sink.c`, `media_source.c`, `mfmp4srcsnk.c`, `mfmp4srcsnk.idl`, `mfmp4srcsnk.rc`
- **Dependencies**: `advapi32`, `ole32`, `mfplat`, `mfuuid`, `uuid`, `winedmo`.
- **Integration role**: Build glue for Media Foundation MP4 source/sink components and COM registration artifacts.
- **Risks**:
  - `--prefer-native` can mask Wine implementation differences during testing.
  - Tight coupling to `../mfsrcsnk` can hide where behavior actually lives.
- **Study notes**: If behavior is unclear, inspect `media_source.c`/`media_sink.c` first; this file mostly expresses linkage and composition.

## FILE: `sources/gaming/wine/dlls/mfmp4srcsnk/mfmp4srcsnk.c`
- **Purpose**: Implements COM class-object dispatch via `DllGetClassObject`.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(mfplat)`
  - `DllGetClassObject(REFCLSID clsid, REFIID riid, void **out)`
  - CLSID routes:
    - `CLSID_MPEG4ByteStreamHandlerPlugin` -> `mpeg4_byte_stream_plugin_factory`
    - `CLSID_MFMP3SinkClassFactory` -> `mp3_sink_class_factory`
    - `CLSID_MFMPEG4SinkClassFactory` -> `mpeg4_sink_class_factory`
- **Dependencies**:
  - COM helpers (`IClassFactory_QueryInterface`, GUID comparison)
  - Symbols from `media_source.h` (factory objects/pointers)
- **Integration role**: Central activation point used by COM to instantiate byte-stream handler and sink factory classes.
- **Risks**:
  - Unknown CLSIDs only log `FIXME` and return `CLASS_E_CLASSNOTAVAILABLE`; missing registration or GUID mismatch fails activation silently at higher layers.
  - Correctness depends on external factory symbol initialization.
- **Study notes**: Map these CLSIDs against `.idl` and `.rgs` to verify activation and registration alignment.

## FILE: `sources/gaming/wine/dlls/mfmp4srcsnk/mfmp4srcsnk.idl`
- **Purpose**: Declares COM coclasses and GUIDs for this DLL.
- **Important symbols/configuration**:
  - `MPEG4ByteStreamHandlerPlugin`  
    - UUID: `271c3902-6095-4c45-a22f-20091816ee9e`
    - Helpstring: `"MPEG4 Byte Stream Handler"`
  - `MFMP3SinkClassFactory`  
    - UUID: `11275a82-5e5a-47fd-a01c-3683c12fb196`
  - `MFMPEG4SinkClassFactory`  
    - UUID: `a22c4fc7-6e91-4e1d-89e9-53b2667b72ba`
  - All are `threading(both)`.
  - `#pragma makedep register` indicates registration-related build dependency.
- **Dependencies**: MIDL/IDL toolchain, COM registration path.
- **Integration role**: Canonical GUID/source-of-truth used by activation (`DllGetClassObject`) and registry mapping.
- **Risks**:
  - GUID drift between IDL, C code, and `.rgs` would break runtime activation.
  - `threading(both)` implies thread-safe factory behavior is expected.
- **Study notes**: Treat this as contract metadata; verify all GUID consumers match exactly.

## FILE: `sources/gaming/wine/dlls/mfmp4srcsnk/mfmp4srcsnk.rc`
- **Purpose**: Resource script embedding registration instructions.
- **Important symbols/configuration**:
  - `LANGUAGE LANG_NEUTRAL, SUBLANG_NEUTRAL`
  - `1 WINE_REGISTRY mfmp4srcsnk.rgs`
  - `@makedep: mfmp4srcsnk.rgs` ties build dependency to registry script.
- **Dependencies**: Wine resource/registry resource processing.
- **Integration role**: Bridges compiled DLL and registry entries used by `DllRegisterServer`/`DllUnregisterServer`.
- **Risks**: If `.rgs` is wrong, registration succeeds structurally but runtime lookup may fail semantically.
- **Study notes**: Registration behavior is defined in `.rgs`; `.rc` is just the embedding hook.

## FILE: `sources/gaming/wine/dlls/mfmp4srcsnk/mfmp4srcsnk.rgs`
- **Purpose**: Declares Media Foundation ByteStreamHandler registry mappings for MP4-family extensions/MIME types.
- **Important symbols/configuration**:
  - Root: `HKLM\Software\Microsoft\Windows Media Foundation\ByteStreamHandlers`
  - Maps many keys (e.g., `.mp4`, `.mov`, `.m4a`, `video/mp4`, `audio/mp4`) to CLSID  
    `{271c3902-6095-4c45-a22f-20091816ee9e}` with label `"MPEG4 Byte Stream Handler"`.
- **Dependencies**: Windows Media Foundation registry lookup conventions.
- **Integration role**: Enables format-to-handler resolution so MF selects this plugin for MP4/3GP-related content.
- **Risks**:
  - Coverage gaps for unlisted extensions/MIME aliases can cause handler non-selection.
  - Any typo in key names or CLSID string breaks association.
  - Machine-wide `HKLM` scope can have precedence/permission implications.
- **Study notes**: This file is the functional dispatch table for source-side format recognition.

## FILE: `sources/gaming/wine/dlls/mfmp4srcsnk/mfmp4srcsnk.spec`
- **Purpose**: Defines exported DLL entry points for Wine.
- **Important symbols/configuration**:
  - Private stdcall exports:
    - `DllGetClassObject(ptr ptr ptr)`
    - `DllRegisterServer()`
    - `DllUnregisterServer()`
- **Dependencies**: Wine loader/export mechanism; COM registration flow.
- **Integration role**: Makes COM activation and registration entry points callable while keeping them non-public API (`-private`).
- **Risks**:
  - Signature mismatch between implementation and `.spec` would cause runtime failures.
  - Missing required exports would break COM registration/activation entirely.
- **Study notes**: Quick sanity check file when diagnosing “class not available” or registration failures.

