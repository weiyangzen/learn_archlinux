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
