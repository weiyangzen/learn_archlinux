# Research: sources/gaming/wine/dlls/xaudio2_9/xaudio2_9.spec

Source group: `group-019892-29ea2e9adf72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/xaudio2_9/Makefile.in`

**Purpose**
- Build definition for Wine’s `xaudio2_9.dll`, wiring the XAudio2 v2.9-flavored module to shared implementation files.

**Important symbols / configuration**
- `EXTRADEFS = -DXAUDIO2_VER=9`: compile-time version switch; likely gates API/behavior differences in shared sources.
- `MODULE = xaudio2_9.dll`: target PE DLL identity.
- `PARENTSRC = ../xaudio2_7`: indicates code reuse from `xaudio2_7` tree rather than a fully standalone v2.9 source set.
- `VER_PRODUCTVERSION = 10,0,19041,1`: Windows-style product version metadata aligned with newer Windows builds.
- `SOURCES`: core implementation units:
  - 3D audio path (`x3daudio.c`)
  - effect/APO handling (`xapo.c`, `xapofx.c`)
  - allocator/runtime support (`xaudio_allocator.c`)
  - COM/interface defs (`xaudio_classes.idl`)
  - DLL entry/exports glue (`xaudio_dll.c`)

**Dependencies**
- `IMPORTS = $(FAUDIO_PE_LIBS) advapi32 ole32 user32 uuid`
  - Strong dependency on FAudio compatibility layer (`FAUDIO_PE_LIBS` / `FAUDIO_PE_CFLAGS`).
  - Windows subsystem DLL imports for COM/system integration (`ole32`, `uuid`, plus `advapi32`, `user32`).

**Integration role**
- Acts as the build bridge that adapts common XAudio code (from parent source) into a versioned DLL variant with the right ABI identity and metadata.

**Risks**
- Version macro mismatch (`XAUDIO2_VER`) can silently alter ABI/behavior.
- Tight coupling to shared parent source may introduce regressions when `xaudio2_7` internals change.
- FAudio flag/library drift can break build/runtime compatibility.

**Study notes**
- Compare with neighboring `xaudio2_*` Makefiles to map what is version-specific vs shared.
- Trace `#if XAUDIO2_VER` usage in listed sources to identify real v2.9 behavior deltas.

---

### FILE: `sources/gaming/wine/dlls/xaudio2_9/xaudio2_9.spec`

**Purpose**
- Defines exported entry points (by ordinal + calling convention) for `xaudio2_9.dll`, i.e., the external ABI contract Wine presents.

**Important symbols / configuration**
- Export table includes:
  1. `XAudio2Create(ptr long long)` (`stdcall`)
  2. `CreateAudioReverb(ptr)` (`stdcall`)
  3. `CreateAudioVolumeMeter(ptr)` (`stdcall`)
  4. `CreateFX(ptr ptr ptr long)` (`cdecl`)
  5. `X3DAudioCalculate(ptr ptr ptr long ptr)` (`cdecl`)
  6. `X3DAudioInitialize(long float ptr)` (`cdecl`)
  7. `XAudio2CreateWithVersionInfo(ptr long long long)` (`stdcall`)
- Mixed calling conventions (`stdcall` and `cdecl`) are explicit and ABI-critical.
- `-ordinal` means consumers may bind by ordinal, so numbering stability matters.

**Dependencies**
- Runtime implementations must match signatures exactly in compiled sources.
- Indirectly depends on X3DAudio/XAPO/FAudio-backed internals for behavior.

**Integration role**
- ABI-facing layer connecting Windows app expectations to Wine’s internal implementations; key for compatibility with games/middleware that load specific XAudio2_9 exports.

**Risks**
- Any signature/calling-convention mismatch can cause stack corruption or hard-to-debug crashes.
- Ordinal changes/removals are high-risk compatibility breaks.
- `CreateFX`/X3DAudio exports are common interop points with third-party audio middleware; subtle behavior mismatches can surface as audio glitches.

**Study notes**
- Verify corresponding implementation prototypes in source/IDL headers align exactly with spec.
- Cross-check against native `xaudio2_9` export set to confirm no missing aliases or ordinals.

