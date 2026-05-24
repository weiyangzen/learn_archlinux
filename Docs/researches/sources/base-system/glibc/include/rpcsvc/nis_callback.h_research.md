# Research: sources/base-system/glibc/include/rpcsvc/nis_callback.h

Source group: `group-002341-29645ec18995`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/include/rpcsvc/bootparam.h`
- **Purpose**: Thin forwarding header; exposes SunRPC bootparam interfaces via `<sunrpc/rpcsvc/bootparam.h>`.
- **Important symbols/config**: No local declarations or guards shown; behavior is entirely delegated to included header.
- **Dependencies**: `sunrpc` RPC service headers.
- **Integration role**: Compatibility include path under `glibc/include/rpcsvc/*`, so internal/external code can include `rpcsvc/bootparam.h` and still reach canonical SunRPC definitions.
- **Risks**: Include-path coupling; if downstream expects local guard/macros here, this file provides none.
- **Study notes**: Real API details live in the target header, not this wrapper.

### FILE: `sources/base-system/glibc/include/rpcsvc/nis.h`
- **Purpose**: Forwarder to NIS RPC definitions in `<nis/rpcsvc/nis.h>`.
- **Important symbols/config**: No local symbols; all type/protocol constants come from included NIS header.
- **Dependencies**: `nis` RPC service header tree.
- **Integration role**: Maintains historical `rpcsvc/nis.h` include surface while glibc internals point to namespaced NIS location.
- **Risks**: Transitive API/ABI assumptions are external to this file.
- **Study notes**: Inspect `<nis/rpcsvc/nis.h>` for protocol structs/enums.

### FILE: `sources/base-system/glibc/include/rpcsvc/nis_callback.h`
- **Purpose**: Wrapper around `<nis/rpcsvc/nis_callback.h>` plus internal prototype exposure for libnsl build.
- **Important symbols/config**: `_RPCSVC_NIS_CALLBACK_H` guard check; `_ISOMAC` gate; `libnsl_hidden_proto(xdr_obj_p)` and `libnsl_hidden_proto(xdr_cback_data)`.
- **Dependencies**: NIS callback RPC/XDR types; libnsl visibility macro machinery.
- **Integration role**: Separates public include behavior from internal symbol-visibility declarations used when building libc/libnsl internals.
- **Risks**: `_ISOMAC` misconfiguration can leak or hide internal prototypes incorrectly; hidden-proto mismatch can break internal linkage optimization.
- **Study notes**: Trace `libnsl_hidden_proto` macro definition to understand symbol version/visibility effects.

### FILE: `sources/base-system/glibc/include/rpcsvc/nis_tags.h`
- **Purpose**: Forwarder to `<nis/rpcsvc/nis_tags.h>`.
- **Important symbols/config**: No local declarations.
- **Dependencies**: NIS tags header.
- **Integration role**: Compatibility include bridge for NIS tag constants/types.
- **Risks**: All semantics are transitive; local file adds no safeguards.
- **Study notes**: Review target header for tag enums/serialization details.

### FILE: `sources/base-system/glibc/include/rpcsvc/nislib.h`
- **Purpose**: Internal-facing wrapper for NIS client/library APIs with extensive hidden prototype declarations.
- **Important symbols/config**: `__RPCSVC_NISLIB_H__` guard check, `_ISOMAC` gate, large `libnsl_hidden_proto(...)` list for lookup/list/modify/remove/add, object cloning/freeing, error formatting, group ops, bind internals, and entry traversal; explicit declaration of `__nis_domain_of`.
- **Dependencies**: `<nis/rpcsvc/nislib.h>`, libnsl visibility macros, NIS object/result/request types.
- **Integration role**: Central internal declaration hub allowing glibc/libnsl to call NIS functions with hidden visibility (reduced PLT overhead, controlled exported ABI).
- **Risks**: Prototype drift versus implementation is high-impact; hidden/public symbol mismatches can cause subtle link/runtime failures; heavy legacy NIS surface increases maintenance burden.
- **Study notes**: Cluster functions by subsystem (memory lifecycle, lookup/update ops, group mgmt, error/reporting) before deeper tracing.

### FILE: `sources/base-system/glibc/include/rpcsvc/yp.h`
- **Purpose**: Wrapper for YP/NIS protocol RPC definitions plus internal XDR prototype exposure.
- **Important symbols/config**: `__RPCSVC_YP_H__` guard check, `_ISOMAC` gate; forward `struct ypall_callback`; public `xdr_ypall` declaration; many `libnsl_hidden_proto` entries for YP XDR serializers/deserializers.
- **Dependencies**: `<nis/rpcsvc/yp.h>`, RPC `XDR`/`bool_t` types, libnsl macros.
- **Integration role**: Supplies internal linkage-visible XDR routines for YP protocol marshalling across libnsl/glibc components.
- **Risks**: XDR signature inconsistency breaks wire compatibility; duplicate declaration paths (`xdr_ypall` explicit + hidden proto) require careful consistency.
- **Study notes**: Focus on request/response pairings (`ypreq_*` with `ypresp_*`) when mapping RPC flow.

### FILE: `sources/base-system/glibc/include/rpcsvc/ypclnt.h`
- **Purpose**: Wrapper for YP client APIs with internal hidden prototypes and one explicit `yp_maplist` declaration.
- **Important symbols/config**: `__RPCSVC_YPCLNT_H__` guard check; `_ISOMAC` gate; `struct ypmaplist`; `int yp_maplist(...)`; hidden protos for bind/domain, lookup iteration (`yp_first`/`yp_next`), map metadata (`yp_master`/`yp_order`), update/all/match, and helpers.
- **Dependencies**: `<nis/rpcsvc/ypclnt.h>`, YP client-side types, libnsl macros.
- **Integration role**: Bridges public YP client API and internal optimized symbol usage.
- **Risks**: Client API is network/environment-dependent; hidden/public declaration divergence can create ABI confusion.
- **Study notes**: Separate control-plane functions (`yp_bind`, `yp_unbind`) from data-plane query functions for easier audit.

### FILE: `sources/base-system/glibc/include/rpcsvc/ypupd.h`
- **Purpose**: Wrapper for YP update protocol header with internal XDR prototype exposure.
- **Important symbols/config**: `__RPCSVC_YPUPD_H__` guard check; `_ISOMAC` gate; hidden protos for `xdr_yp_buf`, `xdr_ypdelete_args`, `xdr_ypupdate_args`.
- **Dependencies**: `<nis/rpcsvc/ypupd.h>`, RPC XDR subsystem, libnsl macros.
- **Integration role**: Ensures internal code can marshal/unmarshal YP update RPC payloads with hidden visibility control.
- **Risks**: Serialization bugs directly affect update request correctness and interoperability.
- **Study notes**: Validate these XDR routines against server-side expectations when tracing update-path issues.

