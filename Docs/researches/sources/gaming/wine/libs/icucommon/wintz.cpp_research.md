# Research: sources/gaming/wine/libs/icucommon/wintz.cpp

Source group: `group-020087-04965334b728`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/wintz.cpp`

**Purpose**
Implements Windows-to-ICU timezone detection (`uprv_detectWindowsTimeZone`) for Win32 ICU builds. It resolves the current Windows timezone, then maps it to an ICU/Olson ID via ICU resource data (`windowsZones`).

**Important symbols / configuration**
- `uprv_detectWindowsTimeZone()`: main exported C API function returning heap-allocated `char*` timezone ID or `nullptr`.
- Compile gates:
  - `#if U_PLATFORM_USES_ONLY_WIN32_API` (file active only on Win32 API platforms).
  - `#if U_PLATFORM_HAS_WINUWP_API == 0/1` (registry fallback unavailable on UWP).
- Constants:
  - `WINDOWS_TIMEZONES_REG_KEY_PATH` (registry timezone root).
  - `WINDOWS_MAX_REG_KEY_LENGTH` (256 for key-name buffer).
- Fallback struct:
  - `REG_TZI_FORMAT` mirrors registry `TZI` binary layout (Bias + DST transition SYSTEMTIME fields).

**Core logic flow**
1. Call `GetDynamicTimeZoneInformation`.
2. If Windows “DST disabled” pattern is detected, return fixed-offset `Etc/UTC` or `Etc/GMT±H` (POSIX-sign semantics handled carefully).
3. If `TimeZoneKeyName` is empty (common in some RDP/TS scenarios), fallback scans timezone registry keys, matching localized `Std` name plus `TZI` bias/transition fields.
4. Convert Windows TZ key name (`WCHAR*`) to invariant `CharString`.
5. Lookup ICU mapping in `windowsZones/mapTimezones/<WindowsKey>`.
6. Pick region-specific mapping via `GetUserGeoID` + `GetGeoInfoW(GEO_ISO2)`; fallback to `"001"`.
7. Return first TZ in space-delimited list.

**Dependencies**
- Win32 APIs: `GetDynamicTimeZoneInformation`, `GetUserGeoID`, `GetGeoInfoW`, registry APIs (`RegOpenKeyExW`, `RegEnumKeyExW`, `RegQueryValueExW`, `RegCloseKey`).
- ICU internals/APIs: `CharString`, `UnicodeString`, `StackUResourceBundle`, `ures_*`, `UErrorCode`.
- ICU utility funcs/macros: `uprv_memset`, `uprv_memcmp`, `uprv_strdup`, `UPRV_LENGTHOF`.

**Integration role**
Provides platform-specific timezone detection glue used by ICU common layer when running on Windows. It bridges OS timezone identity to ICU canonical timezone IDs required by ICU date/time formatting and zone handling.

**Risks / edge cases**
- Localized-name mismatch in RDP fallback (client/server language differences) can fail detection.
- Fixed-offset path only supports whole-hour offsets when DST disabled (`Bias % 60 == 0` check).
- Registry fallback returns `nullptr` on many intermediate failures (strict fail-fast behavior).
- Returns heap memory (`uprv_strdup` / `cloneData`) requiring caller-side lifetime discipline.
- Mapping depends on `windowsZones` resource availability and key consistency.

**Study notes**
- DST-disabled branch is intentionally aligned with Windows Control Panel behavior; worth preserving during refactors.
- Sign handling for `Etc/GMT` is subtle; comments correctly explain why `Bias` is not negated.
- Registry fallback correctness hinges on matching both localized name and `TZI` transition metadata, not name alone.

---

## `sources/gaming/wine/libs/icucommon/wintz.h`

**Purpose**
Declares the Windows timezone detection API used by ICU common code on Win32-only builds.

**Important symbols / configuration**
- Include guard: `__WINTZ`.
- Compile gate: `#if U_PLATFORM_USES_ONLY_WIN32_API`.
- Forward declaration: `_TIME_ZONE_INFORMATION` (Windows type forward-declared in C API block).
- Exported function:
  - `U_CAPI const char* U_EXPORT2 uprv_detectWindowsTimeZone();`

**Dependencies**
- ICU base types/macros via `unicode/utypes.h`.
- No direct Windows header dependency in this header (keeps interface light).

**Integration role**
Public/internal declaration point linking callers to `wintz.cpp` implementation while keeping platform scoping explicit.

**Risks / edge cases**
- Function contract implies nullable return and heap-allocated string ownership expectations; misuse can leak or crash if caller assumptions differ.
- Build visibility is platform-gated; non-Windows code must not rely on symbol presence.

**Study notes**
- Header is intentionally minimal; platform-heavy details stay in `.cpp`.
- Good separation: avoids pulling Windows headers into broader ICU translation units.

