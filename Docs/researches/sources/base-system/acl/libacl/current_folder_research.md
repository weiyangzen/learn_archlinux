# Folder Research: sources/base-system/acl/libacl

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 56
- Recursive files: 56
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/libacl/Makemodule.am`

- Status: `OK`
- Autotools module fragment that defines how `libacl.la` is built, versioned, and linked in the ACL project.
- - `LT_CURRENT`, `LT_AGE`, `LTVERSION`: libtool ABI version triplet.

### `sources/base-system/acl/libacl/__acl_extended_file.c`

- Status: `OK`
- Implements internal helper `__acl_extended_file` that checks whether a path has extended ACLs beyond minimal mode-equivalent ACL entries.
- - `__acl_extended_file(const char *path_p, ssize_t (*fun)(...))`.

### `sources/base-system/acl/libacl/__acl_extended_file.h`

- Status: `OK`
- Private header declaring the `__acl_extended_file` helper.
- - `int __acl_extended_file(const char *path_p, ssize_t (*)(...));`

### `sources/base-system/acl/libacl/__acl_from_xattr.c`

- Status: `OK`
- Parses raw Linux ACL xattr bytes into internal ACL objects and returns external `acl_t` handle.
- - `__acl_from_xattr(const char *ext_acl_p, size_t size)`.

### `sources/base-system/acl/libacl/__acl_from_xattr.h`

- Status: `OK`
- Private declaration for xattr-to-ACL conversion helper.
- - `acl_t __acl_from_xattr(const char *ext_acl_p, size_t size);`

### `sources/base-system/acl/libacl/__acl_reorder_obj_p.c`

- Status: `OK`
- Maintains canonical ACL entry order, both incrementally (`__acl_reorder_entry_obj_p`) and bulk (`__acl_reorder_obj_p`).
- - Comparator `__acl_entry_p_compare` sorts by `etag`, then qualifier ID.

### `sources/base-system/acl/libacl/__acl_to_any_text.c`

- Status: `OK`
- Internal formatter that renders ACL objects into textual forms used by `acl_to_text` and `acl_to_any_text`.
- - `__acl_to_any_text(acl_t acl, ssize_t *len_p, const char *prefix, char separator, const char *suffix, int options)`.

### `sources/base-system/acl/libacl/__acl_to_xattr.c`

- Status: `OK`
- Serializes an internal ACL object into Linux xattr binary format.
- - `__acl_to_xattr(const acl_obj *acl_obj_p, size_t *size)`.

### `sources/base-system/acl/libacl/__acl_to_xattr.h`

- Status: `OK`
- Private prototype for ACL-to-xattr serializer.
- - `char *__acl_to_xattr(const acl_obj *acl_obj_p, size_t *size);`

### `sources/base-system/acl/libacl/__apply_mask_to_mode.c`

- Status: `OK`
- Applies ACL mask permissions onto a POSIX mode’s group bits, mainly for ACL-to-mode fallback paths.
- - `__acl_apply_mask_to_mode(mode_t *mode, acl_t acl)` compiled only when required ACL APIs exist.

### `sources/base-system/acl/libacl/__libobj.c`

- Status: `OK`
- Implements low-level object lifecycle and type-checking primitives used by all internal ACL object wrappers.
- - Allocation: `__acl_new_var_obj_p`, `__acl_new_obj_p_here`.

### `sources/base-system/acl/libacl/acl_add_perm.c`

- Status: `OK`
- Implements POSIX API `acl_add_perm` to set permission bits in an ACL permset.
- - `acl_add_perm(acl_permset_t permset_d, acl_perm_t perm)`.

### `sources/base-system/acl/libacl/acl_calc_mask.c`

- Status: `OK`
- Computes/recomputes ACL mask entry permissions from group-class entries.
- - `acl_calc_mask(acl_t *acl_p)`.

### `sources/base-system/acl/libacl/acl_check.c`

- Status: `OK`
- Performs semantic ACL validation and detailed error classification.
- - `acl_check(acl_t acl, int *last)` returns `0`, `-1`, or specific `ACL_*_ERROR` codes.

### `sources/base-system/acl/libacl/acl_clear_perms.c`

- Status: `OK`
- Implements POSIX `acl_clear_perms` by resetting an entry permset to no permissions.
- - `acl_clear_perms(acl_permset_t permset_d)`.

### `sources/base-system/acl/libacl/acl_cmp.c`

- Status: `OK`
- Compares two ACLs for semantic equality under canonical ordering.
- - `acl_cmp(acl_t acl1, acl_t acl2)` returns `0` equal, `1` different, `-1` on invalid handles.

### `sources/base-system/acl/libacl/acl_copy_entry.c`

- Status: `OK`
- Copies one ACL entry’s content into another entry object.
- - `acl_copy_entry(acl_entry_t dest_d, acl_entry_t src_d)`.

### `sources/base-system/acl/libacl/acl_copy_ext.c`

- Status: `OK`
- Exports internal ACL object to legacy external `struct __acl` memory representation.
- - `acl_copy_ext(void *buf_p, acl_t acl, ssize_t size)`.

### `sources/base-system/acl/libacl/acl_copy_int.c`

- Status: `OK`
- Imports legacy external binary ACL (`struct __acl`) into internal ACL object form.
- - `acl_copy_int(const void *buf_p)`.

### `sources/base-system/acl/libacl/acl_create_entry.c`

- Status: `OK`
- Creates new ACL entry objects and appends them to the ACL ring; exposes public `acl_create_entry`.
- - Internal `__acl_create_entry_obj(acl_obj *acl_obj_p)` allocates from prealloc pool or malloc.

### `sources/base-system/acl/libacl/acl_delete_def_file.c`

- Status: `OK`
- Deletes default ACL xattr from a path.
- - `acl_delete_def_file(const char *path_p)` calls `removexattr(path_p, ACL_EA_DEFAULT)`.

### `sources/base-system/acl/libacl/acl_delete_entry.c`

- Status: `OK`
- Removes an ACL entry from an ACL object and frees its storage.
- - `acl_delete_entry(acl_t acl, acl_entry_t entry_d)`.

### `sources/base-system/acl/libacl/acl_delete_perm.c`

- Status: `OK`
- Implements POSIX `acl_delete_perm` to clear selected permission bits.
- - `acl_delete_perm(acl_permset_t permset_d, acl_perm_t perm)`.

### `sources/base-system/acl/libacl/acl_dup.c`

- Status: `OK`
- Creates a deep copy of an ACL object and its entries.
- - `acl_dup(acl_t acl)` allocates destination with prealloc count equal to source `aused`.

### `sources/base-system/acl/libacl/acl_entries.c`

- Status: `OK`
- Returns number of entries in an ACL object.
- - `acl_entries(acl_t acl)` returns `aused` or `-1` for invalid handle.

### `sources/base-system/acl/libacl/acl_equiv_mode.c`

- Status: `OK`
- Determines whether an ACL is equivalent to plain Unix mode bits and optionally computes resulting mode.
- - `acl_equiv_mode(acl_t acl, mode_t *mode_p)`.

### `sources/base-system/acl/libacl/acl_error.c`

- Status: `OK`
- Maps ACL validation error codes to human-readable localized messages.
- - `acl_error(int code)` handles `ACL_MULTI_ERROR`, `ACL_DUPLICATE_ERROR`, `ACL_MISS_ERROR`, `ACL_ENTRY_ERROR`.

### `sources/base-system/acl/libacl/acl_extended_fd.c`

- Status: `OK`
- Checks whether a file descriptor has extended ACL information beyond minimal ACL baseline.
- - `acl_extended_fd(int fd)`.

### `sources/base-system/acl/libacl/acl_extended_file.c`

- Status: `OK`
- Public API wrapper that checks for extended ACLs on a path while following symlinks.
- - `acl_extended_file(const char *path_p)` delegates to `__acl_extended_file(path_p, getxattr)`.

### `sources/base-system/acl/libacl/acl_extended_file_nofollow.c`

- Status: `OK`
- Public API wrapper that checks for extended ACLs on a path without following symlinks.
- - `acl_extended_file_nofollow(const char *path_p)` delegates to `__acl_extended_file(path_p, lgetxattr)`.

### `sources/base-system/acl/libacl/acl_free.c`

- Status: `OK`
- Implements object destruction for ACL library objects, including full ACL graph cleanup.
- - Internal `__acl_free_acl_obj(acl_obj *acl_obj_p)` frees all entry nodes, prealloc block, and ACL object.

### `sources/base-system/acl/libacl/acl_from_mode.c`

- Status: `OK`
- Constructs a minimal three-entry ACL from Unix mode bits.
- - `acl_from_mode(mode_t mode)` creates entries: `ACL_USER_OBJ`, `ACL_GROUP_OBJ`, `ACL_OTHER`.

### `sources/base-system/acl/libacl/acl_from_text.c`

- Status: `OK`
- Parses textual ACL representation into mutable ACL object.
- - `acl_from_text(const char *buf_p)` loops through comma/newline-separated entries.

### `sources/base-system/acl/libacl/acl_get_entry.c`

- Status: `OK`
- Implements ACL entry iterator API over internal ring list.
- - `acl_get_entry(acl_t acl, int entry_id, acl_entry_t *entry_p)`.

### `sources/base-system/acl/libacl/acl_get_fd.c`

- Status: `OK`
- Fetches access ACL from file descriptor, decoding xattr or synthesizing from mode when absent.
- - `acl_get_fd(int fd)`.

### `sources/base-system/acl/libacl/acl_get_file.c`

- Status: `OK`
- Reads access or default ACL for a filesystem path, with mode/default fallbacks.
- - `acl_get_file(const char *path_p, acl_type_t type)`.

### `sources/base-system/acl/libacl/acl_get_perm.c`

- Status: `OK`
- Tests whether specified permission bits are set in a permset.
- - `acl_get_perm(acl_permset_t permset_d, acl_perm_t perm)`.

### `sources/base-system/acl/libacl/acl_get_permset.c`

- Status: `OK`
- Returns mutable permission-set handle for a given ACL entry.
- - `acl_get_permset(acl_entry_t entry_d, acl_permset_t *permset_p)`.

### `sources/base-system/acl/libacl/acl_get_qualifier.c`

- Status: `OK`
- Extracts a copy of user/group qualifier ID from a named ACL entry.
- - `acl_get_qualifier(acl_entry_t entry_d)`.

### `sources/base-system/acl/libacl/acl_get_tag_type.c`

- Status: `OK`
- Reads the tag type of an ACL entry.
- - `acl_get_tag_type(acl_entry_t entry_d, acl_tag_t *tag_type_p)`.

### `sources/base-system/acl/libacl/acl_init.c`

- Status: `OK`
- Initializes ACL objects, including optional preallocated entry storage.
- - Internal `__acl_init_obj(int count)` sets ring sentinel, cursor, and prealloc window.

### `sources/base-system/acl/libacl/acl_set_fd.c`

- Status: `OK`
- Writes access ACL to an open file descriptor via xattr.
- - `acl_set_fd(int fd, acl_t acl)`.

### `sources/base-system/acl/libacl/acl_set_file.c`

- Status: `OK`
- Writes access/default ACL xattr to a path.
- - `acl_set_file(const char *path_p, acl_type_t type, acl_t acl)`.

### `sources/base-system/acl/libacl/acl_set_permset.c`

- Status: `OK`
- Assigns a permission set object to an ACL entry.
- - `acl_set_permset(acl_entry_t entry_d, acl_permset_t permset_d)`.

### `sources/base-system/acl/libacl/acl_set_qualifier.c`

- Status: `OK`
- Sets qualifier ID on user/group ACL entries.
- - `acl_set_qualifier(acl_entry_t entry_d, const void *tag_qualifier_p)`.

### `sources/base-system/acl/libacl/acl_set_tag_type.c`

- Status: `OK`
- Sets ACL entry tag type with validation against supported POSIX ACL tag constants.
- - `acl_set_tag_type(acl_entry_t entry_d, acl_tag_t tag_type)`.

### `sources/base-system/acl/libacl/acl_size.c`

- Status: `OK`
- Reports serialized size needed for legacy `struct __acl` buffer representation.
- - `acl_size(acl_t acl)` returns `sizeof(struct __acl) + aused * sizeof(struct __acl_entry)`.

### `sources/base-system/acl/libacl/acl_to_any_text.c`

- Status: `OK`
- Public wrapper exposing flexible ACL text formatting options.
- - `acl_to_any_text(acl_t acl, const char *prefix, char separator, int options)`.

### `sources/base-system/acl/libacl/acl_to_text.c`

- Status: `OK`
- Public API to render ACL in conventional multiline textual form.
- - `acl_to_text(acl_t acl, ssize_t *len_p)`.

### `sources/base-system/acl/libacl/acl_valid.c`

- Status: `OK`
- POSIX validation wrapper that maps `acl_check` result to `0/-1` + errno style.
- - `acl_valid(acl_t acl)`.

### `sources/base-system/acl/libacl/byteorder.h`

- Status: `OK`
- Defines little-endian conversion macros for 16/32-bit ACL wire fields.
- - On big-endian builds: byte-swap implementations for `le16_to_cpu`/`le32_to_cpu` and inverse aliases.

### `sources/base-system/acl/libacl/libacl.h`

- Status: `OK`
- Central private header defining internal ACL object model, macros, and private function prototypes.
- - Object types: `acl_obj`, `acl_entry_obj`, `acl_permset_obj`, `qualifier_obj`.

### `sources/base-system/acl/libacl/libobj.h`

- Status: `OK`
- Private generic object utility header for magic-checked handle conversion and memory helpers.
- - Conversion macros: `ext2int`, `int2ext`.

### `sources/base-system/acl/libacl/perm_copy.h`

- Status: `OK`
- Feature-override header for permission-copy utilities, forcing availability macros for ACL-related APIs.
- - Defines `HAVE_ACL_*` and related config flags to `1` for key ACL functions/headers.

### `sources/base-system/acl/libacl/perm_copy_fd.c`

- Status: `OK`
- Copies permission metadata (mode + access ACL) from source FD/path to destination FD/path, with graceful fallback when ACLs unsupported.
- - Main API: `perm_copy_fd(const char *src_path, int src_fd, const char *dst_path, int dst_fd, struct error_context *ctx)`.

### `sources/base-system/acl/libacl/perm_copy_file.c`

- Status: `OK`
- Copies permissions between filesystem paths, including access ACL and directory default ACL when available.
- - Main API: `perm_copy_file(const char *src_path, const char *dst_path, struct error_context *ctx)`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
