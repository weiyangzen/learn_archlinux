# Research: sources/graphics/mesa/src/amd/addrlib/src/core/addrelemlib.cpp

Source group: `group-020683-e4f595c00357`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrcommon.h`
- **Purpose**
  - Central utility header for addrlib core: debug/assert macros, chip/config enums, constants, and low-level bit/math/pointer helpers.
- **Important symbols/config**
  - Debug control: `ADDR_PRNT`, `ADDR_WARN`, `ADDR_EXIT`, `ADDR_ASSERT`, `ADDR_DBG_BREAK`.
  - Platform/compiler-specific bit scan helpers: `BitMaskScanForward`, `BitMaskScanReverse`.
  - Global knobs/type carriers: `ChipFamily`, `ConfigFlags`.
  - Tiling/address constants: `V1::MicroTileWidth/Height`, `ThickTileThickness`, `Cmask*`, `Htile*`.
  - Math/bit primitives heavily reused elsewhere: `IsPow2`, `PowTwoAlign`, `RoundUpQuotient`, `Log2`, Morton/folding helpers, equation helpers (`FillEqBitComponents`).
- **Dependencies**
  - Depends on `addrinterface.h` typedefs/enums/structs (`ADDR_CHANNEL_SETTING`, `ADDR_EQUATION`, flags/constants).
  - Uses compiler intrinsics (`_BitScan*`, `__builtin_ctz/clz`) and platform headers.
- **Integration role**
  - Foundational header included by element/address computation modules; provides shared invariants and branchless helpers for layout/swizzle math.
- **Risks**
  - Many helpers assume valid preconditions (`mask > 0`, power-of-two alignments); misuse in release builds can silently miscompute.
  - Macro-heavy debug behavior changes significantly between `DEBUG` and non-`DEBUG`.
  - Multiple manual bit operations (`1 << bits`) can be unsafe if callers pass boundary values unexpectedly.
- **Study notes**
  - Treat this as the contract layer for helper semantics; verify call sites honor documented preconditions.
  - Cross-check `ConfigFlags` bit usage against `ADDR_CREATE_FLAGS` mapping in `Lib::Create`.

---

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrelemlib.cpp`
- **Purpose**
  - Implements format/element conversion logic: float-to-pixel packing, component typing/swapping, format bpp/expansion metadata, and surface-dimension adjustments.
- **Important symbols/config**
  - Constructor derives behavior from chip family: `m_depthPlanarType`, `m_fp16ExportNorm`.
  - Conversion pipeline:
    - `Flt32sToInt32s` (number-type-specific quantization/encoding),
    - `Int32sToPixel` (bit packing into output bytes),
    - `Flt32ToDepthPixel` / `Flt32ToColorPixel` (format-aware orchestration).
  - Format interpretation:
    - `PixGetColorCompInfo`, `PixGetDepthCompInfo`, `GetCompType`, `GetCompSwap`.
  - Layout transforms:
    - `GetBitsPerPixel`, `AdjustSurfaceInfo`, `RestoreSurfaceInfo`.
  - Classification helpers:
    - `IsBlockCompressed`, `IsCompressed`, `IsExpand3x`, `IsMacroPixelPacked`.
- **Dependencies**
  - Depends on `addrelemlib.h` model types (`PixelFormatInfo`, `ElemMode`, `NumberType`) and `addrlib.h` (`Lib`, chip-family access/config flags).
  - Uses utilities from `addrcommon.h` (assertions, alignment helpers).
- **Integration role**
  - Core bridge between API-visible formats and hardware-facing packed representation; feeds higher-level `Lib` APIs used by clients and HWL implementations.
- **Risks**
  - `IsCompressed` implementation/comment mismatch: comment says “block compressed or 1 bit format,” code checks block-compressed plus redundant `BC1/BC7` tests.
  - `PixGetColorCompInfo` has a suspicious `ADDR_COLOR_5_6_5 -> GetCompBits(8, 6, 5, 0)` mapping; merits validation against format spec.
  - Several legacy/manual numeric paths (`ADDR_U4FLOATC`, unorm rounding) include TODO-like comments; precision edge cases likely.
  - `Int32sToPixel` uses `(1 << pCompBits[i]) - 1`; safe only if execution path never hits `pCompBits==32` there.
- **Study notes**
  - Validate format tables (`GetCompBits` mappings) against public format definitions.
  - Add focused tests for corner cases: NaN/INF, 24-bit depth unorm special case, BCn expand/shrink adjust paths, 4:2:2 `use32bppFor422Fmt`.

---

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrelemlib.h`
- **Purpose**
  - Declares `ElemLib` and its type system for element modes, number encodings, per-component pixel layout metadata.
- **Important symbols/config**
  - `ComponentFlags` (`byteAligned`, `exportNorm`, `floatComp`) controls packing behavior.
  - `NumberType` is the canonical conversion taxonomy used by `Flt32sToInt32s`.
  - `ElemMode` defines packing/compression classes (uncompressed, expanded, BCn/ASTC/ETC2, macro-pixel packed).
  - `PixelFormatInfo` describes component widths, starts, numeric interpretation, and element mode.
  - `ElemLib` API surfaces conversion/query/adjustment functions and chip-config binding via `SetConfigFlags`.
- **Dependencies**
  - Inherits from `Object` (`addrobject.h`), uses public interface enums/types from `addrinterface.h`, utility/config types from `addrcommon.h`.
- **Integration role**
  - Serves as internal format engine owned by `Addr::Lib`; isolates format math from HWL tiling/back-end logic.
- **Risks**
  - Large legacy enums (`NumberType`, `ElemMode`) are order-sensitive per comments (“leave X first or fix routine”); reordering can break implicit comparisons.
  - `SetConfigFlags` copies global flags; stale/missing synchronization with `Lib` flags can skew format decisions.
- **Study notes**
  - Track which APIs are effectively static/asic-independent vs. chip-conditioned (`m_fp16ExportNorm`, `m_depthPlanarType`).
  - Keep enum compatibility in mind when auditing ABI or cross-version changes.

---

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrlib.cpp`
- **Purpose**
  - Implements `Addr::Lib` lifecycle and public entry points: create/init, format property queries, element conversion wrappers, max alignment queries, and swizzle offset calculation.
- **Important symbols/config**
  - `Lib::Create`:
    - validates struct sizes (when `fillSizeFields`),
    - sets debug printer callbacks in debug builds,
    - dispatches to HWL init (`SiHwlInit`, `CiHwlInit`, `Gfx9/10/11/12HwlInit`) by engine/family,
    - copies `createFlags` into `m_configFlags`,
    - initializes global params + `ElemLib`.
  - Wrappers around `ElemLib`: `Flt32ToDepthPixel`, `Flt32ToColorPixel`, `GetExportNorm`, `GetBpe`.
  - Utility logic: `GetSwizzleModePreferenceRatio`, `ComputeOffsetFromSwizzlePattern`, `Bits2Number`.
- **Dependencies**
  - Depends on `addrlib.h`, `addrcommon.h`, and HWL factories declared in header.
  - Uses callbacks and structs from `addrinterface.h`.
- **Integration role**
  - Primary orchestration layer between client-facing API and architecture-specific backends + common `ElemLib`.
- **Risks**
  - Failure mode in `Create`: unsupported engine/family can end as `ADDR_OUTOFMEMORY` via `pLib == NULL`, potentially obscuring root cause.
  - `Bits2Number` is varargs-based and type-fragile if callers pass non-`UINT_32`.
  - Behavior toggles by `fillSizeFields`/debug callback setup, so client misconfiguration can silently change validation/diagnostics.
- **Study notes**
  - Follow creation path into each `*HwlInit` to understand generation-specific constraints.
  - Verify reported error codes for unsupported chips vs. actual OOM to improve diagnosability.

---

### `sources/graphics/mesa/src/amd/addrlib/src/core/addrlib.h`
- **Purpose**
  - Declares the base `Addr::Lib` interface and neutral/common hardware config abstractions used across GPU generations.
- **Important symbols/config**
  - Neutral config enums (`PipeInterleave`, `RowSize`, `BankInterleave`, etc.) and register-like encoded variants.
  - `ADDR_BIT_SETTING` and bit constants (`X0..`, `Y0..`, `Z0..`, `S0..`) define swizzle pattern encoding.
  - `Lib` class exposes creation/destruction, format/align/element APIs, and requires HWL subclasses to implement core virtual methods (`HwlInitGlobalParams`, `HwlConvertChipFamily`, max-align computations).
  - Internal state includes translated family/revision, global memory geometry, config flags, and `ElemLib*`.
- **Dependencies**
  - Includes `addrinterface.h`, `addrtypes.h`, `addrobject.h`, `addrelemlib.h`, and ASIC-family definitions (`amdgpu_asic_addr.h`).
- **Integration role**
  - Central polymorphic contract: common logic in base class, generation-specific behavior in derived HWL libs.
- **Risks**
  - Tight coupling to enum values and register encodings; incorrect mappings in subclasses can mis-tile all downstream surfaces.
  - Uses raw owning pointer `m_pElemLib`; lifecycle is manual and tied to `Lib` construction success path.
- **Study notes**
  - Map virtual HWL methods to concrete implementations (SI/CI/Gfx9+) for full behavior trace.
  - Treat `ConfigFlags` propagation and `GetFillSizeFieldsFlags` checks as key API-compatibility gates.

