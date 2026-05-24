# Research: sources/virtualization-containers/qemu/include/hw/pci-bridge/cxl_downstream_port.h

Source group: `group-036408-5c41748670ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/pci-bridge/cxl_downstream_port.h`
**Purpose**
Declares the minimal public interface for a CXL downstream port type and exposes access to its reset-related physical port state.

**Important symbols / configuration**
- `typedef struct CXLDownstreamPort CXLDownstreamPort;`
  - Opaque forward declaration, implying implementation details are intentionally hidden from includers.
- `CXLPhyPortPerst *cxl_dsp_get_perst(CXLDownstreamPort *dsp);`
  - Accessor for `PERST#`-related state (`CXLPhyPortPerst`) of a downstream port.

**Dependencies**
- `include/hw/cxl/cxl_port.h` for `CXLPhyPortPerst` and CXL port-layer types.

**Integration role**
Acts as a narrow bridge-facing API for code that needs downstream-port reset/control interaction without requiring full struct visibility.

**Risks**
- Opaque type limits misuse, but callers must handle possible null/invalid pointers per implementation contract (not visible here).
- If include paths differ across tree layout, `"include/hw/cxl/cxl_port.h"` may be fragile versus `"hw/cxl/..."` style includes used elsewhere.

**Study notes**
Follow implementations/references of `cxl_dsp_get_perst()` to understand reset sequencing and how PERST state propagates into link/device initialization.

---

### `sources/virtualization-containers/qemu/include/hw/pci-bridge/cxl_upstream_port.h`
**Purpose**
Defines the concrete `CXLUpstreamPort` device object layout for a CXL upstream PCIe port, including CXL component state, control interface, reset state, link properties, and DOE/CDAT capability data.

**Important symbols / configuration**
- Include guard macro: `CXL_USP_H` (end comment says `CXL_SUP_H`, likely comment typo only).
- `typedef struct CXLUpstreamPort { ... } CXLUpstreamPort;`
  - `PCIEPort parent_obj`: QOM inheritance base.
  - `CXLComponentState cxl_cstate`: CXL component/device state.
  - `CXLCCI swcci`: CXL command/control interface state.
  - `CXLPhyPortPerst perst`: physical reset state.
  - `PCIExpLinkSpeed speed`, `PCIExpLinkWidth width`, `bool flitmode`: link configuration/runtime mode.
  - `DOECap doe_cdat`: DOE capability storage, likely for CDAT transport.
  - `uint64_t sn`: serial-number-like identifier.

**Dependencies**
- PCIe core and port types: `hw/pci/pcie.h`, `hw/pci/pcie_port.h`
- CXL core/port types: `hw/cxl/cxl.h`, `hw/cxl/cxl_port.h`

**Integration role**
Provides the shared data contract used by upstream-port implementation code, class init, config-space capability wiring, and CXL protocol/control plumbing.

**Risks**
- Public struct exposure increases ABI/internal coupling: field changes can ripple across users.
- Link fields (`speed`, `width`, `flitmode`) require consistency with negotiated PCIe/CXL behavior; mismatches can cause emulation inaccuracies.
- Mixed control/data capability fields (`swcci`, `doe_cdat`) imply multiple subsystems must initialize in correct order.

**Study notes**
Map where each field is initialized/reset/migrated; verify whether `sn` and DOE/CDAT are guest-visible and migration-stable.

---

### `sources/virtualization-containers/qemu/include/hw/pci-bridge/pci_expander_bridge.h`
**Purpose**
Declares CXL-specific register hookup for a PCI expander bridge path.

**Important symbols / configuration**
- `void pxb_cxl_hook_up_registers(CXLState *state, PCIBus *bus, Error **errp);`
  - Connects CXL state with a PCI bus and reports failures via QEMU `Error**`.

**Dependencies**
- `hw/cxl/cxl.h` for `CXLState`; relies on `PCIBus`/`Error` declarations reachable through included headers or prior includes.

**Integration role**
Likely called during machine/device initialization to attach/register CXL-related interfaces on expander bridge buses.

**Risks**
- Error-handling contract (`errp`) must be followed consistently; silent failures would break CXL discoverability.
- Ordering sensitivity: hookup probably must occur after bus/state creation and before guest enumeration.

**Study notes**
Trace all callers of `pxb_cxl_hook_up_registers()` to identify initialization sequence and failure paths.

---

### `sources/virtualization-containers/qemu/include/hw/pci-bridge/simba.h`
**Purpose**
Defines QOM type/interface for the Simba PCI bridge device (`pbm-bridge`), a legacy bridge model in QEMU.

**Important symbols / configuration**
- `struct SimbaPCIBridge { PCIBridge parent_obj; };`
  - Thin subclass with no extra public fields.
- `#define TYPE_SIMBA_PCI_BRIDGE "pbm-bridge"`
- `OBJECT_DECLARE_SIMPLE_TYPE(SimbaPCIBridge, SIMBA_PCI_BRIDGE)`

**Dependencies**
- `hw/pci/pci_bridge.h` for `PCIBridge`
- `qom/object.h` for QOM macros/type machinery

**Integration role**
Registers a named bridge type for machine models that instantiate this specific PCI bridge behavior.

**Risks**
- No explicit extension fields here; behavior lives entirely in source/class methods, so regressions are likely implementation-side, not header-side.
- Type-name compatibility (`"pbm-bridge"`) is externally significant for machine definitions and CLI/object creation.

**Study notes**
Inspect corresponding `.c` file for class init, bridge windows, interrupt routing, and any migration state.

---

### `sources/virtualization-containers/qemu/include/hw/pci-bridge/xio3130_downstream.h`
**Purpose**
Defines the QOM type name constant for the TI XIO3130 downstream PCIe switch port device.

**Important symbols / configuration**
- `#define TYPE_XIO3130_DOWNSTREAM "xio3130-downstream"`

**Dependencies**
- None in this header beyond standard preprocessing; intentionally minimal.

**Integration role**
Provides a stable type identifier used by device creation/registration code and machine configuration.

**Risks**
- String constant is part of object-creation contract; accidental rename would break compatibility.
- No struct/API declarations here, so consumers must include additional headers for concrete interaction.

**Study notes**
Find where `TYPE_XIO3130_DOWNSTREAM` is registered and instantiated to understand capabilities, properties, and hotplug behavior.

