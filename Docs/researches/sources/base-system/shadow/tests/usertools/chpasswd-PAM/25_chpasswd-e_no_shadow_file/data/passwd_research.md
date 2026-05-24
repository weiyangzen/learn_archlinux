# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/25_chpasswd-e_no_shadow_file/data/passwd

Source group: `group-007645-88e315fb69e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/25_chpasswd-e_no_shadow_file/data/passwd`

### Purpose
Fixture `passwd` database used by the `chpasswd-PAM` test case `25_chpasswd-e_no_shadow_file`.  
It provides a controlled `/etc/passwd`-style input when testing `chpasswd -e` behavior in an environment without a shadow file.

### Important symbols / configuration
- Standard 7-field passwd entries: `name:passwd:uid:gid:gecos:home:shell`.
- Most system accounts use `x` in field 2 (shadow-indirect placeholder).
- Notable direct password-field entries:
  - `lp:test2:...`
  - `nobody:test:...`
- Mix of common Debian-style service users (`www-data`, `backup`, `Debian-exim`, etc.) gives realistic baseline account set.

### Dependencies
- Parsed by shadow test tooling as passwd backend data.
- Semantically tied to this test directory’s scenario: “no shadow file”.
- Interacts with `chpasswd` + PAM stack behavior under test (exact PAM policy is outside this file).

### Integration role
- Acts as initial state for account/password storage in this test.
- Lets the test verify how `chpasswd -e` updates password fields when shadow is absent, including coexistence of `x` placeholders and direct field values.

### Risks / edge considerations
- Contains literal password-field strings (`test`, `test2`) suitable for test only; unsafe if reused outside isolated fixtures.
- Test outcomes can be brittle if assumptions about `x` vs direct passwd-field storage differ across build/runtime PAM configurations.
- Service-account-heavy fixture may hide failures if assertions are not targeted to specific modified users.

### Study notes
- Compare with sibling files in the same test case (expected output, input to `chpasswd`, PAM config) to determine which users should change.
- Key behavior to confirm: under “no shadow file”, whether encrypted input (`-e`) is written into `/etc/passwd` field 2 and how existing `x` entries are handled.

