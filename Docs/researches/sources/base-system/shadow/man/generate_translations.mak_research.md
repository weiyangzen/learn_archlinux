# Research: sources/base-system/shadow/man/generate_translations.mak

Source group: `group-004463-d79c4505c924`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/man/.gitignore`
- **Purpose:** Ignore generated man build artifacts and translation byproducts in `man/`.
- **Important symbols/config:** Ignores `config.xml`, `generate_mans.deps`, built man pages `*.[0-9]`, translation symlink dirs `/*/login.defs.d`, and `po` generated files.
- **Dependencies:** Tied to regeneration/translation make targets that emit these paths.
- **Integration role:** Keeps source tree clean when running `--enable-man` and i18n generation.
- **Risks:** Broad `*.[0-9]` pattern can hide unexpected files matching section-like suffixes.
- **Study notes:** Confirms docs are partly generated, not purely checked-in source.

## `sources/base-system/shadow/man/Makefile.am`
- **Purpose:** Automake manifest for man page distribution, conditional inclusion, and generation workflow.
- **Important symbols/config:** `man_MANS`, `man_XMANS`, `login_defs_v`, feature gates (`USE_PAM`, `WITH_SU`, `ENABLE_SUBIDS`, `ENABLE_LASTLOG`, `ENABLE_REGENERATE_MAN`), `EXTRA_DIST`.
- **Dependencies:** `generate_mans.mak`, `generate_mans.deps`, `shadow-man.xsl`, `its.rules`, `config.xml`, `login.defs.d/*`.
- **Integration role:** Central switchboard mapping DocBook XML sources to shipped/generated man outputs and translation subdirs.
- **Risks:** Conditional sets are complex; mis-set configure flags can omit expected man pages silently. Generated dependency awk is fragile to XML entity format changes.
- **Study notes:** `--enable-man` is mandatory for regeneration; otherwise target prints explicit error.

## `sources/base-system/shadow/man/README.md`
- **Purpose:** Build guidance for local man-page regeneration.
- **Important symbols/config:** Mentions `--enable-man` and required tools (`xsltproc`, DocBook 4, DocBook stylesheets, `itstool`).
- **Dependencies:** External toolchain, matching Makefile regeneration path.
- **Integration role:** Explains why release man pages may differ from local compile-flag-specific outputs.
- **Risks:** Missing tools/config mismatch leads to stale docs versus compiled feature set.
- **Study notes:** Reinforces docs are build-profile-dependent, not universally static.

## `sources/base-system/shadow/man/chage.1.xml`
- **Purpose:** Man page for password/account aging management (`chage`).
- **Important symbols/config:** Options for last change/expiry/inactivity/warn (`-d/-E/-I/-W`), root/prefix modes, exit codes; entity `USE_TCB`.
- **Dependencies:** `/etc/shadow`, `/etc/passwd`, `login.defs` (`USE_TCB`), profile conditions (`tcb`).
- **Integration role:** Documents lifecycle controls consumed by account policy operations.
- **Risks:** Date semantics use UTC and mixed epoch/date inputs; misinterpretation can force lockouts.
- **Study notes:** Explicitly notes output only reflects shadow file, not LDAP/NIS/other auth sources.

## `sources/base-system/shadow/man/chfn.1.xml`
- **Purpose:** Man page for editing GECOS/user info (`chfn`).
- **Important symbols/config:** GECOS field options (`-f/-h/-o/-r/-w`), chroot option, config entities `CHFN_AUTH`, `CHFN_RESTRICT`, `LOGIN_STRING`.
- **Dependencies:** `/etc/passwd`, `/etc/login.defs`.
- **Integration role:** User metadata editing policy boundary between regular user and root.
- **Risks:** Potential doc typo: help shown as `-u, --help` (unusual). Input character restrictions can conflict with locale/user expectations.
- **Study notes:** Emphasizes non-colon/comma/equal constraints and privilege boundaries on “other” field.

## `sources/base-system/shadow/man/chgpasswd.8.xml`
- **Purpose:** Batch group password updater documentation.
- **Important symbols/config:** `-c/-e/-s` encryption control, `-R` chroot; entities for rounds and methods (`BCRYPT_*`, `SHA_CRYPT_*`, `YESCRYPT_COST_FACTOR`, `ENCRYPT_METHOD`, `MAX_MEMBERS_PER_GROUP`).
- **Dependencies:** `/etc/group`, optional `/etc/gshadow`, `/etc/login.defs`, libc crypt capabilities.
- **Integration role:** High-volume administrative operation for group credential updates.
- **Risks:** Cleartext stdin by default; insecure handling can leak secrets. Round constraints vary by method.
- **Study notes:** Documents conditional algorithm availability via profile conditions (`bcrypt`, `yescrypt`).

## `sources/base-system/shadow/man/chpasswd.8.xml`
- **Purpose:** Batch user password updater documentation.
- **Important symbols/config:** `-c/-e/-s`, `-R/-P`; PAM vs no-PAM behavior differences and commit semantics.
- **Dependencies:** `/etc/passwd`, `/etc/shadow`, `login.defs`, optionally `/etc/pam.d/chpasswd`.
- **Integration role:** Core bulk password management path with mode-specific behavior.
- **Risks:** Different failure atomicity: non-PAM “all-or-nothing” in-memory stage vs PAM per-user continuation.
- **Study notes:** Important to read with build profile; docs include conditionally rendered PAM/no-PAM text.

## `sources/base-system/shadow/man/chsh.1.xml`
- **Purpose:** Man page for login shell changes.
- **Important symbols/config:** `-s` shell, `-R` chroot; config entities `CHSH_AUTH`, `LOGIN_STRING`; vendor shell file fallback via `%vendordir%`.
- **Dependencies:** `/etc/passwd`, `/etc/shells`, optional `%vendordir%/shells*`, `/etc/login.defs`.
- **Integration role:** Documents shell validation and restrictions for user account access.
- **Risks:** Restricted shells can trap users; fallback order for shell lists is subtle.
- **Study notes:** Behavior differs under `with_vendordir` and `no_pam` conditions.

## `sources/base-system/shadow/man/config.xml.in`
- **Purpose:** Template for DocBook entities injected into man pages.
- **Important symbols/config:** `GROUP_NAME_MAX_LENGTH`, `SHADOW_UTILS_VERSION`.
- **Dependencies:** Autoconf substitution (`@...@`).
- **Integration role:** Provides compile-time values to generated docs via `config.xml`.
- **Risks:** Stale substitution would misdocument limits/version.
- **Study notes:** Small but critical bridge from build config into text output.

## `sources/base-system/shadow/man/faillog.5.xml`
- **Purpose:** File-format spec for `/var/log/faillog`.
- **Important symbols/config:** C struct layout (`fail_cnt`, `fail_max`, `fail_line`, `fail_time`, `fail_locktime`).
- **Dependencies:** Consumer tools like `faillog(8)` and login stack.
- **Integration role:** Defines on-disk record semantics by UID index.
- **Risks:** Fixed-struct assumptions can be architecture-sensitive if code/docs diverge.
- **Study notes:** Useful baseline when auditing lockout behavior persistence.

## `sources/base-system/shadow/man/faillog.8.xml`
- **Purpose:** Operational interface for viewing/modifying faillog records.
- **Important symbols/config:** Record display and edit options (`-a/-u/-l/-m/-r/-t`), write-requirement notes.
- **Dependencies:** `/var/log/faillog`, account DB for user resolution.
- **Integration role:** Admin-facing lockout tuning/reset tooling.
- **Risks:** `-a` with write options can affect nonexistent users (policy pre-seeding or accidental mass edits).
- **Study notes:** Caveat explains default display bias toward failed-since-last-success users.

## `sources/base-system/shadow/man/generate_mans.mak`
- **Purpose:** Build rules to transform DocBook XML into sectioned man outputs with condition profiling.
- **Important symbols/config:** Condition variables (`PAM_COND`, `SHADOWGRP_COND`, `TCB_COND`, `BCRYPT_COND`, `YESCRYPT_COND`, `SUBIDS_COND`, `VENDORDIR_COND`, `LASTLOG_COND`), `%.xml-config` rule, `xsltproc` profile.condition.
- **Dependencies:** `shadow-man.xsl`, DocBook XSL, `config.xml`, source XML + `login.defs.d`.
- **Integration role:** Core generation engine for all English and translated man pages.
- **Risks:** Reliance on remote imported XSL URL path in stylesheet chain; profile mismatch can hide/include wrong sections.
- **Study notes:** Also defines alias targets (`grpconv/grpunconv/pwunconv -> pwconv`, `getspnam -> shadow`, `vigr -> vipw`).

## `sources/base-system/shadow/man/generate_translations.mak`
- **Purpose:** Per-language generation pipeline for localized man pages.
- **Important symbols/config:** `LANG=$(notdir $(CURDIR))`, `messages.mo` via `msgfmt`, `itstool` invocation with `its.rules`, lang attribute injection by `sed`.
- **Dependencies:** `../po/<lang>.po`, `../its.rules`, `../generate_mans.mak`, symlinked `login.defs.d`.
- **Integration role:** Produces translated XML then feeds same main man-generation path.
- **Risks:** Text post-processing with `sed -i` is format-sensitive; translation drift if PO or ITS rules are incomplete.
- **Study notes:** Reuses shared generation logic, minimizing divergence from base docs.

## `sources/base-system/shadow/man/getsubids.1.xml`
- **Purpose:** Man page for querying subordinate UID/GID ranges.
- **Important symbols/config:** `-g` for subgid mode; output example format.
- **Dependencies:** Subid management files/tools (`subuid/subgid`, `newuidmap/newgidmap` ecosystem).
- **Integration role:** Read-only introspection tool for namespace/subid provisioning.
- **Risks:** See-also stanza has formatting/trailing punctuation inconsistency; minor doc quality issue.
- **Study notes:** Complements write-path tools by exposing assigned ranges for validation.

## `sources/base-system/shadow/man/gpasswd.1.xml`
- **Purpose:** Group administration interface (members/admins/password).
- **Important symbols/config:** Options for add/delete/members/admins/restrict/password state; entities for encryption settings and `MAX_MEMBERS_PER_GROUP`.
- **Dependencies:** `/etc/group` and optionally `/etc/gshadow`, `login.defs`, `newgrp`.
- **Integration role:** User/group delegated group management path.
- **Risks:** Possible option typo: `-Q, --root` (most tools use `-R`). Group passwords are explicitly a security tradeoff.
- **Study notes:** Behavior differs significantly between `gshadow` and `no_gshadow` builds.

## `sources/base-system/shadow/man/groupadd.8.xml`
- **Purpose:** Create new group accounts.
- **Important symbols/config:** Naming constraints, GID selection/options (`-g/-o/-r/-K`), membership seed (`-U`), password option caveat, group name length entity.
- **Dependencies:** `/etc/group` (+ optional `/etc/gshadow`), `/etc/login.defs` vars (`GID_*`, `SYS_GID_*`, `MAX_MEMBERS_PER_GROUP`).
- **Integration role:** Primary group creation entrypoint in shadow suite.
- **Risks:** CLI password exposure via process list, `-K` comma-combined syntax limitation noted, external directory conflicts (NIS/LDAP).
- **Study notes:** Documents compile-time max name length through `GROUP_NAME_MAX_LENGTH`.

## `sources/base-system/shadow/man/groupdel.8.xml`
- **Purpose:** Delete group definitions.
- **Important symbols/config:** `-f` force, root/prefix options, exit code table.
- **Dependencies:** Group DB files and user-group relationships.
- **Integration role:** Group lifecycle teardown operation.
- **Risks:** Removing primary group impacts users/files; docs warn manual filesystem ownership audit.
- **Study notes:** `-f` bypass behavior can be dangerous in automated runs.

## `sources/base-system/shadow/man/groupmod.8.xml`
- **Purpose:** Modify existing group attributes.
- **Important symbols/config:** `-g/-n/-p/-U/-a/-o`; explicit non-check of GID range policies during manual GID change.
- **Dependencies:** `/etc/group`, optional `/etc/gshadow`, `/etc/passwd`, `login.defs` (`MAX_MEMBERS_PER_GROUP`).
- **Integration role:** Mutable maintenance path for group identity and membership.
- **Risks:** GID changes require manual file ownership fixups; password option leaks via process listing.
- **Study notes:** Includes granular symbolic exit codes (PAM and cleanup related).

## `sources/base-system/shadow/man/grpck.8.xml`
- **Purpose:** Integrity checker for group databases.
- **Important symbols/config:** interactive correction, read-only/sort/silence flags, validation rules list.
- **Dependencies:** `/etc/group`, optional `/etc/gshadow`, `/etc/passwd`, `login.defs` (`MAX_MEMBERS_PER_GROUP`).
- **Integration role:** Recovery/validation tool for corrupted or inconsistent group entries.
- **Risks:** Interactive deletion can remove data; doc typo `"/etc/ghadow"` in warning text.
- **Study notes:** Distinguishes fatal vs warning checks and when other tools cannot repair entries.

## `sources/base-system/shadow/man/gshadow.5.xml`
- **Purpose:** Format and semantics of `/etc/gshadow`.
- **Important symbols/config:** Four colon-separated fields: group, encrypted password, admins, members; lock semantics with leading `!`.
- **Dependencies:** `gpasswd`, `newgrp`, group management tools.
- **Integration role:** Secure companion to `/etc/group` for sensitive group auth/admin metadata.
- **Risks:** Must be unreadable to regular users; mismatch with `/etc/group` causes authorization confusion.
- **Study notes:** Password in `/etc/gshadow` supersedes `/etc/group`.

## `sources/base-system/shadow/man/its.rules`
- **Purpose:** ITS rules guiding translation segmentation/inline handling.
- **Important symbols/config:** `withinTextRule` for many inline elements (`command`, `option`, `filename`, etc.).
- **Dependencies:** `itstool` in translation make flow.
- **Integration role:** Preserves structural inline semantics during PO extraction/application.
- **Risks:** Selector typo/coverage gaps can distort translation boundaries; includes misspelled `replacable` plus correct `replaceable`.
- **Study notes:** Important for localization quality and avoiding malformed translated XML.

## `sources/base-system/shadow/man/lastlog.8.xml`
- **Purpose:** Report/modify last-login records.
- **Important symbols/config:** Query filters (`-b/-t/-u/-a`) and mutation flags (`-C/-S`) for per-user records; `LASTLOG_UID_MAX` config entity.
- **Dependencies:** `/var/log/lastlog`, `/etc/passwd`, `/etc/login.defs`.
- **Integration role:** Audit and maintenance tool for login recency metadata.
- **Risks:** Sparse file behavior can be misread as huge disk usage; large UID gaps appear as hangs.
- **Study notes:** Build/profile controls whether page is included (`ENABLE_LASTLOG` and PAM conditions in make logic).

## `sources/base-system/shadow/man/limits.5.xml`
- **Purpose:** Syntax and semantics for legacy `/etc/limits` resource control.
- **Important symbols/config:** `LIMITS_STRING` grammar with resource letters (`A,C,D,...,U`), user/group/default precedence behavior.
- **Dependencies:** Consumed by `login`-related logic; references `config.h` `LIMITS_FILE`.
- **Integration role:** Documents per-login resource-limit policy layer.
- **Risks:** Format is compact/opaque; comments after username unsupported; easy misconfiguration.
- **Study notes:** Explicitly cannot enforce limits on UID 0 via this mechanism.

## `sources/base-system/shadow/man/login.1.xml`
- **Purpose:** Main session-establishment command documentation.
- **Important symbols/config:** Multiple invocation forms (`-f/-h/-p/-r`), extensive `login.defs` entity coverage (console/env/fail/mail/quota/etc.), PAM-conditioned behavior.
- **Dependencies:** passwd/shadow/utmp/wtmp/motd/nologin/ttytype/login.defs and surrounding init/getty ecosystem.
- **Integration role:** Central auth/session entrypoint; ties many policy knobs to runtime behavior.
- **Risks:** High option/config complexity; behavior highly compile-time and PAM-stack dependent.
- **Study notes:** Duplicated caveat about utmp cleanup responsibility is intentional emphasis.

## `sources/base-system/shadow/man/login.access.5.xml`
- **Purpose:** Access control table format for login allow/deny by user+origin.
- **Important symbols/config:** Rule tuple `permission:users:origins`, `EXCEPT`, `ALL`, `LOCAL`, netgroup mentions.
- **Dependencies:** Used by login flow when enabled; relies on local account/group and possibly NIS.
- **Integration role:** Fine-grained pre-auth access gating.
- **Risks:** First-match semantics can create unexpected allow/deny outcomes; group matching excludes primary GID-only membership.
- **Study notes:** File section references `/etc/login.defs` (not `login.access`)—worth verifying for documentation accuracy.

## `sources/base-system/shadow/man/login.defs.5.xml`
- **Purpose:** Canonical reference for shadow suite configuration variables and cross-tool mapping.
- **Important symbols/config:** Large entity list for policy knobs; `CROSS REFERENCES` section maps each utility to parameters; PAM-only `BUGS` section notes reduced influence under PAM.
- **Dependencies:** `login.defs.d/*.xml` fragments, many tool man pages, profile conditions (`pam`, `tcb`, `bcrypt`, `yescrypt`).
- **Integration role:** Documentation hub connecting compile/runtime policy to all shadow commands.
- **Risks:** Very high drift surface; variable usage changes can invalidate cross-reference table.
- **Study notes:** Critical anchor for understanding why per-tool pages include only subsets of settings.

## `sources/base-system/shadow/man/newgidmap.1.xml`
- **Purpose:** Set GID map for user namespaces.
- **Important symbols/config:** Triplet mapping arguments, `fd:N` anti-TOCTTOU mode, one-time-use per process note.
- **Dependencies:** `/proc/[pid]/gid_map`, `/etc/subgid` or NSS subid module (mutually exclusive).
- **Integration role:** Privileged helper in container/userns setup flows.
- **Risks:** Ownership/range validation failures are common; root still requires valid delegation entry.
- **Study notes:** Security-sensitive interface; docs call out TOCTTOU mitigation explicitly.

## `sources/base-system/shadow/man/newgrp.1.xml`
- **Purpose:** Switch current group in session (optionally with login-like env reset).
- **Important symbols/config:** Optional `-` behavior; `SYSLOG_SG_ENAB` entity; gshadow-conditioned group/password source.
- **Dependencies:** passwd/shadow/group/(gshadow), login.defs.
- **Integration role:** Runtime privilege context switching tool for group access.
- **Risks:** Password/group-member logic is subtle; empty group passwords deny non-members.
- **Study notes:** Behavior differs from `sg` because some shells treat `newgrp` specially.

## `sources/base-system/shadow/man/newuidmap.1.xml`
- **Purpose:** Set UID map for user namespaces.
- **Important symbols/config:** Same core semantics as `newgidmap`, with `uid/loweruid/count` triplets and `fd:N` mode.
- **Dependencies:** `/proc/[pid]/uid_map`, `/etc/subuid` or NSS subid module.
- **Integration role:** Companion privileged helper for userns UID mapping.
- **Risks:** Same delegation and one-shot constraints; easy failure in rootless/container tooling if subuids misconfigured.
- **Study notes:** Near-parallel page with `newgidmap`; differences are file/ID type only.

## `sources/base-system/shadow/man/newusers.8.xml`
- **Purpose:** Batch create/update users and groups from passwd-like input.
- **Important symbols/config:** Input field semantics (`pw_*`), `--badname`, `-r`, optional crypto controls (no-PAM), many login.defs entities for IDs/password aging/subids.
- **Dependencies:** passwd/shadow/group/gshadow, login.defs, optional PAM and subid files.
- **Integration role:** High-throughput provisioning/update tool.
- **Risks:** Input may contain cleartext passwords; partial operational outcomes (e.g., home dir creation failures) can continue without hard stop.
- **Study notes:** Two-pass behavior under PAM is essential for interpreting failures.

## `sources/base-system/shadow/man/nologin.8.xml`
- **Purpose:** Non-login shell that politely denies account access.
- **Important symbols/config:** No options; logs `SSH_ORIGINAL_COMMAND` if set.
- **Dependencies:** Typically used as shell field in account DB.
- **Integration role:** Account-disabling mechanism at shell layer.
- **Risks:** Confusion between `nologin(8)` per-account shell and `nologin(5)` global login disabling.
- **Study notes:** Historic BSD provenance included.

## `sources/base-system/shadow/man/passwd.1.xml`
- **Purpose:** Password/account validity management command.
- **Important symbols/config:** Rich option set for lock/expire/aging/status/stdin/prefix-chroot; no-PAM config entities for complexity/encryption.
- **Dependencies:** passwd/shadow, PAM stack when enabled, optionally login.defs.
- **Integration role:** Primary credential lifecycle command for users/admins.
- **Risks:** Locking (`-l`) does not fully disable account; `-s/--stdin` and repository/prefix modes can be misused in automation.
- **Study notes:** Includes practical security guidance and explicit account-disable recommendation via `usermod --expiredate 1`.

## `sources/base-system/shadow/man/passwd.5.xml`
- **Purpose:** Format definition for `/etc/passwd`.
- **Important symbols/config:** Seven colon-separated fields; semantics of `x`, empty password, leading `!`, and backup file `/etc/passwd-`.
- **Dependencies:** `shadow(5)`, `crypt(3)`, and tools reading passwd.
- **Integration role:** Foundational account metadata schema for nearly all suite tools.
- **Risks:** GECOS can contain non-ASCII/control chars; parsing should be locale-safe (`C` locale note).
- **Study notes:** Clarifies that invalid crypt strings disable Unix-password auth but not necessarily all auth methods.

## `sources/base-system/shadow/man/porttime.5.xml`
- **Purpose:** Format for tty/time-based login access control.
- **Important symbols/config:** `ttylist:userlist:timeexpr`, day abbreviations (`Wk`, `Al`), ordered rule processing.
- **Dependencies:** Consumed by login policy checks.
- **Integration role:** Restricts login windows by terminal and account.
- **Risks:** Rule ordering and shorthand time syntax are error-prone.
- **Study notes:** Examples show deny-by-empty-time fallback pattern.

## `sources/base-system/shadow/man/pwck.8.xml`
- **Purpose:** Integrity checker for passwd/shadow (and tcb mode details).
- **Important symbols/config:** Fatal vs warning checks, read-only/sort/quiet/badname options, entities for password aging and TCB settings.
- **Dependencies:** passwd/shadow/group and optionally `/etc/tcb`; login.defs variables.
- **Integration role:** Core repair/validation tool before conversion or bulk account ops.
- **Risks:** Interactive deletion of malformed lines; alternative shadow file unsupported with `USE_TCB`.
- **Study notes:** Strongly complements `pwconv`/`grpconv` workflows.

## `sources/base-system/shadow/man/pwconv.8.xml`
- **Purpose:** Docs for `pwconv/pwunconv/grpconv/grpunconv` conversions between plain and shadowed account files.
- **Important symbols/config:** Conversion algorithm steps, lock behavior, TCB caveats, relevant login.defs vars.
- **Dependencies:** `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`, `pwck/grpck`.
- **Integration role:** Migration/normalization utilities for account storage format.
- **Risks:** Invalid/duplicate entries can cause looping/failures; some aging data lost on `pwunconv`.
- **Study notes:** Advises pre-run integrity checks; TCB requires separate conversion path.

## `sources/base-system/shadow/man/sg.1.xml`
- **Purpose:** Execute command under different group ID (newgrp-like, command-oriented).
- **Important symbols/config:** `-`/`-l` login-shell mode, `-c` command option, `SYSLOG_SG_ENAB` config entity.
- **Dependencies:** passwd/shadow/group/gshadow and `login.defs`.
- **Integration role:** One-shot group-context execution utility.
- **Risks:** Quoting requirements for multi-word commands can cause operational mistakes.
- **Study notes:** Explicitly contrasts shell-replacement behavior versus `newgrp`.

## `sources/base-system/shadow/man/shadow-man.xsl`
- **Purpose:** XSL wrapper customizing DocBook manpage generation.
- **Important symbols/config:** Imports `profile-docbook.xsl`, defines `vendordir` param and substitution map replacing `%vendordir%`.
- **Dependencies:** DocBook XSL toolchain and `generate_mans.mak` passed parameter.
- **Integration role:** Final rendering layer enabling build-time path injection in docs.
- **Risks:** Import points to HTTP URL; toolchain/network packaging choices may affect reproducibility if not locally mirrored.
- **Study notes:** Minimal customization, but critical for conditional vendor-path documentation in pages like `chsh.1`.

