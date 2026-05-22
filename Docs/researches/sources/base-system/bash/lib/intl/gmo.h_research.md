# Research: sources/base-system/bash/lib/intl/gmo.h
- Purpose: Defines GNU `.mo` binary catalog file format constants and on-disk structs.
- Important symbols/config: `_MAGIC`, `_MAGIC_SWAPPED`, `MO_REVISION_NUMBER*`; typedef `nls_uint32`; structs `mo_file_header`, `string_desc`, `sysdep_segment`, `sysdep_string`.
- Dependencies: `<limits.h>` and integer-width assumptions.
- Integration role: Shared binary layout contract consumed by `loadmsgcat.c` parser/loader.
- Risks: Endianness and width assumptions are critical; corrupted catalogs can exploit parser bugs if validations are incomplete.
- Study notes: Minor revision 1 adds sysdep segments/strings beyond classic gettext format.
