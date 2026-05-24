## `sources/gaming/wine/nls/c_863.nls`
- **Purpose:** Binary NLS codepage table for code page `863` (single-byte OEM/DOS mapping), used for byte↔Unicode conversion in Wine.
- **Important symbols/configuration:** Header decodes as `cp=863`, `MaximumCharacterSize=1`, default/trans default char fields are `0x003F ('?')`, header word size `13`. cp2uni block starts at word offset `13`; uni2cp offset marker is `515`. DBCS range count is `0` (SBCS path).
- **Concrete mapping signals:** e.g. `0x80->U+00C7`, `0xB0->U+2591`, `0xE0->U+03B1`, `0xFF->U+00A0`.
- **Dependencies:** Parsed by `init_codepage_table()` in `dlls/ntdll/locale_private.h`; loaded through `NtGetNlsSectionPtr(..., NLS_SECTION_CODEPAGE=11, ...)` and `RtlInitCodePageTable()` in `dlls/kernelbase/locale.c`.
- **Integration role:** Participates in `MultiByteToWideChar`, `WideCharToMultiByte`, `GetCPInfo(Ex)`, ACP/OEMCP flows once selected as active/system codepage.
- **Risks:** Opaque binary blob; tiny byte edits can silently corrupt offsets/tables. Wrong mappings propagate broadly to text I/O and UI conversion paths.
- **Study notes:** Parse with 16-bit words (little-endian) per `dlls/ntdll/locale_private.h` format comments; verify cp2uni/uni2cp offsets before trusting table contents.

## `sources/gaming/wine/nls/c_864.nls`
- **Purpose:** Binary NLS codepage table for code page `864` (single-byte OEM Arabic-oriented mapping).
- **Important symbols/configuration:** Same container shape as peers (`66594` bytes, header size `13`, `MaximumCharacterSize=1`, default `'?'`, uni2cp offset marker `515`, DBCS count `0`).
- **Concrete mapping signals:** e.g. `0x80->U+00B0`, `0xB0->U+0660`, `0xE0->U+0640`, `0xF0->U+FE7D`, `0xFF->U+F8C0` (includes Arabic forms/private-use style code points).
- **Dependencies:** Same NTDLL/kernelbase NLS pipeline as above; file is installed/listed with other codepages in `loader/wine.inf.in`.
- **Integration role:** Enables legacy CP864 conversions for APIs and components that request OEM/custom codepages.
- **Risks:** Mapping includes compatibility/presentation-form behavior that may not match modern Unicode expectations; regression risk is high if uni2cp table is altered without round-trip tests.
- **Study notes:** Compare against `c_863.nls`/`c_865.nls` at high-byte range (`0x80-0xFF`) to isolate semantic differences; structure is shared, payload is where behavior changes.

## `sources/gaming/wine/nls/c_865.nls`
- **Purpose:** Binary NLS codepage table for code page `865` (single-byte OEM Nordic/DOS mapping).
- **Important symbols/configuration:** Header fields mirror the same schema: `cp=865`, `MaximumCharacterSize=1`, default fallback `'?'`, cp2uni at word `13`, uni2cp offset `515`, DBCS disabled (`0` ranges).
- **Concrete mapping signals:** e.g. `0x80->U+00C7`, `0xA0->U+00E1`, `0xB0->U+2591`, `0xE0->U+03B1`, `0xFF->U+00A0`.
- **Dependencies:** Consumed by `RtlInitCodePageTable`/`get_codepage_table` and then all higher locale conversion APIs in kernelbase/kernel32.
- **Integration role:** One of the registered OEM codepage assets (`c_863.nls`, `c_864.nls`, `c_865.nls` listed together in `loader/wine.inf.in`), used when CP865 is requested or configured.
- **Risks:** Same binary-maintenance risk as other `.nls` files; incorrect uni2cp entries can create lossy/incorrect reverse conversions and hard-to-debug locale-specific failures.
- **Study notes:** For validation, test both directions (`mb->wc`, `wc->mb`) on representative bytes above `0x7F`; cp865 diverges from cp863 primarily in extended-byte assignments, not file layout.
