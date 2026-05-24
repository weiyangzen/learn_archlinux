# Folder Research: sources/base-system/shadow/tests/usertools

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 0
- Recursive files: 2201
- Direct child folders: 67

## Direct Child Folders

- `sources/base-system/shadow/tests/usertools/01`
- `sources/base-system/shadow/tests/usertools/02`
- `sources/base-system/shadow/tests/usertools/03`
- `sources/base-system/shadow/tests/usertools/04`
- `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members`
- `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members`
- `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins`
- `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow`
- `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir`
- `sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner`
- `sources/base-system/shadow/tests/usertools/11_usermod_move_homedir`
- `sources/base-system/shadow/tests/usertools/12_usermod_move_homedir_dev_null`
- `sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file`
- `sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device`
- `sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups`
- `sources/base-system/shadow/tests/usertools/16_usermod_clear_supplementary_groups`
- `sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical`
- `sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group`
- `sources/base-system/shadow/tests/usertools/19_usermod_change_supplementary_groups-unknown_numerical_group`
- `sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists`
- `sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups`
- `sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group`
- `sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename`
- `sources/base-system/shadow/tests/usertools/24_usermod_locked_passwd`
- `sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group`
- `sources/base-system/shadow/tests/usertools/26_usermod_locked_shadow`
- `sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow`
- `sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group`
- `sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow`
- `sources/base-system/shadow/tests/usertools/30_usermod-l_locked_group`
- `sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow`
- `sources/base-system/shadow/tests/usertools/32_usermod-u_new_UID`
- `sources/base-system/shadow/tests/usertools/33_usermod-u_existing_UID`
- `sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID`
- `sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID`
- `sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device`
- `sources/base-system/shadow/tests/usertools/37_Debian_Bug_470745`
- `sources/base-system/shadow/tests/usertools/38_usermod_invalid_user`
- `sources/base-system/shadow/tests/usertools/39_usermod_-c_invalid_comment`
- `sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir`
- `sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell`
- `sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name`
- `sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID`
- `sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username`
- `sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd`
- `sources/base-system/shadow/tests/usertools/46_usermod-l_existing_username_shadow`
- `sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file`
- `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user`
- `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group`
- `sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group`
- `sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file`
- `sources/base-system/shadow/tests/usertools/52_userdel_delete_user_no_shadow_entry`
- `sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file`
- `sources/base-system/shadow/tests/usertools/54_usermod-u_invalid_UID_4294967295`
- `sources/base-system/shadow/tests/usertools/55_userdel_busy_user`
- `sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd`
- `sources/base-system/shadow/tests/usertools/57_userdel_locked_group`
- `sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow`
- `sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow`
- `sources/base-system/shadow/tests/usertools/60_userdel_invalid_user`
- `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks`
- `sources/base-system/shadow/tests/usertools/62_usermod_remove_supplementary_groups`
- `sources/base-system/shadow/tests/usertools/chpasswd`
- `sources/base-system/shadow/tests/usertools/chpasswd-PAM`
- `sources/base-system/shadow/tests/usertools/useradd`
- `sources/base-system/shadow/tests/usertools/userdel`
- `sources/base-system/shadow/tests/usertools/usermod`

## Direct File Signals

- No direct files in scope.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
