# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/data/chpasswd.err

Source group: `group-007657-ddcd3e4ad8af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/data/chpasswd.err](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/data/chpasswd.err)

- **Purpose:** Expected stderr fixture for a negative `chpasswd` + PAM test case.
- **Important symbols/configuration:**  
  - `pam_chauthtok() failed` indicates failure occurred in PAM password-change path, not just local parsing.
  - `Authentication token manipulation error` is the PAM-layer error string captured verbatim.
  - `(line 1, user nobody) password not changed` ties failure to first input record/user and confirms no mutation.
- **Dependencies:** `chpasswd`, PAM modules/config used by test environment, and harness logic that compares stderr output.
- **Integration role:** Acts as the assertion target for this test directory; validates exact failure mode and user/line attribution under this fixture setup.
- **Risks:** Error text can vary by PAM stack/version/localization, making this fixture brittle across environments.
- **Study notes:** Useful for mapping how `chpasswd` surfaces PAM failures: one diagnostic for PAM call, one for per-line result.

### [sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/data/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/data/passwd)

- **Purpose:** Test `passwd` database fixture used by the same negative `chpasswd` PAM scenario.
- **Important symbols/configuration:**  
  - Standard `/etc/passwd`-style records for system users (`root`, `daemon`, `nobody`, etc.).
  - `nobody:x:65534:65534:...` is present, matching the user named in `chpasswd.err`.
  - `lp:@PASS_MD5 test2@:7:7:...` is the standout nonstandard entry; it appears templated and potentially malformed for this test context.
- **Dependencies:** `chpasswd` account lookup, libc/NSS passwd parsing, and test harness token expansion (for `@PASS_MD5 ...@` placeholders).
- **Integration role:** Provides account/state input conditions that, together with missing shadow behavior in this test case, drive PAM failure for attempted password update.
- **Risks:**  
  - Placeholder/token format may depend on harness preprocessing.  
  - If token substitution does not run as expected, parser behavior and failure mode may differ.
- **Study notes:** Compare this fixture with neighboring test cases in `chpasswd-PAM` to isolate which field abnormality is intended to trigger the “2nd invalid passwd entry” condition.

