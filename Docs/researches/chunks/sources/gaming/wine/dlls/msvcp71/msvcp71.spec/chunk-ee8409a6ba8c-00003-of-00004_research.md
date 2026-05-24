### `sources/gaming/wine/dlls/msvcp71/msvcp71.spec` (chunk 3/4)

- **Purpose**
  - This chunk is an ABI/export map for `msvcp71`: it binds many mangled MSVC STL symbols to Wine implementation entrypoints (or stubs/extern data), especially for iostream/locale/string/numeric APIs.

- **Important symbols/configuration**
  - Heavy use of per-arch export variants: `-arch=arm`, `-arch=i386`, `-arch=win64`, plus some `win32`-only forms.
  - Calling convention and ABI markers are explicit: `cdecl`, `thiscall`, `-ret64`.
  - Repeated char-type families are present for `D`, `G`, `_W` variants (char/short-or-wide/wchar-style symbol families).
  - Large functional groups in this chunk:
    - locale facets: `num_get`, `num_put`, `time_get`, `time_put`, `ctype`, `collate`, `codecvt`, `numpunct`
    - iostream/core state: `basic_istream`, `basic_ostream`, `basic_streambuf`, `basic_filebuf`, `ios_base`
    - string/traits: `basic_string::*` (`find*`, `insert`, `erase`, `length`, `max_size`, `push_back`), `char_traits::*`
    - numeric limits/constants: `min/max/epsilon/infinity/quiet_NaN`, plus exported flags (`is_signed`, `radix`, etc.)
  - Many `@ stub` entries indicate declared-but-unimplemented exports.
  - `@ extern` entries export data symbols (`locale::id` objects, numeric trait flags, `npos` constants).
  - `# extern ...` commented lines show intentionally disabled/omitted exports in this file.

- **Dependencies**
  - Depends on corresponding implementation symbols (e.g., `num_put_char_put_long`, `basic_istream_char_getline`, `codecvt_char_in`) defined elsewhere in Wine’s `msvcp71` sources.
  - Depends on ABI-correct mangled names and calling conventions matching MSVC 7.1 expectations across architectures.
  - Depends on locale/iostream/string internals being layout-compatible enough for Windows binaries.

- **Integration role**
  - Acts as the compatibility contract layer between Windows binaries importing `msvcp71.dll` and Wine’s internal runtime implementations.
  - Ensures symbol-level parity for STL-heavy game/application code using streams, locale, and string operations.

- **Risks**
  - **Stubbed exports** can cause runtime failures or subtle behavior gaps in locale/money/messages facets.
  - **ABI drift risk**: wrong calling convention, return width (`-ret64`), or mangled name mismatch can break calls silently/crash.
  - **Arch parity risk**: incomplete coverage across arm/i386/win64 may produce architecture-specific regressions.
  - **Data symbol accuracy risk** (`extern` constants/ids): mismatched values can corrupt facet lookup or numeric behavior.

- **Study notes**
  - Verify one representative API across all char families and all arches (example: `num_get::get`, `time_put::put`) to confirm consistency.
  - Prioritize auditing `@ stub` groups that are commonly hit by real apps (`messages`, `money_*`, `_Mpunct` formatting members).
  - Cross-check commented-out `# extern` lines against native `msvcp71` export expectations to identify intentional vs missing coverage.
