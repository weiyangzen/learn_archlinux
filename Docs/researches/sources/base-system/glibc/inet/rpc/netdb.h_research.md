# Research: sources/base-system/glibc/inet/rpc/netdb.h

Source group: `group-002348-d4f558245f53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/inet/rpc/netdb.h`

### Purpose
Defines the RPC network database interface used by glibc for looking up RPC program metadata (name, aliases, numeric program ID), analogous to other `netdb` lookup APIs.

### Important symbols / configuration
- `struct rpcent`
  - `r_name`: canonical RPC program name
  - `r_aliases`: alias list
  - `r_number`: RPC program number
- Non-reentrant APIs:
  - `setrpcent(int stayopen)`, `endrpcent(void)`, `getrpcent(void)`
  - `getrpcbyname(const char*)`, `getrpcbynumber(int)`
- Reentrant APIs (guarded by feature macro):
  - Available only under `__USE_MISC`:
    - `getrpcbyname_r(...)`
    - `getrpcbynumber_r(...)`
    - `getrpcent_r(...)`
- ABI/headers macros:
  - Include guard `_RPC_NETDB_H`
  - Uses `__BEGIN_DECLS` / `__END_DECLS` for C++ compatibility
  - Uses `__THROW` annotations
  - Pulls `size_t` via `__need_size_t` + `<stddef.h>`

### Dependencies
- Direct includes: `<features.h>`, `<stddef.h>`
- Macro contracts from glibc internals (`__USE_MISC`, `__THROW`, decls macros)
- Designed to be included by GNU `<netdb.h>` (not standalone public top-level in GNU flow)

### Integration role
- Provides RPC-specific lookup declarations that extend the broader network database API surface.
- Serves as the type/function declaration contract for libc implementations that read RPC program entries (commonly from system RPC databases).

### Risks / caveats
- Thread safety: non-`_r` functions likely use static internal storage; callers must avoid cross-thread/shared-state assumptions.
- Feature-test sensitivity: `_r` APIs disappear unless `__USE_MISC` is enabled via feature macros.
- Buffer management burden in `_r` APIs: caller must size/provide storage; insufficient buffers will fail.

### Study notes
- This header is declaration-only: behavior, data source parsing, and error semantics are implemented elsewhere.
- Historically imported RPC header lineage is preserved; GNU cleanup notes indicate adaptation into glibc conventions.

