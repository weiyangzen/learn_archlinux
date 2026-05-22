# Group Research Trace: group-000604-8ed101a7b994

## Group summary
This group covers ACL section-3 manpage sources for the `learn_archlinux` ACL package subtree (`sources/base-system/acl/man/man3`). The set includes build manifest wiring (`Makemodule.am`), core POSIX.1e-era ACL manipulation functions, and Linux-specific extensions for validation, formatting, and extension-detection. The docs emphasize API contracts, ownership/lifetime rules, ACL validity/mask semantics, and filesystem/privilege-related failure modes.

## Cross-cutting findings
- Memory ownership is centralized on `acl_free`; many constructors/getters/formatters allocate.
- Entry/ACL descriptors can be invalidated by structural mutation; iteration discipline is critical.
- Linux extensions (`acl_check`, `acl_cmp`, `acl_entries`, `acl_equiv_mode`, `acl_extended_*`, `acl_to_any_text`) are explicitly non-portable.
- `acl_set_file` and `acl_set_fd` have broad operational failure surfaces (permissions, fs support, capacity, read-only mounts).
- Several manpages contain minor textual inconsistencies (for example stale symbol names in error/SEE ALSO sections), relevant for readers but not necessarily API behavior.

## Per-file research docs written
- `Docs/researches/sources/base-system/acl/man/man3/Makemodule.am_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_add_perm.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_calc_mask.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_check.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_clear_perms.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_cmp.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_copy_entry.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_copy_ext.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_copy_int.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_create_entry.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_delete_def_file.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_delete_entry.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_delete_perm.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_dup.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_entries.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_equiv_mode.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_error.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_extended_fd.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_extended_file.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_extended_file_nofollow.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_free.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_from_mode.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_from_text.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_get_entry.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_get_fd.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_get_file.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_get_perm.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_get_permset.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_get_qualifier.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_get_tag_type.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_init.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_set_fd.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_set_file.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_set_permset.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_set_qualifier.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_set_tag_type.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_size.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_to_any_text.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_to_text.3_research.md`
- `Docs/researches/sources/base-system/acl/man/man3/acl_valid.3_research.md`
