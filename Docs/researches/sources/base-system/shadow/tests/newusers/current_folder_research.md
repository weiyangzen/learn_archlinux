# Folder Research: sources/base-system/shadow/tests/newusers

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 0
- Recursive files: 708
- Direct child folders: 67

## Direct Child Folders

- `sources/base-system/shadow/tests/newusers/01_create_user`
- `sources/base-system/shadow/tests/newusers/02_update_password`
- `sources/base-system/shadow/tests/newusers/03_no_update_pid`
- `sources/base-system/shadow/tests/newusers/04_no_update_gid`
- `sources/base-system/shadow/tests/newusers/05_create_user_pid`
- `sources/base-system/shadow/tests/newusers/06_create_user_gid`
- `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid`
- `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid`
- `sources/base-system/shadow/tests/newusers/09_create_user_pid-as-user-bar`
- `sources/base-system/shadow/tests/newusers/10_create_user_gid-as-group-bar`
- `sources/base-system/shadow/tests/newusers/11_update_gecos`
- `sources/base-system/shadow/tests/newusers/12_update_shell`
- `sources/base-system/shadow/tests/newusers/13_create_user_new-home`
- `sources/base-system/shadow/tests/newusers/14_create_user_existing-home`
- `sources/base-system/shadow/tests/newusers/15_update_new-home`
- `sources/base-system/shadow/tests/newusers/16_update_existing-home`
- `sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used`
- `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used`
- `sources/base-system/shadow/tests/newusers/19_update_keep-old-home`
- `sources/base-system/shadow/tests/newusers/20_multiple_users`
- `sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX`
- `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX`
- `sources/base-system/shadow/tests/newusers/23_create_user_error_negative_UID`
- `sources/base-system/shadow/tests/newusers/24_create_user_error_invalid_UID`
- `sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID`
- `sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID`
- `sources/base-system/shadow/tests/newusers/27_create_user_error_invalid_username`
- `sources/base-system/shadow/tests/newusers/28_create_user_error_invalid_groupname`
- `sources/base-system/shadow/tests/newusers/29_create_user_error_invalid_username_valid_groupname`
- `sources/base-system/shadow/tests/newusers/30_create_user_different_groupname`
- `sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID`
- `sources/base-system/shadow/tests/newusers/32_create_user_error_gshadow_group_exists`
- `sources/base-system/shadow/tests/newusers/33_update_password_no_shadow_password`
- `sources/base-system/shadow/tests/newusers/34_update_password_no_shadow`
- `sources/base-system/shadow/tests/newusers/35_read_from_stdin`
- `sources/base-system/shadow/tests/newusers/36_create_user_encrypted`
- `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5`
- `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM`
- `sources/base-system/shadow/tests/newusers/38_update_password_no_shadow_encrypted`
- `sources/base-system/shadow/tests/newusers/39_update_password_no_shadow_password_encrypted`
- `sources/base-system/shadow/tests/newusers/40_update_password_encrypted`
- `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256`
- `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM`
- `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512`
- `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM`
- `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000`
- `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM`
- `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300`
- `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM`
- `sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000`
- `sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000`
- `sources/base-system/shadow/tests/newusers/47_create_user_error_UID_4294967295`
- `sources/base-system/shadow/tests/newusers/48_create_user_error_GID_4294967295`
- `sources/base-system/shadow/tests/newusers/49_multiple_system_users`
- `sources/base-system/shadow/tests/newusers/50_usage`
- `sources/base-system/shadow/tests/newusers/51_usage_invalid_option`
- `sources/base-system/shadow/tests/newusers/52_usage_2_input_files`
- `sources/base-system/shadow/tests/newusers/53_locked_passwd`
- `sources/base-system/shadow/tests/newusers/54_locked_shadow`
- `sources/base-system/shadow/tests/newusers/55_locked_group`
- `sources/base-system/shadow/tests/newusers/56_locked_gshadow`
- `sources/base-system/shadow/tests/newusers/57_missing_input_file`
- `sources/base-system/shadow/tests/newusers/58_invalid_input_file`
- `sources/base-system/shadow/tests/newusers/59_no_gshadow_file`
- `sources/base-system/shadow/tests/newusers/60_update_no_gecos`
- `sources/base-system/shadow/tests/newusers/61_update_no_shell`
- `sources/base-system/shadow/tests/newusers/62_create_user_no_aging`

## Direct File Signals

- No direct files in scope.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
