# Research: sources/gaming/wine/libs/icucommon/ucnv_set.cpp

Source group: `group-020072-98c7663fbdc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/ucnv_ct.cpp`
- **Purpose:** Implements ICU’s `x11-compound-text` converter, including stateful escape-sequence switching across multiple legacy sub-converters.
- **Important symbols/config:** `COMPOUND_TEXT_CONVERTERS`, `escSeqCompoundText`, `getState()`, `findStateFromEscSeq()`, `UConverterDataCompoundText`, `SEARCH_LENGTH`, `_CompoundTextImpl`.
- **Dependencies:** Uses ICU converter internals (`ucnv_loadSharedData`, `ucnv_MBCSFromUChar32`, `ucnv_MBCSToUnicodeWithOffsets`, error buffers, sharedData swapping).
- **Integration role:** Acts as a meta-converter that delegates actual byte/code point mapping to loaded sub-converters while preserving COMPOUND_TEXT shift/state semantics.
- **Risks:** Hard-coded Unicode range macros and escape tables are brittle; subtle state/buffer handling (`toUBytes`, `charErrorBuffer`) can regress on edge truncation; search order affects mapping choice.
- **Study notes:** Trace both directions with mixed-script input and explicit ESC boundaries; verify how `DO_SEARCH` path picks first successful converter.

## `sources/gaming/wine/libs/icucommon/ucnv_err.cpp`
- **Purpose:** Defines built-in ICU conversion error callbacks (`STOP`, `SKIP`, `SUBSTITUTE`, `ESCAPE`) for both from-Unicode and to-Unicode paths.
- **Important symbols/config:** `IS_DEFAULT_IGNORABLE_CODE_POINT`, `VALUE_STRING_LENGTH`, `UCNV_PRV_ESCAPE_*` mode flags, `UCNV_*_CALLBACK_*` exports.
- **Dependencies:** Uses callback helper APIs (`ucnv_cbFromUWriteSub`, `ucnv_cbToUWriteSub`, `ucnv_cb*WriteUChars`) and runtime callback swapping (`ucnv_setFromUCallBack`).
- **Integration role:** Central policy layer for how conversion failures are surfaced or transformed (drop/substitute/escaped textual forms).
- **Risks:** Hard-coded default-ignorable list must track Unicode updates; escape formatting logic is mode-dependent and easy to break with buffer-length mistakes.
- **Study notes:** Compare behavior by callback reason (`UNASSIGNED`, `ILLEGAL`, `IRREGULAR`) and context flag (`UCNV_PRV_STOP_ON_ILLEGAL`).

## `sources/gaming/wine/libs/icucommon/ucnv_ext.cpp`
- **Purpose:** Implements ICU conversion extension engine for complex mappings (m:n, partial matches, fallback/roundtrip metadata) in both directions.
- **Important symbols/config:** `ucnv_extMatchToU`, `ucnv_extMatchFromU`, `ucnv_extInitial/ContinueMatch*`, `ucnv_extGetUnicodeSet`, SI/SO handling macros, packed value decoding.
- **Dependencies:** Tight coupling to `ucnv_ext.h` bitfield macros and `UConverter` state buffers (`preToU`, `preFromU`, `toUBytes`, `fromUChar32`).
- **Integration role:** Invoked by MBCS conversion core when base tables are insufficient, enabling extension-only and multi-unit mappings.
- **Risks:** Complex partial-match replay semantics (negative lengths as replay markers) are fragile; packed-table interpretation errors can cause silent mis-mapping.
- **Study notes:** Follow one full replay cycle for both directions, including callback-triggering no-match paths and `useSubChar1` behavior.

## `sources/gaming/wine/libs/icucommon/ucnv_ext.h`
- **Purpose:** Declares extension data format, constants/macros for packed tables, and internal extension APIs used by converter core.
- **Important symbols/config:** `UCNV_EXT_*` index layout, `UCNV_EXT_ARRAY`, `UCNV_EXT_TO_U_*`, `UCNV_EXT_FROM_U_*`, size limits (`UCNV_EXT_MAX_UCHARS/BYTES`).
- **Dependencies:** Shared contract with data builder and runtime (`ucnv_ext.cpp`, MBCS core, serialized converter data).
- **Integration role:** Serves as the schema and bit-level ABI for extension mapping tables.
- **Risks:** Macro-heavy bit packing is easy to misuse; any format drift between data generator and runtime is high impact.
- **Study notes:** Keep the index-table documentation close when reading runtime code; many “magic” operations map directly to this spec.

## `sources/gaming/wine/libs/icucommon/ucnv_imp.h`
- **Purpose:** Internal converter infrastructure header for creation/loading/reference management and fast-path helpers.
- **Important symbols/config:** `UConverterNamePieces`, `UCNV_FAST_IS_UTF8`, `ucnv_create*`, `ucnv_loadSharedData`, `ucnv_unloadSharedDataIfReady`, default callback macros.
- **Dependencies:** Used broadly across converter implementations and loader/build modules.
- **Integration role:** Provides the non-public constructor/loader APIs that concrete converters rely on during open/close lifecycle.
- **Risks:** Internal API misuse can leak shared data or break refcount assumptions; fast-name macro intentionally recognizes only limited UTF-8 spellings.
- **Study notes:** Good entry point for understanding converter instantiation pipeline and shared-data ownership semantics.

## `sources/gaming/wine/libs/icucommon/ucnv_io.cpp`
- **Purpose:** Implements converter alias resolution, canonical-name lookup, standard-tag alias enumeration, and alias table swapping (`cnvalias.icu`).
- **Important symbols/config:** `gMainTable` (`UConverterAlias`), `haveAliasData()`, `findConverter()`, `findTaggedAliasListsOffset()`, `ucnv_compareNames()`, `ucnv_swapAliases()`.
- **Dependencies:** ICU data loading (`udata_openChoice`), init/cleanup infra (`UInitOnce`, `ucln_common_registerCleanup`), enumeration API, data swapper.
- **Integration role:** Name-resolution backbone used by `ucnv_open`-style APIs and alias/standard enumeration APIs.
- **Risks:** Relies on binary table integrity and bit flags (`UCNV_AMBIGUOUS_ALIAS_MAP_BIT`, option bits); ambiguous aliases require expensive fallback scans.
- **Study notes:** Read together with the long file-format comment; most lookup behavior directly mirrors sectioned table design.

## `sources/gaming/wine/libs/icucommon/ucnv_io.h`
- **Purpose:** Public/internal header for alias-table structures, flags, normalization mode enums, and lookup/swap function declarations.
- **Important symbols/config:** `UConverterAlias`, `UConverterAliasOptions`, `UCNV_*_BIT` masks, `ucnv_io_strip*ForCompare`, `ucnv_io_getConverterName`, `ucnv_swapAliases`.
- **Dependencies:** Paired with `ucnv_io.cpp`; used by conversion name-resolution callers.
- **Integration role:** Defines the in-memory alias-table contract and exported helper signatures.
- **Risks:** Bit-mask constants constrain index width; mismatches with table producer/consumer logic can corrupt alias routing.
- **Study notes:** Small header but semantically critical for interpreting high-bit metadata in alias mappings.

## `sources/gaming/wine/libs/icucommon/ucnv_lmb.cpp`
- **Purpose:** Full LMBCS converter implementation (Lotus Multi-Byte Character Set), including open/close/clone and bidirectional conversion logic.
- **Important symbols/config:** LMBCS group constants (`ULMBCS_GRP_*`), `OptGroupByteToCPName`, `UniLMBCSGrpMap`, `LocaleLMBCSGrpMap`, `_LMBCSFromUnicode`, `_LMBCSToUnicodeWithOffsets`.
- **Dependencies:** Loads many sub-converters via `ucnv_loadSharedData`; uses MBCS single/simple APIs and ICU converter state/error buffers.
- **Integration role:** Legacy specialized converter built as a dispatcher across multiple code pages plus LMBCS-specific control/Unicode compatibility rules.
- **Risks:** Very complex legacy heuristics (ambiguous-group resolution order, locale influence, optimization-group omission) are regression-prone; partial-buffer reassembly logic is delicate.
- **Study notes:** Validate with corpus containing control chars, Unicode-group fallbacks, and mixed SBCS/DBCS groups; conversion path depends heavily on strategy ordering.

## `sources/gaming/wine/libs/icucommon/ucnv_set.cpp`
- **Purpose:** Implements `ucnv_getUnicodeSet()` API wrapper, decoupling converter-set logic from broader converter core.
- **Important symbols/config:** `ucnv_getUnicodeSet`, `USetAdder` wiring to `uset_add*`/`uset_remove*`.
- **Dependencies:** Requires converter impl hook `cnv->sharedData->impl->getUnicodeSet`.
- **Integration role:** Common front-door API that clears a `USet` and delegates set population to converter-specific implementations.
- **Risks:** Minimal logic; primary risk is unsupported converters (`getUnicodeSet==NULL`) and caller misuse of error handling.
- **Study notes:** Useful as a simple pattern for ICU API argument validation + callback-style delegation.

