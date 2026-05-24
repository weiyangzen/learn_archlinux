# Research: sources/gaming/wine/libs/icucommon/normalizer2impl.cpp

Source group: `group-020062-fa2e234b6a05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/norm2_nfc_data.h`

- **Purpose:** Machine-generated, embedded NFC normalization dataset used when `NORM2_HARDCODE_NFC_DATA` is enabled and included from `normalizer2.cpp`.
- **Important symbols/configuration:**  
  `norm2_nfc_data_formatVersion`, `norm2_nfc_data_dataVersion`; index table `norm2_nfc_data_indexes`; trie payload (`norm2_nfc_data_trieIndex`, `norm2_nfc_data_trieData`, `norm2_nfc_data_trie`); aux mapping tables (`norm2_nfc_data_extraData`); compact FCD lookup (`norm2_nfc_data_smallFCD`); guarded by `#ifdef INCLUDED_FROM_NORMALIZER2_CPP`.
- **Dependencies:** ICU core types (`UVersionInfo`, `UCPTrie`, `int32_t/uint16_t/uint8_t`) and `Normalizer2Impl` index constants/layout assumptions.
- **Integration role:** `Normalizer2Impl::init(...)` in `normalizer2.cpp` consumes these arrays to build the NFC `Norm2AllModes` singleton without external data loading.
- **Risks:** Generated binary layout is tightly coupled to `Normalizer2Impl` parser logic; manual edits are unsafe; version/index mismatch can silently corrupt normalization behavior.
- **Study notes:** Treat as data, not algorithmic code. For behavior understanding, map specific norm16/mapping semantics in `normalizer2impl.cpp` rather than reading raw table values.

## `sources/gaming/wine/libs/icucommon/norm2allmodes.h`

- **Purpose:** Declares mode-specific `Normalizer2` wrappers sharing one `Normalizer2Impl` backend (compose/decompose/FCD/FCC).
- **Important symbols/configuration:**  
  `Normalizer2WithImpl` base handles argument checks, buffer setup, append recovery (`safeMiddle`), decomposition/raw decomposition queries, quick-check plumbing.  
  Derived classes: `DecomposeNormalizer2`, `ComposeNormalizer2` (with `onlyContiguous` for FCC vs NFC), `FCDNormalizer2`.  
  `Norm2AllModes` owns one `Normalizer2Impl*` plus four mode instances (`comp`, `decomp`, `fcd`, `fcc`) and factory/singleton accessors.
- **Dependencies:** ICU public API headers (`normalizer2.h`, `unistr.h`, `edits.h`, `stringoptions.h`) plus internal `normalizer2impl.h`, `cpputils.h`.
- **Integration role:** This is the key abstraction layer between public `Normalizer2` API and low-level normalization engine; centralizes common safety checks and mode dispatch.
- **Risks:** Aliasing/invalid-input handling is subtle (`&first==&second`, bogus strings, recovery on append failure); mode behavior differences depend on `onlyContiguous` and can be regression-prone.
- **Study notes:** Start from `Normalizer2WithImpl::normalizeSecondAndAppend()` to understand buffer lifecycle, rollback semantics, and how all modes share the same contract.

## `sources/gaming/wine/libs/icucommon/normalizer2.cpp`

- **Purpose:** Implements public `Normalizer2` behavior, singleton lifecycle, and C API wrappers (`unorm2_*`), including optional hardcoded NFC data bootstrap.
- **Important symbols/configuration:**  
  `NoopNormalizer2` (UNORM_NONE semantics); singleton init/cleanup via `UInitOnce` and `ucln_common_registerCleanup`; `Norm2AllModes::createNFCInstance()` path under `#if NORM2_HARDCODE_NFC_DATA`; C entry points like `unorm2_normalize`, `unorm2_append`, `unorm2_quickCheck`, `u_getCombiningClass`.
- **Dependencies:** `norm2allmodes.h`, `normalizer2impl.h`, ICU threading/cleanup (`mutex.h`, `ucln_cmn.h`), ICU C++ and C-facing headers.
- **Integration role:** Main glue layer exposing normalization functionality to both C++ and C callers, routing to `Normalizer2WithImpl` fast paths when possible.
- **Risks:** Dynamic casts to `Normalizer2WithImpl` gate optimized paths; any mismatch in ownership/lifetime (singletons, cleanup order) can leak or dangle. C API must preserve strict argument validation and NUL-termination edge cases.
- **Study notes:** Read `unorm2_normalize()` and `normalizeSecondAndAppend()` helper for practical buffer/error handling patterns shared by C wrappers.

## `sources/gaming/wine/libs/icucommon/normalizer2impl.cpp`

- **Purpose:** Core normalization engine implementation: decomposition, composition, FCD generation/checks, UTF-8/UTF-16 paths, boundary logic, canonical iterator data build, and data swapping.
- **Important symbols/configuration:**  
  `ReorderingBuffer` (mutable output + canonical ordering operations); core algorithms `decompose*`, `compose*`, `composeQuickCheck`, `makeFCD*`; composition helper `combine`; boundary helpers (`hasCompBoundary*`, `findNext/Previous*Boundary`); canonical iterator structures (`CanonIterData`, trie/set construction); `unorm2_swap` data-endianness/version handler.
- **Dependencies:** ICU trie/data infrastructure (`ucptrie`, `umutablecptrie`, `udata`), UTF macros (`utf16.h`, `utf8.h`), internal utilities (`bytesinkutil`, `uset_imp`, `uvector`, threading init-once).
- **Integration role:** Backend for all normalization modes declared in `norm2allmodes.h`; consumes binary norm data tables and provides all algorithmic behavior invoked by public APIs.
- **Risks:** High algorithmic complexity with many fast/slow paths and boundary conditions; subtle UTF-8 validity assumptions; heavy reliance on encoded norm16 bit semantics; correctness depends on exact coupling with generated data format.
- **Study notes:** Best entry sequence is `compose()`/`decompose()` plus `ReorderingBuffer`; then study `norm16` category tests and mapping accessors to understand decision branches.

