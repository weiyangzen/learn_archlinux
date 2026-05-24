# Research: sources/base-system/linux-pam/doc/sag/pam_canonicalize_user.xml

Source group: `group-003698-2c85809d7f72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/doc/sag/Linux-PAM_SAG.xml`
- **Purpose:** Top-level DocBook book for the Linux-PAM System Administrators’ Guide (SAG), version 1.7.2 (January 2026).
- **Important symbols/configuration:** `<book xml:id="sag">`; chapters for intro, conventions, overview, configuration, security issues, module reference, references, credits, copyright.
- **Dependencies:** Heavy use of XInclude (`../man/*.xml` and many `pam_*.xml` files); DocBook 5 namespace; downstream toolchain resolves `xpointer(id(...))`.
- **Integration role:** Canonical source that stitches standalone module docs/manpage fragments into one admin-facing guide.
- **Risks:** Broken include path or mismatched `id()` breaks build; security examples can be copied unsafely if distro paths differ (`/lib/security` vs `/usr/lib/security` etc.).
- **Study notes:** This file is architecture/flow and policy framing; per-module behavior lives in included `pam_*.xml` and module manpage XML.

### `sources/base-system/linux-pam/doc/sag/meson.build`
- **Purpose:** Build recipe for validating and generating SAG docs (HTML/TXT, optional PDF).
- **Important symbols/configuration:** `guide`, `name`, `toc_max_depth` (SAG=2 else 3), `run_command(...xmllint...)`, `custom_target(...)` for html/txt/fop/pdf, `subdir('html')`.
- **Dependencies:** `prog_xmllint`, `prog_xsltproc`, `docbook_rng`, `txt_stylesheet`, `pdf_stylesheet`, `redir_exe`, `browser`, optional `prog_fop`.
- **Integration role:** Enforces XML validity and produces installable artifacts in `docdir`/`pdfdir` with install tag `doc`.
- **Risks:** Tool availability and `id`/XInclude correctness are hard build dependencies; PDF generation is conditional and may silently be skipped if `fop` missing.
- **Study notes:** Validation (`xmllint --xinclude --relaxng`) runs before rendering, so include/id issues surface early.

### `sources/base-system/linux-pam/doc/sag/pam_access.xml`
- **Purpose:** SAG module-reference wrapper for `pam_access`.
- **Important symbols/configuration:** `xml:id="sag-pam_access"`; sections: description/options/types/return values/files/authors + `access.conf` description/examples.
- **Dependencies:** `../../modules/pam_access/pam_access.8.xml` and `access.conf.5.xml` via XInclude/XPointer IDs.
- **Integration role:** Bridges module manpage content into the unified SAG chapter.
- **Risks:** XPointer ID drift between wrapper and source man XML.
- **Study notes:** Real semantics are in included `pam_access.8.xml` and `access.conf.5.xml`.

### `sources/base-system/linux-pam/doc/sag/pam_canonicalize_user.xml`
- **Purpose:** Wrapper for `pam_canonicalize_user` docs.
- **Important symbols/configuration:** `xml:id="sag-pam_canonicalize_user"`; includes cmdsynopsis, description, options, types, return values, examples, author.
- **Dependencies:** `../../modules/pam_canonicalize_user/pam_canonicalize_user.8.xml`.
- **Integration role:** Standard module section assembly.
- **Risks:** Missing/misnamed xpointer IDs break content inclusion.
- **Study notes:** Inspect included man XML for canonicalization behavior and edge cases.

### `sources/base-system/linux-pam/doc/sag/pam_debug.xml`
- **Purpose:** Wrapper for `pam_debug`.
- **Important symbols/configuration:** `xml:id="sag-pam_debug"`; standard section set.
- **Dependencies:** `../../modules/pam_debug/pam_debug.8.xml`.
- **Integration role:** Adds debug-module docs to SAG module reference.
- **Risks:** Desync with upstream manpage IDs.
- **Study notes:** Use included examples/return-values to understand diagnostic behavior.

### `sources/base-system/linux-pam/doc/sag/pam_deny.xml`
- **Purpose:** Wrapper for `pam_deny`.
- **Important symbols/configuration:** `xml:id="sag-pam_deny"`; standard module section structure.
- **Dependencies:** `../../modules/pam_deny/pam_deny.8.xml`.
- **Integration role:** Documents deny-all module used in secure default `other` stacks.
- **Risks:** Admins may overuse deny entries and lock out systems if stack ordering is wrong.
- **Study notes:** Cross-read with SAG security chapter defaults.

### `sources/base-system/linux-pam/doc/sag/pam_echo.xml`
- **Purpose:** Wrapper for `pam_echo`.
- **Important symbols/configuration:** `xml:id="sag-pam_echo"`; standard included sections.
- **Dependencies:** `../../modules/pam_echo/pam_echo.8.xml`.
- **Integration role:** Exposes message-printing module docs.
- **Risks:** Message content may leak operational details if configured carelessly.
- **Study notes:** Review included options/examples for safe prompt content.

### `sources/base-system/linux-pam/doc/sag/pam_env.xml`
- **Purpose:** Wrapper for `pam_env`.
- **Important symbols/configuration:** Includes module sections plus `pam_env.conf` description/examples.
- **Dependencies:** `../../modules/pam_env/pam_env.8.xml` and `pam_env.conf.5.xml`.
- **Integration role:** Connects environment variable policy docs into SAG.
- **Risks:** Environment injection/misconfiguration can affect security and app behavior.
- **Study notes:** Prioritize underlying config-file syntax and precedence rules.

### `sources/base-system/linux-pam/doc/sag/pam_exec.xml`
- **Purpose:** Wrapper for `pam_exec`.
- **Important symbols/configuration:** Standard section set from module manpage.
- **Dependencies:** `../../modules/pam_exec/pam_exec.8.xml`.
- **Integration role:** Documents external-command execution hook in PAM stack.
- **Risks:** Command execution in auth path is high-risk (latency, privilege, injection).
- **Study notes:** Validate argv/env handling and fail-open/fail-close behavior in included docs.

### `sources/base-system/linux-pam/doc/sag/pam_faildelay.xml`
- **Purpose:** Wrapper for `pam_faildelay`.
- **Important symbols/configuration:** Standard section set focused on failure-delay tuning.
- **Dependencies:** `../../modules/pam_faildelay/pam_faildelay.8.xml`.
- **Integration role:** Documents per-app authentication failure backoff.
- **Risks:** Too low weakens brute-force resistance; too high degrades UX/availability.
- **Study notes:** Check units and stack position effects in module manpage.

### `sources/base-system/linux-pam/doc/sag/pam_faillock.xml`
- **Purpose:** Wrapper for `pam_faillock`.
- **Important symbols/configuration:** Two cmdsynopsis blocks (`...cmdsynopsisauth`, `...cmdsynopsisacct`) + standard sections.
- **Dependencies:** `../../modules/pam_faillock/pam_faillock.8.xml`.
- **Integration role:** Captures both auth/account integration forms for lockout policy.
- **Risks:** Misordered stack or bad thresholds can cause self-lockout/DoS.
- **Study notes:** Study full example flows and unlock strategy in included manpage.

### `sources/base-system/linux-pam/doc/sag/pam_filter.xml`
- **Purpose:** Wrapper for `pam_filter`.
- **Important symbols/configuration:** Standard section set.
- **Dependencies:** `../../modules/pam_filter/pam_filter.8.xml`.
- **Integration role:** Documents filter module in module reference.
- **Risks:** Filtering auth I/O can break conversation semantics if misused.
- **Study notes:** Verify compatible application conversation expectations.

### `sources/base-system/linux-pam/doc/sag/pam_ftp.xml`
- **Purpose:** Wrapper for `pam_ftp`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_ftp/pam_ftp.8.xml`.
- **Integration role:** Adds anonymous-FTP related PAM module docs.
- **Risks:** Anonymous access modules are security-sensitive by default.
- **Study notes:** Review intended service scope and hardening options.

### `sources/base-system/linux-pam/doc/sag/pam_group.xml`
- **Purpose:** Wrapper for `pam_group`.
- **Important symbols/configuration:** Standard module sections + `group.conf` description/examples.
- **Dependencies:** `../../modules/pam_group/pam_group.8.xml`, `group.conf.5.xml`.
- **Integration role:** Documents dynamic group assignment policy at auth time.
- **Risks:** Overbroad rules can escalate privileges unintentionally.
- **Study notes:** Trace rule matching order in `group.conf`.

### `sources/base-system/linux-pam/doc/sag/pam_issue.xml`
- **Purpose:** Wrapper for `pam_issue`.
- **Important symbols/configuration:** Standard section set.
- **Dependencies:** `../../modules/pam_issue/pam_issue.8.xml`.
- **Integration role:** Provides pre-auth banner/prompt augmentation docs.
- **Risks:** Banner content can disclose system details.
- **Study notes:** Align message policy with compliance/legal requirements.

### `sources/base-system/linux-pam/doc/sag/pam_keyinit.xml`
- **Purpose:** Wrapper for `pam_keyinit`.
- **Important symbols/configuration:** Standard section set.
- **Dependencies:** `../../modules/pam_keyinit/pam_keyinit.8.xml`.
- **Integration role:** Documents session keyring initialization behavior.
- **Risks:** Wrong configuration may affect credential isolation across sessions.
- **Study notes:** Check kernel keyring interactions in included notes/examples.

### `sources/base-system/linux-pam/doc/sag/pam_lastlog.xml`
- **Purpose:** Wrapper for `pam_lastlog`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_lastlog/pam_lastlog.8.xml`.
- **Integration role:** Adds last-login reporting docs.
- **Risks:** Information disclosure if shown in inappropriate contexts.
- **Study notes:** Validate service suitability and privacy posture.

### `sources/base-system/linux-pam/doc/sag/pam_limits.xml`
- **Purpose:** Wrapper for `pam_limits`.
- **Important symbols/configuration:** Module sections + `limits.conf` description/examples.
- **Dependencies:** `../../modules/pam_limits/pam_limits.8.xml`, `limits.conf.5.xml`.
- **Integration role:** Documents resource limit enforcement at session start.
- **Risks:** Bad limits can break workloads or weaken containment.
- **Study notes:** Review precedence between user/group/default rules.

### `sources/base-system/linux-pam/doc/sag/pam_listfile.xml`
- **Purpose:** Wrapper for `pam_listfile`.
- **Important symbols/configuration:** Standard sections around allow/deny list-file checks.
- **Dependencies:** `../../modules/pam_listfile/pam_listfile.8.xml`.
- **Integration role:** Provides file-driven policy module docs.
- **Risks:** Stale or writable policy files create bypass risk.
- **Study notes:** Confirm file ownership/permissions requirements.

### `sources/base-system/linux-pam/doc/sag/pam_localuser.xml`
- **Purpose:** Wrapper for `pam_localuser`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_localuser/pam_localuser.8.xml`.
- **Integration role:** Documents local-account gating in mixed NSS/central-auth setups.
- **Risks:** Can unintentionally block centralized/remote users.
- **Study notes:** Check interaction with SSSD/LDAP account flows.

### `sources/base-system/linux-pam/doc/sag/pam_loginuid.xml`
- **Purpose:** Wrapper for `pam_loginuid`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_loginuid/pam_loginuid.8.xml`.
- **Integration role:** Documents audit login UID stamping.
- **Risks:** Misplacement in stack can reduce audit trace quality.
- **Study notes:** Verify kernel/auditd expectations and container caveats.

### `sources/base-system/linux-pam/doc/sag/pam_mail.xml`
- **Purpose:** Wrapper for `pam_mail`.
- **Important symbols/configuration:** Standard module section set.
- **Dependencies:** `../../modules/pam_mail/pam_mail.8.xml`.
- **Integration role:** Adds mail-notification module docs.
- **Risks:** Minor info leakage (mail presence) depending on environment.
- **Study notes:** Confirm compatibility with local mail storage conventions.

### `sources/base-system/linux-pam/doc/sag/pam_mkhomedir.xml`
- **Purpose:** Wrapper for `pam_mkhomedir`.
- **Important symbols/configuration:** Standard sections around auto home-directory creation.
- **Dependencies:** `../../modules/pam_mkhomedir/pam_mkhomedir.8.xml`.
- **Integration role:** Documents first-login provisioning behavior.
- **Risks:** Wrong umask/skel/permissions can create insecure homes.
- **Study notes:** Check order relative to auth/account/session modules.

### `sources/base-system/linux-pam/doc/sag/pam_motd.xml`
- **Purpose:** Wrapper for `pam_motd`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_motd/pam_motd.8.xml`.
- **Integration role:** Documents MOTD display module.
- **Risks:** Operational info exposure through MOTD content.
- **Study notes:** Validate message source paths and dynamic update behavior.

### `sources/base-system/linux-pam/doc/sag/pam_namespace.xml`
- **Purpose:** Wrapper for `pam_namespace`.
- **Important symbols/configuration:** Module sections + `namespace.conf` description/examples.
- **Dependencies:** `../../modules/pam_namespace/pam_namespace.8.xml`, `namespace.conf.5.xml`.
- **Integration role:** Documents per-user/private namespace setup.
- **Risks:** Complex isolation config; misrules can break session startup or isolation guarantees.
- **Study notes:** Focus on mount/namespace lifecycle and cleanup semantics.

### `sources/base-system/linux-pam/doc/sag/pam_nologin.xml`
- **Purpose:** Wrapper for `pam_nologin`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_nologin/pam_nologin.8.xml`.
- **Integration role:** Documents maintenance-mode gating for non-root users.
- **Risks:** Incorrect file/state handling can block legitimate access.
- **Study notes:** Verify root bypass and custom nologin-path behavior.

### `sources/base-system/linux-pam/doc/sag/pam_permit.xml`
- **Purpose:** Wrapper for `pam_permit`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_permit/pam_permit.8.xml`.
- **Integration role:** Documents always-success module referenced in SAG flexibility examples.
- **Risks:** Critical security hazard if used in production auth chains unintentionally.
- **Study notes:** Restrict to controlled/test scenarios.

### `sources/base-system/linux-pam/doc/sag/pam_pwhistory.xml`
- **Purpose:** Wrapper for `pam_pwhistory`.
- **Important symbols/configuration:** Standard sections plus explicit `files` section include.
- **Dependencies:** `../../modules/pam_pwhistory/pam_pwhistory.8.xml`.
- **Integration role:** Documents password reuse history enforcement.
- **Risks:** History DB file handling and policy tuning can affect security/UX.
- **Study notes:** Check compatibility with `pam_unix` password change flows.

### `sources/base-system/linux-pam/doc/sag/pam_rhosts.xml`
- **Purpose:** Wrapper for `pam_rhosts`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_rhosts/pam_rhosts.8.xml`.
- **Integration role:** Documents legacy `.rhosts` trust-based auth module.
- **Risks:** Trust-file authentication is historically weak/high risk.
- **Study notes:** Prefer modern alternatives unless strict legacy requirement.

### `sources/base-system/linux-pam/doc/sag/pam_rootok.xml`
- **Purpose:** Wrapper for `pam_rootok`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_rootok/pam_rootok.8.xml`.
- **Integration role:** Documents root-UID shortcut module.
- **Risks:** Misuse can bypass intended checks for privileged operations.
- **Study notes:** Evaluate placement alongside `pam_wheel`/`pam_securetty`.

### `sources/base-system/linux-pam/doc/sag/pam_securetty.xml`
- **Purpose:** Wrapper for `pam_securetty`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_securetty/pam_securetty.8.xml`.
- **Integration role:** Documents root login device restrictions.
- **Risks:** Incomplete tty list can block emergency access; too broad weakens security.
- **Study notes:** Validate against actual console/getty topology.

### `sources/base-system/linux-pam/doc/sag/pam_selinux.xml`
- **Purpose:** Wrapper for `pam_selinux`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_selinux/pam_selinux.8.xml`.
- **Integration role:** Documents SELinux context setup during PAM-managed sessions.
- **Risks:** Context misconfiguration can break login or reduce confinement.
- **Study notes:** Cross-check with system SELinux policy and login programs.

### `sources/base-system/linux-pam/doc/sag/pam_sepermit.xml`
- **Purpose:** Wrapper for `pam_sepermit`.
- **Important symbols/configuration:** Standard sections plus `files` include.
- **Dependencies:** `../../modules/pam_sepermit/pam_sepermit.8.xml`.
- **Integration role:** Documents access control tied to SELinux mode/user policy.
- **Risks:** Policy confusion between PAM and SELinux layers.
- **Study notes:** Review exact permitted/denied matrix in included examples.

### `sources/base-system/linux-pam/doc/sag/pam_setquota.xml`
- **Purpose:** Wrapper for `pam_setquota`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_setquota/pam_setquota.8.xml`.
- **Integration role:** Documents quota adjustment during session start.
- **Risks:** Requires careful privilege/control; quota miswrites impact availability.
- **Study notes:** Confirm filesystem/quota backend prerequisites.

### `sources/base-system/linux-pam/doc/sag/pam_shells.xml`
- **Purpose:** Wrapper for `pam_shells`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_shells/pam_shells.8.xml`.
- **Integration role:** Documents valid-login-shell enforcement.
- **Risks:** Nonstandard shells may be blocked unexpectedly.
- **Study notes:** Align `/etc/shells` management with account provisioning.

### `sources/base-system/linux-pam/doc/sag/pam_succeed_if.xml`
- **Purpose:** Wrapper for `pam_succeed_if`.
- **Important symbols/configuration:** Standard sections for conditional account tests.
- **Dependencies:** `../../modules/pam_succeed_if/pam_succeed_if.8.xml`.
- **Integration role:** Documents rule-based conditional branching in PAM stacks.
- **Risks:** Complex predicates can create hard-to-debug auth logic.
- **Study notes:** Treat as policy code; test each condition path.

### `sources/base-system/linux-pam/doc/sag/pam_time.xml`
- **Purpose:** Wrapper for `pam_time`.
- **Important symbols/configuration:** Module sections + `time.conf` description/examples/files.
- **Dependencies:** `../../modules/pam_time/pam_time.8.xml`, `time.conf.5.xml`.
- **Integration role:** Documents time-based access policy.
- **Risks:** Timezone/calendar mistakes can deny service or open windows unintentionally.
- **Study notes:** Validate with realistic schedules and DST considerations.

### `sources/base-system/linux-pam/doc/sag/pam_timestamp.xml`
- **Purpose:** Wrapper for `pam_timestamp`.
- **Important symbols/configuration:** Standard sections plus explicit `notes` and `files`.
- **Dependencies:** `../../modules/pam_timestamp/pam_timestamp.8.xml`.
- **Integration role:** Documents cached-authentication timestamp module.
- **Risks:** Cache lifetime/ownership errors can weaken re-authentication guarantees.
- **Study notes:** Audit timestamp directory permissions and timeout policy.

### `sources/base-system/linux-pam/doc/sag/pam_tty_audit.xml`
- **Purpose:** Wrapper for `pam_tty_audit`.
- **Important symbols/configuration:** Standard sections plus explicit `notes`.
- **Dependencies:** `../../modules/pam_tty_audit/pam_tty_audit.8.xml`.
- **Integration role:** Documents tty auditing controls via PAM.
- **Risks:** Privacy/compliance implications and log volume/performance costs.
- **Study notes:** Clarify scope of audited users/ttys before rollout.

### `sources/base-system/linux-pam/doc/sag/pam_umask.xml`
- **Purpose:** Wrapper for `pam_umask`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_umask/pam_umask.8.xml`.
- **Integration role:** Documents default file mode mask setup per session.
- **Risks:** Overpermissive umask leaks data; too strict breaks apps.
- **Study notes:** Reconcile with shell/profile defaults and service expectations.

### `sources/base-system/linux-pam/doc/sag/pam_unix.xml`
- **Purpose:** Wrapper for `pam_unix`.
- **Important symbols/configuration:** Standard section set for core traditional auth module.
- **Dependencies:** `../../modules/pam_unix/pam_unix.8.xml`.
- **Integration role:** Central baseline module referenced by SAG default examples.
- **Risks:** Password/hash policy and helper behavior are high-impact security controls.
- **Study notes:** Read options carefully; this module anchors many real-world stacks.

### `sources/base-system/linux-pam/doc/sag/pam_userdb.xml`
- **Purpose:** Wrapper for `pam_userdb`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_userdb/pam_userdb.8.xml`.
- **Integration role:** Documents DB-backed authentication module.
- **Risks:** DB format/backend handling and secret storage are sensitive.
- **Study notes:** Verify supported DB types and migration/maintenance path.

### `sources/base-system/linux-pam/doc/sag/pam_warn.xml`
- **Purpose:** Wrapper for `pam_warn`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_warn/pam_warn.8.xml`.
- **Integration role:** Logging-oriented module used in SAG “other” hardening examples.
- **Risks:** Log noise; potential sensitive metadata in logs.
- **Study notes:** Tune facility/verbosity and monitor volume impact.

### `sources/base-system/linux-pam/doc/sag/pam_wheel.xml`
- **Purpose:** Wrapper for `pam_wheel`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_wheel/pam_wheel.8.xml`.
- **Integration role:** Documents group-based root access gating.
- **Risks:** Group membership drift directly impacts privileged access.
- **Study notes:** Combine with auditing and strict group management.

### `sources/base-system/linux-pam/doc/sag/pam_xauth.xml`
- **Purpose:** Wrapper for `pam_xauth`.
- **Important symbols/configuration:** Standard sections.
- **Dependencies:** `../../modules/pam_xauth/pam_xauth.8.xml`.
- **Integration role:** Documents X11 auth-cookie forwarding in user-switch/session flows.
- **Risks:** Xauth cookie handling can leak GUI session access if misconfigured.
- **Study notes:** Validate cookie ownership/lifetime and non-X11 fallback behavior.



