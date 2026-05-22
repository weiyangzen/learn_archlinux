# Research: sources/base-system/attr/libattr/libattr.c

## Purpose
Core compatibility implementation of the historical IRIX-style `attr_*` API on top of Linux extended attribute syscalls.

## Important symbols/config
- Namespace prefix mapping constants:
  - `user.`, `security.`, `trusted.`, legacy `xfsroot.`
- Conversion helpers:
  - `api_convert(...)`: IRIX name/flags -> Linux xattr key
  - `api_unconvert(...)`: Linux xattr key -> IRIX visible name/flag-filtered
- Core operations:
  - `attr_get`, `attr_getf`
  - `attr_set`, `attr_setf`
  - `attr_remove`, `attr_removef`
- List support:
  - `attr_list_pack(...)`: packs `attrlist_t` records with 8-byte alignment
  - `attr_list`, `attr_listf`: list and cursor-pagination behavior (`cursor->opaque[0]`)
- Multi-op emulation:
  - `attr_single`/`attr_singlef`
  - `attr_multi`/`attr_multif` loop across operations in user space
- Compatibility behavior:
  - retries `compat=0..1` to support both `trusted.` and legacy `xfsroot.` root attrs.
  - maps `ERANGE` to `E2BIG` with required size in caller length pointer.

## Dependencies
- Linux xattr libc APIs (`getxattr`/`setxattr` variants, list/remove).
- Public ABI types/macros from `<attr/attributes.h>` (`ATTR_*`, `attrlist_t`, `attr_multiop_t`).
- Standard C/string/error facilities.

## Integration role
This is the library’s main exported behavior layer. Higher-level tools and legacy consumers call these stable interfaces while underlying kernel/libc naming and syscall details are normalized here.

## Risks
- Uses fixed stack buffers (`MAXNAMELEN+16`, `MAXLISTLEN+1`); limits are explicit but can constrain extreme workloads.
- `attr_list`/`attr_listf` cursor and packing logic is subtle; easy regression area for ABI-structure compatibility.
- `attr_multi*` are not atomic transactions on Linux; partial effects can occur across operation arrays.

## Study notes
- `attr_multi*` validates only `ATTR_DONTFOLLOW` in top-level flags per manpage semantics.
- Deprecated declaration warnings are locally suppressed around helper wrappers, indicating API age and compatibility focus.
- If modifying prefix logic, keep both conversion directions and compat retry behavior symmetric.
