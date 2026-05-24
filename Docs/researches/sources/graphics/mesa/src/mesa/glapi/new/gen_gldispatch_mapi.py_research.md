# Research: sources/graphics/mesa/src/mesa/glapi/new/gen_gldispatch_mapi.py

Source group: `group-021602-661e38dbb17a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/mesa/glapi/new/genCommon.py`

**Purpose**
- Shared parser/normalizer for Khronos XML command definitions (`gl.xml`-style inputs).
- Produces normalized function metadata (`FunctionDesc`) plus stable dispatch slot assignments used by downstream code generators.

**Important symbols / configuration**
- `_LIBRARY_FEATURE_NAMES`: maps build targets (`gl`, `gldispatch`, `opengl`, `glesv1`, `glesv2`) to allowed feature/extension names.
- `getFunctions` / `getFunctionsFromRoots`: parse one or more XML roots, dedupe by function name, sort by name, assign `slot`.
- `static_data.offsets` lookup: preserves historical ABI slot positions when known; falls back to sequential slots.
- `getExportNamesFromRoots(target, roots)`: filters exported command names by `<feature>` / `<extensions>` membership for target library.
- `FunctionArg` and `FunctionDesc`: lightweight typed records with helpers (`decArgs`, `callArgs`, `basename`, `hasReturn`).
- `_parseProtoElem` + `_fixupTypeName`: converts XML proto text to C-like type/name pairs; normalizes pointer spacing and typedef variants.

**Dependencies**
- Python stdlib: `collections`, `re`, `sys`, `os`, `xml.etree.ElementTree`.
- Local Mesa generator data: `static_data` imported via path injection to `../glapi/gen`.

**Integration role**
- Core utility layer used by generators like `gen_gldispatch_mapi.py`.
- Ensures consistent function ordering, declarations, argument formatting, and dispatch slot ABI across generated artifacts.

**Risks / edge cases**
- Dedupe rule is “last definition wins” across multiple XML roots; conflicting signatures are silently overwritten.
- Slot assignment starts from `0` regardless of prefilled static offsets; if static offsets are sparse/high, fallback slots can collide unless `static_data` is aligned.
- Array params are converted to pointers via hack (`[N] -> *`), explicitly noted as imperfect.
- Regex-based C type parsing is fragile if XML introduces unusual declarator forms.
- Feature filtering depends on hardcoded `_LIBRARY_FEATURE_NAMES`; missing updates can drop expected exports.

**Study notes**
- Verify how `static_data.offsets` is generated/maintained, since it is central to ABI stability.
- Confirm whether downstream code assumes contiguous slot ranges for all targets or only for `gl`/`gldispatch`.
- Compare behavior when multiple XML files provide overlapping commands/extensions.

---

### `sources/graphics/mesa/src/mesa/glapi/new/gen_gldispatch_mapi.py`

**Purpose**
- Generates `glapi_mapi_tmp.h` fragments from XML + normalized function metadata.
- Emits multiple macro-guarded sections for declarations, stubs, dispatch wrappers, and optional asm stub entries.

**Important symbols / configuration**
- `_main()` inputs: `target` (`gl`, `gldispatch`, `opengl`, `glesv1`, `glesv2`) + XML file list.
- Uses `genCommon.getFunctionsFromRoots` and `genCommon.getExportNamesFromRoots`.
- For `gl`/`gldispatch`, asserts full function coverage and strict slot==index ordering.
- Generators:
  - `generate_defines`: `GLAPI` prototypes.
  - `generate_noop_array`: noop implementations + `table_noop_array`.
  - `generate_public_stubs`: `mapi_stub` metadata (`name`, `slot`).
  - `generate_public_entries`: runtime wrappers calling `GET_DISPATCH()` table by slot.
  - `generate_public_entries_table`: array of public entrypoint pointers.
  - `generate_stub_asm_gcc`: emits `STUB_ASM_ENTRY/CODE` blocks.

**Dependencies**
- Python stdlib: `sys`, `xml.etree.ElementTree`.
- Local module: `genCommon` (thus transitively depends on `static_data` and XML parsing helpers).
- Generated C output assumes Mesa-side macros/types exist (`GLAPI`, `GLAPIENTRY`, `_glapi_proc`, `_glapi_table`, `GET_DISPATCH`, `mapi_stub`, asm macros).

**Integration role**
- Sits in Mesa build-time codegen path for GL API entrypoints and dispatch plumbing.
- Bridges XML API definitions to runtime dispatch ABI and stub infrastructure used by libGL/libGLdispatch-style targets.

**Risks / edge cases**
- Direct indexing into dispatch table by `slot` has no runtime bounds/null checks; correctness relies on generator/build invariants.
- Return path casts function pointer from `_glapi_proc`; ABI mismatch risks if signature normalization drifts.
- Target-specific macro guards mean partial include misuse could produce missing pieces or duplicated definitions.
- `gl`/`gldispatch` hard asserts may fail if XML set or slot logic changes unexpectedly, breaking generation early.

**Study notes**
- Track where each `MAPI_TMP_*` macro is defined to understand which sections are materialized per compilation unit.
- Validate generated slot ordering against runtime table initialization code.
- Inspect consumers of `public_stubs` and `public_entries` to confirm expected synchronization with this script’s output.

