# Research: sources/gaming/wine/dlls/rpcrt4/ndr_marshall.c

Source group: `group-019384-dee656cc5d0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/rpcrt4/ndr_marshall.c`

- **Purpose:** Core NDR engine for Wine `rpcrt4`; implements marshalling, unmarshalling, buffer sizing, memory sizing, and freeing for most `FC_*` format descriptors used by MIDL-generated stubs.
- **Important symbols/configuration:**  
  - Dispatch tables: `NdrMarshaller`, `NdrUnmarshaller`, `NdrBufferSizer`, `NdrMemorySizer`, `NdrFreer` (indexed by `FC_* & NDR_TABLE_MASK`).  
  - Alignment/endian helpers: `align_*`, `NDR_LOCAL_UINT32_READ/WRITE`, little/big-endian macros.  
  - Safety helpers: `safe_multiply`, `validate_size`, `safe_buffer_increment`, `safe_buffer_length_increment`, `validate_string_data`.  
  - Allocation tracking: `NdrAllocate`, `NDR_MEMORY_LIST` (`MEML_MAGIC`), plus `NdrAllocateZero`/`NdrFree`.  
  - Pointer/object/full-pointer handling: `Pointer*`, `EmbeddedPointer*`, `NDR_POINTER_ID`, `PointerBufferMark`/`PointerLength`.  
  - Complex/array/union machinery: `Complex*`, `array_*` helpers, `union_arm_*`, `Ndr*Array*`, `Ndr*Struct*`, `Ndr*Union*`.  
  - User/context/correlation hooks: `NdrUserMarshal*`, `NdrContextHandle*`, `NdrCorrelationInitialize`.
- **Dependencies:** Uses `rpcndr.h`/`ndrtypes.h` format codes and `MIDL_STUB_MESSAGE`; relies on external rpcrt4 helpers (`NdrFullPointer*`, `NDRCContext*`, `NDRSContext*`, rundown tables, user-marshal quadruples).
- **Integration role:** Main execution path used by generated proxy/stub code; `ndr_misc.h` declares the function-pointer interfaces this file populates. `ndr_ole.c` plugs COM interface pointer handling into these dispatch paths.
- **Risks / gaps:**  
  - Multiple explicit stubs/FIXMEs: `NdrConvert`, `NdrConvert2`, `NdrByteCountPointer*`, `NdrXmitOrRepAs*`, `NdrConformantStructMemorySize`, `NdrCorrelationPass`, `NdrClearOutParameters`.  
  - High complexity around split pointer/data streams (`PointerBufferMark`/`PointerLength`) and recursive complex types; easy regression area.  
  - Some paths still use direct typed pointer reads/writes and legacy assumptions; portability/alignment-sensitive behavior is concentrated here.
- **Study notes:**  
  - Best reading order: dispatch tables → base types → pointer paths → array helpers → complex struct/array → unions → user/context marshalling.  
  - For bug triage, follow `FC_*` opcode from table entry to helper chain; most correctness issues are in count/offset/align transitions.

---

## `sources/gaming/wine/dlls/rpcrt4/ndr_misc.h`

- **Purpose:** Shared NDR helper header defining core marshalling function-pointer types and central helper declarations used across rpcrt4 NDR implementation files.
- **Important symbols/configuration:**  
  - `ComputeConformanceOrVariance(...)` plus inline wrappers `ComputeConformance(...)` and `ComputeVariance(...)`.  
  - Function typedefs: `NDR_MARSHALL`, `NDR_UNMARSHALL`, `NDR_BUFFERSIZE`, `NDR_MEMORYSIZE`, `NDR_FREE`.  
  - Extern dispatch tables: `NdrMarshaller[]`, `NdrUnmarshaller[]`, `NdrBufferSizer[]`, `NdrMemorySizer[]`, `NdrFreer[]`.  
  - `ComplexStructSize(...)` declaration.
- **Dependencies:** Pulls in `rpcndr.h` and Win32 types; tightly coupled to `MIDL_STUB_MESSAGE` layout and `FC_*`-driven flow in `ndr_marshall.c`.
- **Integration role:** Contract layer between generated/consumer code and concrete marshalling implementations; keeps function families consistent across translation units.
- **Risks / gaps:**  
  - Wrapper `ComputeVariance` uses temporary `ULONG_PTR` then writes back to `ULONG ActualCount`; truncation behavior depends on caller assumptions.  
  - Header exposes raw low-level contracts with little invariants documentation; callers must already honor format/wire semantics.
- **Study notes:**  
  - Use this header as the map of “what operations exist per format code” before diving into the large implementation file.

---

## `sources/gaming/wine/dlls/rpcrt4/ndr_ole.c`

- **Purpose:** OLE/COM-specific NDR callouts, mainly interface pointer (`FC_IP`) marshalling/unmarshalling via `CoMarshalInterface`/`CoUnmarshalInterface`.
- **Important symbols/configuration:**  
  - `RpcStreamImpl`: lightweight `IStream` over RPC buffer (`DWORD size` + blob payload) so COM marshalling can target NDR buffers.  
  - `get_ip_iid(...)`: resolves IID from `FC_IP` format (constant IID or expression-evaluated).  
  - Interface pointer handlers: `NdrInterfacePointerMarshall/Unmarshall/BufferSize/MemorySize/Free`.  
  - COM allocator wrappers: `NdrOleAllocate`, `NdrOleFree`.  
  - PS factory helpers: `create_proxy(...)`, `create_stub(...)` via `CoGetPSClsid` + `IPSFactoryBuffer`.
- **Dependencies:** COM/OLE APIs (`objbase.h`), RPC proxy/stub infra (`rpcproxy.h`, `cpsf.h`), and NDR core contracts from `ndr_misc.h`.
- **Integration role:** Supplies the `FC_IP` branch used by `ndr_marshall.c` dispatch tables, bridging generic NDR serialization with COM standard marshaling.
- **Risks / gaps:**  
  - File-level TODO: wire protocol not fully matching MS/RPC yet.  
  - Many `IStream` methods are `E_NOTIMPL` stubs (works only for required marshal/unmarshal subset).  
  - `RpcStream_Write` bound check uses `This->data + cb` instead of `This->data + This->pos + cb`, which is a likely bounds-check defect for nonzero positions.
- **Study notes:**  
  - For COM pointer bugs, trace: `NdrInterfacePointer*` → `RpcStream_Create` → `CoMarshalInterface/CoUnmarshalInterface` and check `size`/buffer cursor transitions.

