# Research: sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-opt32-settings.h

Source group: `group-014040-a843e28af936`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/src/3rdparty/sha3/BRG_ENDIAN_LICENSE](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/BRG_ENDIAN_LICENSE)
- **Purpose:** BSD-2-Clause-style license text for Brian Gladman endian helper code.
- **Important symbols/config:** No code; defines redistribution/warranty terms only.
- **Dependencies:** Referenced by attribution/compliance metadata.
- **Integration role:** Legal basis for shipping `brg_endian.h` in Qt’s SHA-3 vendored code.
- **Risks:** Compliance risk if notice/disclaimer is omitted in source or binary docs.
- **Study notes:** Treat as authoritative license payload, not implementation logic.

### [sources/desktop/qtbase/src/3rdparty/sha3/CC0_LICENSE](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/CC0_LICENSE)
- **Purpose:** Full CC0-1.0 legal text for Keccak implementation files.
- **Important symbols/config:** Waiver + fallback public license + disclaimer sections.
- **Dependencies:** Mapped by REUSE/attribution files.
- **Integration role:** Enables redistribution of Keccak sources with public-domain-style grant.
- **Risks:** Jurisdictional edge cases in waiver enforceability; fallback license mitigates.
- **Study notes:** Keep intact for SPDX/legal scans.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-32-rvk.macros](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-32-rvk.macros)
- **Purpose:** Schedule-3 32-bit macro implementation of Keccak-f[1600] rounds.
- **Important symbols/config:** `KeccakF1600RoundConstants_int2`, `rounds`, `copyFromState`, `copyToState`.
- **Dependencies:** Needs `UINT32`, `ROL32`, and state layout from including C file; selected via `UseSchedule==3`.
- **Integration role:** Core permutation backend for `KeccakF-1600-opt32.c` when optimized schedule 3 is enabled.
- **Risks:** Very macro-heavy and hand-unrolled; high maintenance/regression risk; tightly coupled to interleaved 32-bit state encoding.
- **Study notes:** Understand this as two rounds per loop (`i` from 12), with explicit Theta/Rho/Pi/Chi/Iota dataflow.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-32.macros](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-32.macros)
- **Purpose:** Dispatcher choosing one of three 32-bit round schedule macro files.
- **Important symbols/config:** `UseSchedule` switch (`s1`, `s2`, `rvk/s3`), fallback default `s1`.
- **Dependencies:** Depends on schedule macro files existing.
- **Integration role:** Compile-time indirection layer for tuning 32-bit permutation performance.
- **Risks:** Invalid `UseSchedule` hard-fails compilation; behavior depends entirely on external setting header.
- **Study notes:** In this repo `UseSchedule 3` is configured, so rvk macros are active.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-64.macros](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-64.macros)
- **Purpose:** Main 64-bit macro implementation of Keccak-f[1600] and fast absorb helpers.
- **Important symbols/config:** `declareABCDE`, `prepareTheta`, `thetaRhoPiChiIota*`, `KeccakF1600RoundConstants`, `copyFromStateAndXor*`, `copyToState`.
- **Dependencies:** Requires `UINT64`, `ROL64`, `Unrolling`, optional `UseBebigokimisa`.
- **Integration role:** Core round engine used by `KeccakF-1600-opt64.c` scalar path.
- **Risks:** Macro complexity, dual logic paths (lane-complemented vs normal), and many rate-specific fast paths increase verification burden.
- **Study notes:** Fast `copyFromStateAndXor{576..1344}` macros avoid loops for common SHA-3 rates.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-int-set.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-int-set.h)
- **Purpose:** Enables specialized absorb/extract entry points for common rates.
- **Important symbols/config:** `ProvideFast576/832/1024/1088/1152/1344`.
- **Dependencies:** Consumed by interface and implementation C files.
- **Integration role:** Compile-time feature gating for faster fixed-rate functions.
- **Risks:** If mismatched with implementation symbols, can cause missing declarations/unused branches.
- **Study notes:** Aligned with NIST SHA-3/SHAKE relevant rates.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-interface.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-interface.h)
- **Purpose:** Internal permutation/absorb/extract API used by sponge and NIST wrappers.
- **Important symbols/config:** `KeccakInitialize*`, `KeccakPermutation`, `KeccakAbsorb*`, `KeccakExtract*`; conditional fast prototypes.
- **Dependencies:** `qglobal_p.h`, optional `KeccakF-1600-int-set.h` when `QT_CONFIG(sha3_fast)`.
- **Integration role:** Bridges architecture-specific `opt32/opt64` backends with shared sponge logic.
- **Risks:** All functions declared `static` in header imply per-translation-unit internal linkage; intentional for this bundled style but unusual.
- **Study notes:** API is bit-lane-count oriented rather than high-level hash API.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-opt32-settings.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-opt32-settings.h)
- **Purpose:** Compile-time tuning for 32-bit backend.
- **Important symbols/config:** `Unrolling 2`, `UseSchedule 3`; `UseBebigokimisa` and `UseInterleaveTables` disabled.
- **Dependencies:** Read by `KeccakF-1600-opt32.c`.
- **Integration role:** Locks build to rvk schedule constraints.
- **Risks:** Changing these can break build invariants (schedule 3 requires unrolling 2, no lane complement).
- **Study notes:** This is performance/compatibility policy, not algorithm semantics.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-opt32.c](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-opt32.c)
- **Purpose:** 32-bit optimized Keccak permutation/absorb/extract implementation with endian/interleaving handling.
- **Important symbols/config:** `xorLanesIntoState`, `extractLanes`, `ROL32`, `KeccakPermutationOnWords*`, public static API functions.
- **Dependencies:** `brg_endian.h`, settings header, interface header, included macro engines (`unrolling`, `32.macros`).
- **Integration role:** Used where 32-bit path is selected; provides all rate-specialized absorb functions.
- **Risks:** Strict-aliasing/alignment assumptions in casts, branchy endian-specific code, macro-generated control flow hard to audit.
- **Study notes:** Schedule-3 block has explicit compile-time guards preventing unsupported settings.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-opt64-settings.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-opt64-settings.h)
- **Purpose:** Compile-time tuning for 64-bit backend.
- **Important symbols/config:** `Unrolling 24`, `UseBebigokimisa` enabled; SIMD/XOP/MMX/SHLD disabled.
- **Dependencies:** Read by `KeccakF-1600-opt64.c`.
- **Integration role:** Chooses fully unrolled scalar+lane-complement variant by default.
- **Risks:** Enabling SIMD flags can conflict with `UseBebigokimisa` (guarded with `#error`).
- **Study notes:** 24-round unrolling prioritizes speed over code size/readability.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-opt64.c](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-opt64.c)
- **Purpose:** 64-bit optimized Keccak backend with optional SSE/XOP/MMX specializations.
- **Important symbols/config:** `ROL64`, SIMD abstraction macros, `KeccakPermutationOnWords*`, endian conversion helpers.
- **Dependencies:** `brg_endian.h`, settings/interface headers, macro files (`64.macros`, simd/xop variants, unrolling).
- **Integration role:** Main high-performance permutation path on 64-bit targets; used by sponge absorb/squeeze core.
- **Risks:** Architecture-specific intrinsics + compile flags can create portability cliffs; lane complement post-processing must stay consistent.
- **Study notes:** Big-endian paths convert bytes<->words explicitly; little-endian fast path casts directly.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-unrolling.macros](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakF-1600-unrolling.macros)
- **Purpose:** Defines `rounds` macro for multiple unroll factors.
- **Important symbols/config:** `Unrolling` cases `24/12/8/6/4/3/2/1`, calls `prepareTheta` and `thetaRhoPiChiIota*`.
- **Dependencies:** Requires round-step macros from 32/64 engine files.
- **Integration role:** Central scheduling template shared by 32-bit and 64-bit implementations.
- **Risks:** Wrong `Unrolling` causes compile error; macro expansion obscures debug traces.
- **Study notes:** Alternation between `A` and `E` state registers is the key pattern.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakNISTInterface.c](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakNISTInterface.c)
- **Purpose:** NIST-style hash API wrappers (`Init/Update/Final/Hash`) on top of sponge API.
- **Important symbols/config:** Hash bitlen mapping to `(rate, capacity)`, partial-byte handling in `Update`.
- **Dependencies:** `KeccakF-1600-interface.h` and sponge functions/types via included headers.
- **Integration role:** Compatibility layer for SHA3-224/256/384/512 and extensible-output mode (`hashbitlen==0`).
- **Risks:** Bit-order handling for partial bytes differs by interface contract and must match callers.
- **Study notes:** `Hash()` is excluded when `QT_BUILDING_QT` is set.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakNISTInterface.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakNISTInterface.h)
- **Purpose:** Public-ish declarations/types for NIST hash interface.
- **Important symbols/config:** `BitSequence`, `DataLength`, `HashReturn`, `hashState`, function prototypes.
- **Dependencies:** `KeccakSponge.h`.
- **Integration role:** Defines caller contract for hash usage and parameter rules.
- **Risks:** Functions declared `static` in header are unconventional for external API and imply TU-local copies.
- **Study notes:** Documents bit-order expectations explicitly for non-byte-aligned inputs.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakSponge.c](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakSponge.c)
- **Purpose:** Stateful sponge implementation (init, absorb queueing, padding, squeeze).
- **Important symbols/config:** `InitSponge`, `AbsorbQueue`, `Absorb`, `PadAndSwitchToSqueezingPhase`, `Squeeze`.
- **Dependencies:** `KeccakSponge.h`, permutation interface; optional `KeccakReference` debugging hooks.
- **Integration role:** Core logic shared by all hash modes; dispatches to fast absorb/extract functions by rate.
- **Risks:** Bit/byte boundary arithmetic is sensitive; previously had overflow bug fixed by `overflow.patch`.
- **Study notes:** Padding is multi-rate pad10*1; squeeze only supports output lengths multiple of 8 bits.

### [sources/desktop/qtbase/src/3rdparty/sha3/KeccakSponge.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/KeccakSponge.h)
- **Purpose:** Sponge state structure and function declarations.
- **Important symbols/config:** `KeccakPermutationSize*`, `KeccakMaximumRate*`, `spongeState` fields, optional `ALIGN`.
- **Dependencies:** Build flags for SIMD alignment macros.
- **Integration role:** Shared state contract between NIST wrapper and low-level permutation interface.
- **Risks:** Alignment macro behavior varies by compiler; static declarations in header pattern can surprise integrators.
- **Study notes:** `dataQueue` sized for max rate (1536 bits), not full state.

### [sources/desktop/qtbase/src/3rdparty/sha3/REUSE.toml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/REUSE.toml)
- **Purpose:** REUSE/SPDX annotations for license compliance.
- **Important symbols/config:** Pattern-based annotations for `overflow.patch`, `brg_endian.h*`, `Kecca*`.
- **Dependencies:** REUSE tooling / SPDX scanners.
- **Integration role:** Machine-readable licensing metadata for third-party bundle.
- **Risks:** Glob patterns (`Kecca*`) can miss/overmatch if filenames change.
- **Study notes:** Confirms mixed BSD-2-Clause and CC0-1.0 licensing in this directory.

### [sources/desktop/qtbase/src/3rdparty/sha3/brg_endian.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/brg_endian.h)
- **Purpose:** Portable platform endianness detection and `PLATFORM_BYTE_ORDER` definition.
- **Important symbols/config:** `IS_BIG_ENDIAN`, `IS_LITTLE_ENDIAN`, extensive preprocessor detection tree, ARM fallback.
- **Dependencies:** System headers like `endian.h`, `byteswap.h`, `machine/endian.h`; Qt OS macros in local patch.
- **Integration role:** Drives endian-specific paths in `opt32.c` and `opt64.c`.
- **Risks:** Preprocessor environment variance can mis-detect unusual targets; fallback defaults to little-endian.
- **Study notes:** Includes downstream Qt-specific portability guards (QNX/RTEMS/VxWorks exclusions).

### [sources/desktop/qtbase/src/3rdparty/sha3/brg_endian.h.patch](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/brg_endian.h.patch)
- **Purpose:** Patch record showing Qt’s local modifications to upstream `brg_endian.h`.
- **Important symbols/config:** Adds ARM handling and Qt OS guards around `<endian.h>/<byteswap.h>` includes.
- **Dependencies:** References upstream file snapshot paths.
- **Integration role:** Provenance/audit artifact explaining why vendored header differs from upstream.
- **Risks:** Patch can drift from current file if manually edited later.
- **Study notes:** Useful when rebasing vendor drops or comparing with Brian Gladman upstream.

### [sources/desktop/qtbase/src/3rdparty/sha3/overflow.patch](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/overflow.patch)
- **Purpose:** Backported Qt patch fixing integer overflow logic in `KeccakSponge.c::Absorb`.
- **Important symbols/config:** Changes `partialBlock` computation to cap against remaining queue capacity before cast.
- **Dependencies:** Applies to Keccak 3.2 source layout.
- **Integration role:** Security/correctness hotfix included as provenance.
- **Risks:** If source diverges, patch may no longer apply cleanly or may hide adjacent issues.
- **Study notes:** This is a concrete hardening change relevant for large `databitlen` inputs.

### [sources/desktop/qtbase/src/3rdparty/sha3/qt_attribution.json](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/sha3/qt_attribution.json)
- **Purpose:** Qt third-party attribution manifest for `brg_endian` and Keccak components.
- **Important symbols/config:** IDs, version/source URLs, PURLs, license IDs/files, patch notes (`overflow.patch`, `brg_endian.h.patch`).
- **Dependencies:** Qt documentation/compliance tooling.
- **Integration role:** Canonical metadata linking files, licensing, and origin into Qt Core usage (`QCryptographicHash`).
- **Risks:** Duplicate `Comment` keys in first entry may cause JSON consumer ambiguity depending on parser behavior.
- **Study notes:** `KeccakReferenceAndOptimized-3.2.zip` marked obsolete source, so provenance preservation matters.

