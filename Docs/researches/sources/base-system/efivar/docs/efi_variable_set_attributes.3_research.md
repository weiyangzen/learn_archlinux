# Research: sources/base-system/efivar/docs/efi_variable_set_attributes.3

Source group: `group-001999-b954e6f7543b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/efivar/docs/.gitignore`
- **Purpose:** Ignores generated manpage outputs `efisecdb.1` and `sbchooser.1`.
- **Important symbols/config:** Two explicit filename patterns (not wildcards), implying only these outputs are generated in-tree.
- **Dependencies/integration:** Tied to doc build flow where `.1` files are produced from `.mdoc` sources.
- **Risks/study notes:** If new generated docs are added and not ignored, repo noise appears; if committed files are expected, this ignore could hide accidental local edits.

### `sources/base-system/efivar/docs/Makefile`
- **Purpose:** Builds and installs manpages for CLI tools (`man1`) and libefivar APIs (`man3`).
- **Important symbols/config:** `MAN1TARGETS`, `MAN3TARGETS`, `install` target copies to `$(DESTDIR)/$(MANDIR)/man{1,3}`; `clean` only removes `efisecdb.1` and `sbchooser.1`.
- **Dependencies:** Includes project-wide make fragments from `$(TOPDIR)/src/include/*.mk` (deprecated/version/rules/defaults), and includes `rules.mk` twice.
- **Integration role:** Central docs packaging entrypoint for distro/system install of all documented interfaces.
- **Risks/study notes:** Duplicate `rules.mk` include may be harmless or accidental; clean target does not cover man3 artifacts (likely because most are source `.3` files, not generated).

### `sources/base-system/efivar/docs/efi_append_variable.3`
- **Purpose:** Alias manpage entry for `efi_append_variable(3)`.
- **Important symbols/config:** Roff include `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Fully depends on `efi_get_variable.3` for content; enables separate function lookup names.
- **Risks/study notes:** Broken if target page path/name changes.

### `sources/base-system/efivar/docs/efi_del_variable.3`
- **Purpose:** Alias entry for `efi_del_variable(3)`.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Shares canonical variable-API documentation.
- **Risks/study notes:** Target-manpage coupling is strict.

### `sources/base-system/efivar/docs/efi_get_next_variable_name.3`
- **Purpose:** Alias entry for iterator API.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Routed to consolidated variable API manpage.
- **Risks/study notes:** Any drift in canonical page impacts this entry instantly.

### `sources/base-system/efivar/docs/efi_get_variable.3`
- **Purpose:** Canonical manpage for core UEFI variable APIs (query/set/delete/iterate + GUID/name conversions).
- **Important symbols/config:** Documents signatures for `efi_get_variable`, `efi_set_variable`, `efi_append_variable`, `efi_get_next_variable_name`, conversion helpers, and return/error semantics (`errno` usage).
- **Dependencies:** Requires `<efivar.h>` and libc memory management (`free()` for allocated buffers).
- **Integration role:** Primary ABI usage contract for libefivar callers; many other `.3` pages alias to this file.
- **Risks/study notes:** Memory ownership is easy to misuse (`data` allocation expectations); return conventions vary (`efi_get_next_variable_name` returns `0/1/-1` unlike typical `0/-1`), so wrapper code must normalize.

### `sources/base-system/efivar/docs/efi_get_variable_attributes.3`
- **Purpose:** Alias for attribute-query API docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Uses consolidated variable API documentation.
- **Risks/study notes:** None beyond include-target coupling.

### `sources/base-system/efivar/docs/efi_get_variable_size.3`
- **Purpose:** Alias for size-query API docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Reuses canonical variable manpage.
- **Risks/study notes:** Include path fragility if manpage layout changes.

### `sources/base-system/efivar/docs/efi_guid_to_id_guid.3`
- **Purpose:** Alias for GUID-to-`{ID GUID}` conversion docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Points to shared conversion documentation.
- **Risks/study notes:** Semantics changes must occur in canonical page only.

### `sources/base-system/efivar/docs/efi_guid_to_name.3`
- **Purpose:** Alias for GUID-to-name mapping docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Uses shared API reference content.
- **Risks/study notes:** Same target dependency risk.

### `sources/base-system/efivar/docs/efi_guid_to_str.3`
- **Purpose:** Alias for GUID string formatting API docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Delegates content to canonical page.
- **Risks/study notes:** Caller allocation semantics are only described in target; readers must reach that page.

### `sources/base-system/efivar/docs/efi_guid_to_symbol.3`
- **Purpose:** Alias for GUID-to-symbol conversion docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Shared with main variable/GUID API docs.
- **Risks/study notes:** None beyond alias dependency.

### `sources/base-system/efivar/docs/efi_id_guid_to_guid.3`
- **Purpose:** Alias for parsing `{ID GUID}` back to binary GUID.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Content sourced from canonical API page.
- **Risks/study notes:** Strict reference dependency.

### `sources/base-system/efivar/docs/efi_name_to_guid.3`
- **Purpose:** Alias for name-to-GUID mapping docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Shares core variable/GUID documentation.
- **Risks/study notes:** Alias maintenance tied to target filename.

### `sources/base-system/efivar/docs/efi_set_variable.3`
- **Purpose:** Alias for variable set/write API docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Reuses canonical contract.
- **Risks/study notes:** `mode` behavior nuances are only in target page.

### `sources/base-system/efivar/docs/efi_str_to_guid.3`
- **Purpose:** Alias for GUID parsing API docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Shared with consolidated GUID helper docs.
- **Risks/study notes:** Parsing error semantics depend on canonical page.

### `sources/base-system/efivar/docs/efi_symbol_to_guid.3`
- **Purpose:** Alias for symbol-to-GUID mapping docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Relies on canonical variable/GUID docs.
- **Risks/study notes:** None beyond `.so` indirection risk.

### `sources/base-system/efivar/docs/efi_variable_alloc.3`
- **Purpose:** Alias for object-allocation helper docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Depends on the `efi_variable_t` API reference.
- **Risks/study notes:** Consumers must inspect target for ownership rules.

### `sources/base-system/efivar/docs/efi_variable_export.3`
- **Purpose:** Alias for marshalling/export helper docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Consolidated under opaque-object API page.
- **Risks/study notes:** Buffer sizing/deficiency behavior only documented in target.

### `sources/base-system/efivar/docs/efi_variable_free.3`
- **Purpose:** Alias for deallocation helper docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Shares central `efi_variable_t` semantics.
- **Risks/study notes:** `free_data` implications require careful reading in target page.

### `sources/base-system/efivar/docs/efi_variable_get_attributes.3`
- **Purpose:** Alias for attribute getter docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Part of opaque variable accessor set.
- **Risks/study notes:** Error behavior (`ENOENT`) described only in canonical doc.

### `sources/base-system/efivar/docs/efi_variable_get_data.3`
- **Purpose:** Alias for data getter docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Uses shared accessor semantics.
- **Risks/study notes:** No automatic memory management; easy misuse if caller assumes ownership transfer.

### `sources/base-system/efivar/docs/efi_variable_get_guid.3`
- **Purpose:** Alias for GUID getter docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Routed to object API reference.
- **Risks/study notes:** Pointer lifetime tied to object state.

### `sources/base-system/efivar/docs/efi_variable_get_name.3`
- **Purpose:** Alias for name getter docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Shares canonical accessor documentation.
- **Risks/study notes:** Returned pointer ownership nuances depend on prior set/import behavior.

### `sources/base-system/efivar/docs/efi_variable_import.3`
- **Purpose:** Alias for parser/import API docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Consolidated with object lifecycle docs.
- **Risks/study notes:** Iterative parse offsets and partial parsing semantics are in target.

### `sources/base-system/efivar/docs/efi_variable_realize.3`
- **Purpose:** Alias for “apply object to firmware variable store” API docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Bridges object API to runtime variable APIs.
- **Risks/study notes:** Auth-header/signature attribute constraints can cause `EPERM`.

### `sources/base-system/efivar/docs/efi_variable_set_attributes.3`
- **Purpose:** Alias for attribute setter docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Uses shared bitmask semantics from canonical page.
- **Risks/study notes:** Mis-setting auth-related private bits may invalidate later realize/export flows.

### `sources/base-system/efivar/docs/efi_variable_set_data.3`
- **Purpose:** Alias for data setter docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Part of opaque object mutation API.
- **Risks/study notes:** Setter/getter pair does not perform memory management; leak/double-free risk if mishandled.

### `sources/base-system/efivar/docs/efi_variable_set_guid.3`
- **Purpose:** Alias for GUID setter docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Centralized in object API manpage.
- **Risks/study notes:** Caller must maintain lifetime/ownership consistency of supplied objects.

### `sources/base-system/efivar/docs/efi_variable_set_name.3`
- **Purpose:** Alias for name setter docs.
- **Important symbols/config:** `.so man3/efi_variable_t.3`.
- **Dependencies/integration:** Uses `efi_variable_t` canonical semantics.
- **Risks/study notes:** No implicit free of prior name content.

### `sources/base-system/efivar/docs/efi_variable_t.3`
- **Purpose:** Canonical manpage for opaque `efi_variable_t` object lifecycle, import/export, accessors, and realize behavior.
- **Important symbols/config:** Defines accessor APIs and attribute flags (UEFI standard flags plus library-specific `EFI_VARIABLE_HAS_AUTH_HEADER` and `EFI_VARIABLE_HAS_SIGNATURE`).
- **Dependencies:** `<efivar.h>` plus interaction with lower-level variable APIs (`efi_set_variable`, `efi_append_variable`) during `efi_variable_realize`.
- **Integration role:** High-level object API for file-based variable workflows and staged construction before writing to firmware.
- **Risks/study notes:** Explicitly states no automatic memory management in setters/getters; this is a major footgun. `realize` enforces auth-bit consistency and can fail with `EPERM`.

### `sources/base-system/efivar/docs/efi_variables_supported.3`
- **Purpose:** Alias for capability-check API docs.
- **Important symbols/config:** `.so man3/efi_get_variable.3`.
- **Dependencies/integration:** Uses core variable API documentation.
- **Risks/study notes:** Return style differs from most APIs (boolean-like), documented only in target.

### `sources/base-system/efivar/docs/efidp_make_generic.3`
- **Purpose:** Reference surface for EFI Device Path construction, manipulation, inspection, parsing, and formatting APIs.
- **Important symbols/config:** Documents broad function families: `efidp_make_*`, append/duplicate helpers, iterators/size/type inspectors, parse/format helpers.
- **Dependencies:** `<efivar.h>` and efidp typedefs (`efidp`, `const_efidp`); callers must manage raw buffers and sizes.
- **Integration role:** Device-path toolkit complementing variable APIs, useful for boot entries and EFI metadata handling.
- **Risks/study notes:** This page mostly provides signatures, not behavioral detail; buffer sizing/validation (`ssize_t` returns) and ownership semantics should be verified in implementation or fuller docs before usage.

### `sources/base-system/efivar/docs/efisecdb.1.mdoc`
- **Purpose:** Full CLI manual for `efisecdb`, a tool to manage detached UEFI signature databases (`KEK`, `DB`, `DBX` formats).
- **Important symbols/config:** Stateful option model (`--owner-guid`, `--add/--remove`, `--hash-type` persist until changed); supports input accumulation, operation sequencing, and output modes (`--dump`, `--annotate`, `--outfile`, `--list-guids`).
- **Dependencies:** Operates on EFI signature list formats and certificate/hash artifacts; aligns with UEFI spec reference in manpage.
- **Integration role:** User-facing mechanism for building/modifying signature databases used in secure boot trust chains.
- **Risks/study notes:** Stateful CLI can cause accidental operations if options are ordered incorrectly; BUGS section calls out missing certificate export and limited removal modes (e.g., ToBeSigned hash).

### `sources/base-system/efivar/docs/efivar.1`
- **Purpose:** User command manual for `efivar` variable manipulation tool.
- **Important symbols/config:** Core ops: list, print, export/import, append/write, guid list; variable naming format is `GUID-Name` (example provided).
- **Dependencies:** Depends on system UEFI variable access and internal GUID database.
- **Integration role:** Thin CLI over libefivar variable operations for scripting/admin tasks.
- **Risks/study notes:** This page is brief and option-focused; operational semantics and error behavior are sparse compared with API manpages.

### `sources/base-system/efivar/docs/sbchooser.1.mdoc`
- **Purpose:** Manual for `sbchooser`, ranking EFI bootloaders by trust quality against db/dbx policy.
- **Important symbols/config:** Ranking criteria order: direct hash trust strength, certificate chain trust strength, then cert validity dates; options to use system/local db & dbx, `--first-sig-only`, `--explain`.
- **Dependencies:** Consumes PE signatures plus trusted/revoked UEFI databases; references UEFI 2.11 standard.
- **Integration role:** Installer/upgrade decision tool to pick best bootloader during trust-anchor transitions.
- **Risks/study notes:** BUGS explicitly notes SBAT revocation and To-Be-Signed hash revocations are not currently fully handled, which can produce trust decisions that differ from full secure-boot reality.

