# Folder Research: sources/base-system/acl/man/man3

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 40
- Recursive files: 40
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/man/man3/Makemodule.am`

- Status: `OK`
- Automake fragment that declares the distributable ACL section-3 manpages for the `acl` package.
- - `dist_man_MANS += ...`: appends the full list of man3 pages to distribution artifacts.

### `sources/base-system/acl/man/man3/acl_add_perm.3`

- Status: `OK`
- Documents `acl_add_perm(3)`, which adds one permission bit to an ACL permission set.
- - Function: `int acl_add_perm(acl_permset_t permset_d, acl_perm_t perm)`.

### `sources/base-system/acl/man/man3/acl_calc_mask.3`

- Status: `OK`
- Documents `acl_calc_mask(3)`, which computes/updates `ACL_MASK` permissions from group-class entries.
- - Function: `int acl_calc_mask(acl_t *acl_p)`.

### `sources/base-system/acl/man/man3/acl_check.3`

- Status: `OK`
- Documents Linux-specific `acl_check(3)` validation with detailed positive error codes.
- - Function: `int acl_check(acl_t acl, int *last)`.

### `sources/base-system/acl/man/man3/acl_clear_perms.3`

- Status: `OK`
- Documents `acl_clear_perms(3)`, which removes all permissions from an ACL permission set.
- - Function: `int acl_clear_perms(acl_permset_t permset_d)`.

### `sources/base-system/acl/man/man3/acl_cmp.3`

- Status: `OK`
- Documents Linux-specific `acl_cmp(3)` equality comparison between ACL objects.
- - Function: `int acl_cmp(acl_t acl1, acl_t acl2)`.

### `sources/base-system/acl/man/man3/acl_copy_entry.3`

- Status: `OK`
- Documents `acl_copy_entry(3)`, copying one ACL entry into another existing entry descriptor.
- - Function: `int acl_copy_entry(acl_entry_t dest_d, acl_entry_t src_d)`.

### `sources/base-system/acl/man/man3/acl_copy_ext.3`

- Status: `OK`
- Documents `acl_copy_ext(3)`, exporting internal ACL representation into a contiguous external buffer.
- - Function: `ssize_t acl_copy_ext(void *buf_p, acl_t acl, ssize_t size)`.

### `sources/base-system/acl/man/man3/acl_copy_int.3`

- Status: `OK`
- Documents `acl_copy_int(3)`, importing ACL from external serialized form into libacl internal form.
- - Function: `acl_t acl_copy_int(const void *buf_p)`.

### `sources/base-system/acl/man/man3/acl_create_entry.3`

- Status: `OK`
- Documents `acl_create_entry(3)`, which appends a new entry to an ACL object.
- - Function: `int acl_create_entry(acl_t *acl_p, acl_entry_t *entry_p)`.

### `sources/base-system/acl/man/man3/acl_delete_def_file.3`

- Status: `OK`
- Documents `acl_delete_def_file(3)`, removing a directory default ACL by path.
- - Function: `int acl_delete_def_file(const char *path_p)`.

### `sources/base-system/acl/man/man3/acl_delete_entry.3`

- Status: `OK`
- Documents `acl_delete_entry(3)`, which removes one entry from an ACL object.
- - Function: `int acl_delete_entry(acl_t acl, acl_entry_t entry_d)`.

### `sources/base-system/acl/man/man3/acl_delete_perm.3`

- Status: `OK`
- Documents `acl_delete_perm(3)`, removing one permission bit from an ACL permission set.
- - Function: `int acl_delete_perm(acl_permset_t permset_d, acl_perm_t perm)`.

### `sources/base-system/acl/man/man3/acl_dup.3`

- Status: `OK`
- Documents `acl_dup(3)`, deep-copying an ACL object into new working storage.
- - Function: `acl_t acl_dup(acl_t acl)`.

### `sources/base-system/acl/man/man3/acl_entries.3`

- Status: `OK`
- Documents Linux-specific `acl_entries(3)`, returning count of entries in an ACL.
- - Function: `int acl_entries(acl_t acl)`.

### `sources/base-system/acl/man/man3/acl_equiv_mode.3`

- Status: `OK`
- Documents Linux-specific `acl_equiv_mode(3)` for determining whether ACL can be represented by classic `mode_t` bits.
- - Function: `int acl_equiv_mode(acl_t acl, mode_t *mode_p)`.

### `sources/base-system/acl/man/man3/acl_error.3`

- Status: `OK`
- Documents Linux-specific `acl_error(3)`, mapping `acl_check` codes to human-readable messages.
- - Function: `const char *acl_error(int code)`.

### `sources/base-system/acl/man/man3/acl_extended_fd.3`

- Status: `OK`
- Documents Linux-specific `acl_extended_fd(3)`, checking whether a file descriptor has an extended access ACL.
- - Function: `int acl_extended_fd(int fd)`.

### `sources/base-system/acl/man/man3/acl_extended_file.3`

- Status: `OK`
- Documents Linux-specific `acl_extended_file(3)` and `acl_extended_file_nofollow(3)` path-based ACL extension checks.
- - Functions: `int acl_extended_file(const char *path_p)`, `int acl_extended_file_nofollow(const char *path_p)`.

### `sources/base-system/acl/man/man3/acl_extended_file_nofollow.3`

- Status: `OK`
- Stub manpage that aliases to `acl_extended_file(3)` documentation.
- - Content is a single roff include directive: `.so man3/acl_extended_file.3`.

### `sources/base-system/acl/man/man3/acl_free.3`

- Status: `OK`
- Documents `acl_free(3)`, the memory-release function for ACL-allocated objects.
- - Function: `int acl_free(void *obj_p)`.

### `sources/base-system/acl/man/man3/acl_from_mode.3`

- Status: `OK`
- Documents Linux-specific `acl_from_mode(3)`, creating minimal ACL from `mode_t` permission bits.
- - Function: `acl_t acl_from_mode(mode_t mode)`.

### `sources/base-system/acl/man/man3/acl_from_text.3`

- Status: `OK`
- Documents `acl_from_text(3)`, parsing long or short ACL textual form into ACL working storage.
- - Function: `acl_t acl_from_text(const char *buf_p)`.

### `sources/base-system/acl/man/man3/acl_get_entry.3`

- Status: `OK`
- Documents `acl_get_entry(3)` ACL entry iteration semantics.
- - Function: `int acl_get_entry(acl_t acl, int entry_id, acl_entry_t *entry_p)`.

### `sources/base-system/acl/man/man3/acl_get_fd.3`

- Status: `OK`
- Documents `acl_get_fd(3)`, retrieving access ACL via file descriptor.
- - Function: `acl_t acl_get_fd(int fd)`.

### `sources/base-system/acl/man/man3/acl_get_file.3`

- Status: `OK`
- Documents `acl_get_file(3)`, retrieving access/default ACL by pathname and ACL type.
- - Function: `acl_t acl_get_file(const char *path_p, acl_type_t type)`.

### `sources/base-system/acl/man/man3/acl_get_perm.3`

- Status: `OK`
- Documents Linux-specific `acl_get_perm(3)`, querying one permission bit in a permission set.
- - Function: `int acl_get_perm(acl_permset_t permset_d, acl_perm_t perm)`.

### `sources/base-system/acl/man/man3/acl_get_permset.3`

- Status: `OK`
- Documents `acl_get_permset(3)`, obtaining a permission-set descriptor from an ACL entry.
- - Function: `int acl_get_permset(acl_entry_t entry_d, acl_permset_t *permset_p)`.

### `sources/base-system/acl/man/man3/acl_get_qualifier.3`

- Status: `OK`
- Documents `acl_get_qualifier(3)`, extracting user/group qualifier from ACL entries.
- - Function: `void *acl_get_qualifier(acl_entry_t entry_d)`.

### `sources/base-system/acl/man/man3/acl_get_tag_type.3`

- Status: `OK`
- Documents `acl_get_tag_type(3)`, retrieving the tag category of an ACL entry.
- - Function: `int acl_get_tag_type(acl_entry_t entry_d, acl_tag_t *tag_type_p)`.

### `sources/base-system/acl/man/man3/acl_init.3`

- Status: `OK`
- Documents `acl_init(3)`, allocating empty ACL working storage with requested capacity hint.
- - Function: `acl_t acl_init(int count)`.

### `sources/base-system/acl/man/man3/acl_set_fd.3`

- Status: `OK`
- Documents `acl_set_fd(3)`, applying an access ACL to an open file descriptor target.
- - Function: `int acl_set_fd(int fd, acl_t acl)`.

### `sources/base-system/acl/man/man3/acl_set_file.3`

- Status: `OK`
- Documents `acl_set_file(3)`, applying access/default ACLs by pathname.
- - Function: `int acl_set_file(const char *path_p, acl_type_t type, acl_t acl)`.

### `sources/base-system/acl/man/man3/acl_set_permset.3`

- Status: `OK`
- Documents `acl_set_permset(3)`, replacing an entry’s permission set from another permset descriptor.
- - Function: `int acl_set_permset(acl_entry_t entry_d, acl_permset_t permset_d)`.

### `sources/base-system/acl/man/man3/acl_set_qualifier.3`

- Status: `OK`
- Documents `acl_set_qualifier(3)`, assigning user/group identifiers to ACL entries.
- - Function: `int acl_set_qualifier(acl_entry_t entry_d, const void *qualifier_p)`.

### `sources/base-system/acl/man/man3/acl_set_tag_type.3`

- Status: `OK`
- Documents `acl_set_tag_type(3)`, updating ACL entry category tags.
- - Function: `int acl_set_tag_type(acl_entry_t entry_d, acl_tag_t tag_type)`.

### `sources/base-system/acl/man/man3/acl_size.3`

- Status: `OK`
- Documents `acl_size(3)`, calculating required buffer length for external ACL serialization.
- - Function: `ssize_t acl_size(acl_t acl)`.

### `sources/base-system/acl/man/man3/acl_to_any_text.3`

- Status: `OK`
- Documents Linux-specific `acl_to_any_text(3)`, flexible ACL formatter with prefix/separator/options controls.
- - Function: `char *acl_to_any_text(acl_t acl, const char *prefix, char separator, int options)`.

### `sources/base-system/acl/man/man3/acl_to_text.3`

- Status: `OK`
- Documents `acl_to_text(3)`, conversion of ACL object into canonical long text form.
- - Function: `char *acl_to_text(acl_t acl, ssize_t *len_p)`.

### `sources/base-system/acl/man/man3/acl_valid.3`

- Status: `OK`
- Documents `acl_valid(3)`, core validity check for ACL structural/semantic constraints.
- - Function: `int acl_valid(acl_t acl)`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
