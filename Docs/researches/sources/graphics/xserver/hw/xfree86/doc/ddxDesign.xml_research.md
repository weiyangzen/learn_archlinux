# Research: sources/graphics/xserver/hw/xfree86/doc/ddxDesign.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/xserver/hw/xfree86/doc/ddxDesign.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/xserver/hw/xfree86/doc/ddxDesign.xml/chunk-aff6e0f75f72-00001-of-00002_research.md` |
| 2 | 262144-304668 | `Docs/researches/chunks/sources/graphics/xserver/hw/xfree86/doc/ddxDesign.xml/chunk-aff6e0f75f72-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-aff6e0f75f72-00001-of-00002`

## CHUNK Notes — [`sources/graphics/xserver/hw/xfree86/doc/ddxDesign.xml`](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/hw/xfree86/doc/ddxDesign.xml) (bytes 0–262144)

**Purpose**
- This is the XFree86/Xorg DDX design reference: how Xorg’s `hw/xfree86` layer interacts with DIX, drivers, config parsing, module loading, and hardware resource arbitration.
- It is both architectural and API-level documentation, with required/optional driver entry points and lifecycle sequencing.
- The doc explicitly warns it may lag real code; treat as intent + historical contract, not guaranteed current behavior.

**Important symbols/configuration**
- Config model: `xorg.conf` sections (`Device`, `Screen`, `InputDevice`, `ServerLayout`, `Module`, `ServerFlags`) and activation rules.
- Driver lifecycle entry points: `Identify`, `Probe`, `PreInit`, `ScreenInit`, `EnterVT`, `LeaveVT`, `CloseScreen`, plus optional `SwitchMode`, `AdjustFrame`, `ValidMode`, `FreeScreen`.
- Core structs and globals: `ScrnInfoRec`, `ScreenRec`, `DriverRec`, `InputDriverRec`, `EntityInfoRec`, `screenInfo`, `xf86DriverList[]`, `xf86InputDriverList[]`, `xf86Screens[]`.
- Probe/resource helpers: `xf86MatchDevice`, `xf86MatchPciInstances`, `xf86ClaimPciSlot`, `xf86ConfigPciEntity`, `xf86GetEntityInfo`.
- RAC/resource flags: `ResMem/ResIo`, `ResExclusive/ResShared`, `ResUnused`, `ResUnusedOpr`, `ResInit`; RAC ops flags `RAC_FB`, `RAC_CURSOR`, `RAC_COLORMAP`, `RAC_VIEWPORT`.
- Option APIs: `xf86CollectOptions`, `xf86ProcessOptions`, `xf86GetOptVal*`, `xf86ShowUnusedOptions`.
- Mode/setup helpers: `xf86SetDepthBpp`, `xf86SetWeight`, `xf86SetDefaultVisual`, `xf86SetGamma`, `xf86ValidateModes`, `xf86PruneDriverModes`, `xf86SetCrtcForModes`.
- Loader APIs: `LoadModule`, `LoadSubModule`, `Unload(Sub)Module`, `LoaderSymbol`, unresolved-symbol registration/checking, `XF86ModuleVersionInfo` ABI gating.
- Extension-facing interfaces covered: colormap handling, DPMS init hook, DGA function table, Xv adaptor API.
- `vgahw` module APIs: save/restore VGA state, map/unmap VGA memory, IO base/locking/protection helpers.

**Dependencies**
- DocBook XML + entities: `defs.ent`, `/xserver/doc/xml/xserver.ent`; uses release/version entity substitution.
- Depends conceptually on DIX (`dix/main.c`, `AddScreen`) and XFree86 common-layer headers (`xf86.h`, `xf86str.h`, etc.).
- Names many subsystem headers/interfaces (`xf86Resources.h`, `rac/xf86RAC.h`, `xf86fbman.h`, `vgaHW.h`, `extensions/dpms.h`) that drivers/modules must align with.

**Integration role**
- Serves as the contract glue between:
  - config parser output and driver instantiation,
  - bus/device discovery and entity claiming,
  - per-screen lifecycle (`Probe`→`PreInit`→`ScreenInit`→VT/mode ops→`CloseScreen`),
  - RAC conflict management for multi-head/shared resources,
  - dynamic module ABI/version policy.
- Also defines how drivers plug into higher-level services (colormap, DPMS, DGA, Xv, fb manager) without each driver re-implementing server-side plumbing.

**Risks / pitfalls**
- Documentation drift risk is explicitly acknowledged; some signatures/comments are old or inconsistent (`ChipIdentify` vs `Identify`, etc.).
- High complexity around resource ownership and VT transitions; incorrect save/restore or RAC flagging can cause device conflicts, hangs, or corrupted state.
- Probe/PreInit contract is strict: intrusive hardware changes at wrong phase can break multi-device systems.
- Option precedence and screen matching are nuanced; misordering assumptions can produce hard-to-diagnose config behavior.
- Loader ABI/version checks are central; mismatches fail at runtime and can look like generic module-load errors.

**Study notes**
1. Treat this chunk as architecture map first, API spec second; verify concrete behavior in current source when implementing.
2. Internalize the lifecycle timeline and mandatory fields of `ScrnInfoRec`; most integration bugs happen at phase boundaries.
3. Keep a quick reference of helper families: matching/claiming entities, option parsing, mode validation, module loading.
4. For multi-head or legacy VGA paths, study RAC + `vgahw` sections together; they are operationally coupled.
5. This chunk ends mid-`vgahw` section (“VGA Register Acce…”), so remaining register-access details likely continue in chunk 2.

### Chunk 2: `chunk-aff6e0f75f72-00002-of-00002`

## Chunk Research Notes: `sources/graphics/xserver/hw/xfree86/doc/ddxDesign.xml` (chunk `00002/00002`)

### Purpose
This chunk documents two things:
1. `vgahw` register-access abstraction via function pointers in `vgaHWRec`.
2. A step-by-step template for writing a basic unaccelerated XFree86/Xorg video driver (`ZZZ` example), including lifecycle hooks from module setup through screen teardown.

### Important Symbols and Configuration
- `vgaHWRec` + `vgaHWSetMmioFuncs()`: selects I/O-port vs MMIO-style VGA access functions.
- VGA access API surface:
  - CRTC/GR/SEQ/ATTR accessors (`writeCrtc/readCrtc`, `writeGr/readGR`, `writeSeq/readSeq`, `writeAttr/readAttr`)
  - palette/DAC controls (`enablePalette`, `disablePalette`, `writeDac*`, `readDac*`)
  - misc/enable registers (`writeMiscOut/readMiscOut`, `readEnable/writeEnable`)
- Critical attribute-controller rule: bit `0x20` handling must track `hwp->paletteEnabled` to preserve palette access state.
- Driver identity/version macros and records:
  - `ZZZ_NAME`, `ZZZ_DRIVER_NAME`, `ZZZ_*_VERSION`
  - `DriverRec ZZZ`
  - `XF86ModuleVersionInfo zzzVersRec`
- Probe/match tables:
  - `SymTabRec ZZZChipsets[]`
  - `PciChipsets ZZZPciChipsets[]`
- Per-screen private state pattern:
  - `ZZZRec` stored in `ScrnInfoRec.driverPrivate`
  - helpers `ZZZGetRec`, `ZZZFreeRec`, and macro `ZZZPTR(p)`
- Option plumbing:
  - `OptionInfoRec ZZZOptions[]`
  - `xf86CollectOptions`, `xf86ProcessOptions`, `xf86IsOptionSet`, `xf86GetOptValInteger`
- Lifecycle hooks shown as mandatory/optional:
  - Mandatory examples include `Identify`, `Probe`, `PreInit`, `ScreenInit`, `EnterVT`, `LeaveVT`, `CloseScreen`, `SaveScreen`.
  - Optional examples include `MapMem/UnmapMem`, `Save/Restore`, `ModeInit`, `FreeScreen`.

### Dependencies
- Core headers: `xf86.h`, `xf86_OSproc.h`, `xf86_ansic.h`, `xf86Resources.h`.
- Conditional headers by feature:
  - PCI: `xf86PciInfo.h`, `xf86Pci.h`
  - VGA helper: `vgaHW.h`
  - fb layers: `xf1bpp.h`, `xf4bpp.h`, `cfb*.h`
  - cursor/colormap/banking: `mipointer.h`, `micmap.h`, `mibank.h`
- Explicitly forbidden headers include internal/private and OS headers (`xf86Priv.h`, `xf86_OSlib.h`, `Xos.h`, etc.).

### Integration Role
This is design/reference documentation for DDX driver authors, tying together:
- module loader integration (`XF86ModuleData`, setup proc),
- hardware discovery (`xf86MatchDevice`, `xf86MatchPciInstances`, `xf86ConfigPciEntity`),
- mode validation and framebuffer setup (`xf86ValidateModes`, `miSetVisualTypes`, `cfb/xf*bpp ScreenInit`),
- VT and server-generation lifecycle correctness (save/restore/map/unmap/CloseScreen wrapping).

### Risks and Pitfalls Called Out by the Chunk
- `Probe()` must not alter hardware state and should avoid heavy init/allocation.
- `PreInit()` runs once per server lifetime; allocation scope must match lifetime (`ScrnInfoRec` vs `ScreenRec` data).
- `ScreenInit()` occurs before `ScreenRec`/`ScrnInfoRec` cross-link assumptions are safe.
- `SaveScreen()` must guard hardware access with active VT checks (`pScrn` valid and `pScrn->vtSema == TRUE`).
- Documentation itself appears partly stale (`NOTE: some parts ... not up to date`) and has visible prototype typos/inconsistencies (example: `vgwHWPtr`, `vgaHWptr`, `writeSeq(..., CARD8, value)`), so implementers should verify against current headers/source.

### Study Notes
- Treat this as architecture guidance, not authoritative ABI signatures.
- The chunk is strongest on lifecycle sequencing and ownership boundaries (what to do in `Probe` vs `PreInit` vs `ScreenInit`).
- For practical implementation, cross-check every symbol/prototype against the actual tree headers and current DDX driver examples before coding.
