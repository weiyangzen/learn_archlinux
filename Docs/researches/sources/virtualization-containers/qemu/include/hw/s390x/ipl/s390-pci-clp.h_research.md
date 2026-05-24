# Research: sources/virtualization-containers/qemu/include/hw/s390x/ipl/s390-pci-clp.h

Source group: `group-036416-911c49cffd3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/ipl/qipl.h`

**Purpose**
Defines packed S/390 IPL (Initial Program Load) data layouts used by QEMU for boot handoff, including the small fixed-location QEMU IPL parameter area and multiple IPL block variants (CCW/FCP/PCI/PV/QEMU-SCSI).

**Important symbols / configuration**
- `QIPL_ADDRESS` (`0xcc`): absolute memory location for `QemuIplParameters`.
- `LOADPARM_LEN` and `NO_LOADPARM`: fixed 8-byte load parameter handling.
- `enum S390IplType`: boot source/type IDs (`CCW`, `FCP`, `PCI`, `PV`, `QEMU_SCSI`), with `QEMU_DEFAULT_IPL`.
- `QemuIplParameters`:
  - Explicit alignment comment: structure is placed at non-8-byte-aligned absolute address.
  - Must stay within 28 bytes total.
  - Contains boot menu flags (`QIPL_FLAG_BM_OPTS_*`), timeout, chaining fields (`chain_len`, `next_iplb`).
- `IplParameterBlock` union:
  - Common IPL block header fields (`len`, `version`, `pbt`, `flags`, `loadparm`) plus type-specific payload union (`ccw/fcp/pv/scsi/pci`).
  - Alternate overlay exposes `devno` at fixed offset and reserves up to `4096` bytes.
- PV/FCP structs include trailing flexible/zero-length arrays (`components[0]`, `scp_data[0]`) for variable payload.

**Dependencies**
- Relies on fixed-width integer types and `QEMU_PACKED` packing macro.
- Implicitly tied to external firmware/boot ABI expectations for field offsets/sizes.

**Integration role**
Acts as the canonical ABI contract between QEMU s390x boot logic and consumer firmware/guest boot loaders for constructing/parsing IPL blocks and QEMU-specific boot metadata.

**Risks**
- High ABI fragility: any field reorder/size/alignment drift can break boot interoperability.
- Non-natural alignment at `0xcc` plus 64-bit fields increases unaligned-access sensitivity.
- Zero-length array patterns require careful bounds management by producers/consumers.
- Reserved fields likely expected zeroed; nonzero values can cause compatibility issues.

**Study notes**
- Verify exact offsets with `sizeof`/`offsetof` checks in code paths that serialize these blocks.
- Track where `pbt` maps to `S390IplType` values and where `next_iplb` chaining is consumed.
- Confirm all writers consistently zero reserved regions before exposing buffers.

---

### FILE: `sources/virtualization-containers/qemu/include/hw/s390x/ipl/s390-pci-clp.h`

**Purpose**
Defines packed request/response wire formats, constants, and response codes for s390 CLP (Call Logical Processor) PCI-related commands in 4K logical-processor communication blocks.

**Important symbols / configuration**
- Core sizing constants:
  - `CLP_BLK_SIZE` = `4096`, `LIST_PCI_HDR_LEN` = `32`.
  - `CLP_FH_LIST_NR_ENTRIES` computes max list entries fitting the response block.
- Command codes:
  - `CLP_LIST_PCI`, `CLP_QUERY_PCI_FN`, `CLP_QUERY_PCI_FNGRP`, `CLP_SET_PCI_FN`.
- Response/result codes:
  - Generic (`CLP_RC_OK`, `CLP_RC_FMT`, `CLP_RC_LEN`, etc.) and command-specific (`CLP_RC_SETPCIFN_*`, `CLP_RC_LISTPCI_BADRT`, etc.).
- Shared headers:
  - `ClpReqHdr {len, cmd}` and `ClpRspHdr {len, rsp}`.
- Main payload structs:
  - List/query/group/set PCI request+response packets with fixed reserved fields and bit masks (`CLP_MASK_FMT`, `CLP_RSP_QPCI_MASK_UTIL`, `CLP_RSP_QPCIG_*`).
- Aggregates:
  - `ClpReqRsp*` combined structs bundle request+response for each operation.

**Dependencies**
- Depends on fixed-width integer types and `QEMU_PACKED`.
- Layouts are protocol-bound to s390 CLP expectations and PCI function metadata conventions (`fid`, `fh`, BAR info, DMA ranges).

**Integration role**
Provides protocol schema used by s390 PCI emulation/control paths to decode guest CLP requests and encode compliant responses for PCI discovery, query, grouping, and state changes.

**Risks**
- Strict binary protocol: incorrect `len`, `fmt`, reserved fields, or bit masks can yield rejection (`CLP_RC_*` errors).
- Computed entry capacity must remain consistent with struct packing; packing changes can silently break list responses.
- Security/stability risk if function handles (`fh`) and DMA-space fields are not validated before use.
- Endianness/packing assumptions are critical in cross-component communication.

**Study notes**
- Trace handlers for each command code to see validation order (`len`, reserved-zero checks, format mask checks).
- Confirm how `resume_token` paging is implemented for `LIST_PCI`.
- Map operation control (`oc`) semantics in `Set PCI function` to state transitions (enable/disable, error handling).

