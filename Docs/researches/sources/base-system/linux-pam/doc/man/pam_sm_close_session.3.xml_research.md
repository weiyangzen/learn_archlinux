# Research: sources/base-system/linux-pam/doc/man/pam_sm_close_session.3.xml

Source group: `group-003695-910e97246886`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/doc/man/meson.build`
- Purpose: Build-rule driver for Linux-PAM manpages from DocBook XML.
- Important symbols/configuration: `man` list maps primary page + alias outputs; `docbook_rng` validation; `stringparam_vendordir` and `stringparam_profileconditions` affect conditional content.
- Dependencies: `xmllint` (`--relaxng`, `--xinclude`), `xsltproc`, `custom_man_xsl`, Meson `custom_target`.
- Integration role: Enforces XML validity, generates/install man pages into `mandir/man{section}`, and installs aliases in one target.
- Risks: Build hard-fails on invalid XML/XInclude; alias/output ordering mistakes can misgenerate links; section is inferred from filename suffix.
- Study notes: This file is the index of what docs ship and which pages are aliases (`pam_verror.3`, `pam_vinfo.3`, etc.).

### FILE: `sources/base-system/linux-pam/doc/man/misc_conv.3.xml`
- Purpose: Documents `misc_conv` (libpam_misc text conversation helper with timeout extras).
- Important symbols/configuration: globals `pam_misc_conv_warn_time`, `pam_misc_conv_die_time`, message strings, `pam_misc_conv_died`, binary handler function pointers.
- Dependencies: `security/pam_misc.h`; references `pam_conv(3)`, `time(2)`, `libpamc`.
- Integration role: Optional app-side conversation helper outside core `libpam`.
- Risks: Uses global mutable state (thread/process coordination concerns); binary handler API is explicitly “subject to change.”
- Study notes: Non-standard extension; useful for CLI apps needing default prompt logic plus timeout behavior.

### FILE: `sources/base-system/linux-pam/doc/man/pam.3.xml`
- Purpose: API overview manpage for application/module PAM interfaces.
- Important symbols/configuration: lifecycle sequence (`pam_start`→auth/account/password/session/data/env→`pam_end`), broad error-code catalog.
- Dependencies: `pam_appl.h`, `pam_modules.h`, `pam_ext.h`; many related manpages.
- Integration role: Conceptual map tying all per-function docs into one transaction model.
- Risks: If implementers follow only this page, they may miss per-function caveats; emphasizes per-thread handle ownership.
- Study notes: Best “entry point” doc before deep-diving individual calls.

### FILE: `sources/base-system/linux-pam/doc/man/pam.8.xml`
- Purpose: Sysadmin-facing Linux-PAM conceptual and deployment overview.
- Important symbols/configuration: stack groups (`account`, `auth`, `password`, `session`); config precedence `/etc/pam.d` over `/etc/pam.conf`; vendor dirs with conditional `%vendordir%`.
- Dependencies: Runtime config layout and syslog behavior; refs to `pam(3)`.
- Integration role: Bridges policy files to library behavior for system operators.
- Risks: Misunderstanding precedence can cause wrong active policy; vendor override behavior is easy to miss.
- Study notes: Complements `pam.conf(5)` by explaining why the stack model exists.

### FILE: `sources/base-system/linux-pam/doc/man/pam.conf-desc.xml`
- Purpose: Reusable description fragment for `pam.conf(5)`.
- Important symbols/configuration: `/etc/pam.conf` vs `pam.d` directory behavior.
- Dependencies: Included via XInclude by `pam.conf.5.xml`.
- Integration role: Shared prose module to avoid duplication.
- Risks: If edited out of sync with other fragments, assembled page becomes inconsistent.
- Study notes: Treat as component content, not standalone manpage.

### FILE: `sources/base-system/linux-pam/doc/man/pam.conf-dir.xml`
- Purpose: Reusable fragment explaining per-service `pam.d` directories.
- Important symbols/configuration: filename = service name (lowercase), format excludes `service` token, vendor directory fallback.
- Dependencies: XIncluded into `pam.conf.5.xml`.
- Integration role: Documents operational directory-based config model.
- Risks: Case/lowercase requirement can be overlooked and cause silent policy mismatch.
- Study notes: Key for distro packaging and service policy override semantics.

### FILE: `sources/base-system/linux-pam/doc/man/pam.conf-syntax.xml`
- Purpose: Full grammar/reference for PAM policy line syntax.
- Important symbols/configuration: `service type control module-path module-arguments`; control keywords and `[value=action]`; `include`/`substack`; jump actions; `-type` no-log behavior.
- Dependencies: Relates return codes to `_pam_types.h`; references syslog and many PAM functions.
- Integration role: Canonical parser-facing semantics for auth stack evaluation.
- Risks: Complex control flow (`substack`, numeric jumps, `done/die/reset`) is error-prone and can create auth bypass/lockout bugs.
- Study notes: Most critical document for anyone auditing PAM policy correctness.

### FILE: `sources/base-system/linux-pam/doc/man/pam.conf.5.xml`
- Purpose: Assembled manpage for PAM configuration files.
- Important symbols/configuration: XIncludes `pam.conf-desc/syntax/dir`; FILES section with conditional vendor dir.
- Dependencies: XInclude fragments and build-time XML inclusion.
- Integration role: Published canonical `pam.conf(5)` output.
- Risks: Fragment inclusion failures break build; section id `pam8-files` naming is inconsistent in this file context.
- Study notes: Read this final page, then inspect source fragments for maintenance.

### FILE: `sources/base-system/linux-pam/doc/man/pam_acct_mgmt.3.xml`
- Purpose: Documents app API for account validity checks post-auth.
- Important symbols/configuration: `pam_acct_mgmt(pamh, flags)`; flags `PAM_SILENT`, `PAM_DISALLOW_NULL_AUTHTOK`; return `PAM_NEW_AUTHTOK_REQD`.
- Dependencies: `pam_appl.h`; workflow with `pam_authenticate`/`pam_chauthtok`.
- Integration role: Gate between successful auth and service/session start.
- Risks: Mis-handling `PAM_NEW_AUTHTOK_REQD` leads to insecure access decisions.
- Study notes: Ensure callers branch to password update flow when required.

### FILE: `sources/base-system/linux-pam/doc/man/pam_authenticate.3.xml`
- Purpose: Documents user authentication call.
- Important symbols/configuration: flags `PAM_SILENT`, `PAM_DISALLOW_NULL_AUTHTOK`; identity propagation via `PAM_USER`.
- Dependencies: `pam_start`, `pam_conv`, `pam_get_item`.
- Integration role: Primary auth stack entrypoint.
- Risks: Null-token behavior and max-tries handling impact security and UX.
- Study notes: Caller must always run `pam_end` even on `PAM_ABORT`.

### FILE: `sources/base-system/linux-pam/doc/man/pam_chauthtok.3.xml`
- Purpose: Documents auth-token/password change API.
- Important symbols/configuration: flag `PAM_CHANGE_EXPIRED_AUTHTOK`; key returns `PAM_TRY_AGAIN`, `PAM_AUTHTOK_*`.
- Dependencies: `pam_appl.h`; tied to account-expiry flow.
- Integration role: Password lifecycle management during login or explicit change.
- Risks: Application must treat partial failures as no-change; avoid inconsistent token state assumptions.
- Study notes: Pair with `pam_acct_mgmt` and module-side `pam_sm_chauthtok`.

### FILE: `sources/base-system/linux-pam/doc/man/pam_close_session.3.xml`
- Purpose: Documents app call to end PAM session.
- Important symbols/configuration: `pam_close_session(pamh, flags)`, mainly `PAM_SILENT`.
- Dependencies: Requires prior `pam_open_session`; privileged operations context (`geteuid` note).
- Integration role: Session teardown hook for modules (audit/unmount/etc.).
- Risks: If skipped, module cleanup/accounting can be incomplete.
- Study notes: `xml:id="pam_send"` appears non-descriptive and duplicated elsewhere.

### FILE: `sources/base-system/linux-pam/doc/man/pam_conv.3.xml`
- Purpose: Defines conversation ABI between PAM modules and application.
- Important symbols/configuration: `pam_message`, `pam_response`, `pam_conv`, `msg_style` constants.
- Dependencies: `pam_start`; memory ownership via `free(3)`.
- Integration role: Core interaction channel for prompts/info/errors.
- Risks: Cross-platform ABI discrepancy (Linux vs Solaris for `msg` pointer shape), plus strict response allocation/free contract.
- Study notes: High-value doc for writing custom apps/modules safely.

### FILE: `sources/base-system/linux-pam/doc/man/pam_end.3.xml`
- Purpose: Documents transaction termination and cleanup semantics.
- Important symbols/configuration: `pam_end(pamh, pam_status)`; `PAM_DATA_SILENT` and cleanup callback status propagation.
- Dependencies: `pam_set_data`/`pam_get_data`; `fork(2)` caveat.
- Integration role: Finalizer for all item/data memory and module teardown hooks.
- Risks: Wrong `pam_status` can mislead module cleanup behavior.
- Study notes: After return, all handle-derived pointers are invalid.

### FILE: `sources/base-system/linux-pam/doc/man/pam_error.3.xml`
- Purpose: Extension helpers to send error text through conversation callback.
- Important symbols/configuration: `pam_error`, `pam_verror` varargs/vargs forms.
- Dependencies: `pam_ext.h`, `stdarg(3)`, conversation path.
- Integration role: Uniform module-side user-facing error output.
- Risks: Depends on working conversation function; may fail with `PAM_CONV_ERR`.
- Study notes: Linux-PAM extension, not portable PAM standard API.

### FILE: `sources/base-system/linux-pam/doc/man/pam_fail_delay.3.xml`
- Purpose: Configure randomized delay on auth failure to resist timing attacks.
- Important symbols/configuration: `pam_fail_delay(pamh,usec)`, `PAM_FAIL_DELAY` item override callback, `HAVE_PAM_FAIL_DELAY`.
- Dependencies: `pam_authenticate`, `pam_get_item`/`pam_set_item`.
- Integration role: Shared anti-bruteforce/timing side-channel hardening control.
- Risks: Event-loop apps may block unless custom delay fn is set; misunderstanding reset semantics can invalidate protections.
- Study notes: Longest requested delay wins; applied just before returning failed auth result.

### FILE: `sources/base-system/linux-pam/doc/man/pam_get_authtok.3.xml`
- Purpose: Internal/helper API to retrieve cached or prompted auth tokens.
- Important symbols/configuration: `pam_get_authtok`, `_noverify`, `_verify`; items `PAM_AUTHTOK`/`PAM_OLDAUTHTOK`; options `try_first_pass`, `use_first_pass`, `use_authtok`, `authtok_type`.
- Dependencies: `pam_ext.h`, `pam_sm_chauthtok`, conversation mechanism.
- Integration role: Standardized token acquisition path for modules.
- Risks: Returned pointer is internal data (must not free/overwrite); misuse of noverify/verify can weaken password-change UX/security.
- Study notes: Extension API with strong coupling to stacked module behavior.

### FILE: `sources/base-system/linux-pam/doc/man/pam_get_data.3.xml`
- Purpose: Retrieve module-private data from PAM handle context.
- Important symbols/configuration: `pam_get_data(pamh,name,&data)`; returns constant pointer.
- Dependencies: `pam_modules.h`; paired with `pam_set_data`.
- Integration role: Inter-call/module state channel during a transaction.
- Risks: Not for applications (module-only intent); lifetime tied to handle.
- Study notes: Name uniqueness discipline is essential to avoid collisions.

### FILE: `sources/base-system/linux-pam/doc/man/pam_get_item.3.xml`
- Purpose: Read PAM transaction items (service/user/conv/env-related metadata).
- Important symbols/configuration: includes standard/ext item lists via XInclude; token access restrictions for modules.
- Dependencies: `pam_modules.h`; includes `pam_item_types_std.inc.xml` and `pam_item_types_ext.inc.xml`.
- Integration role: Generic accessor for handle-scoped typed state.
- Risks: Portable code must avoid Linux-only items; doc return text has minor wording inconsistencies.
- Study notes: For username retrieval, docs recommend `pam_get_user` over raw `PAM_USER` reads.

### FILE: `sources/base-system/linux-pam/doc/man/pam_get_user.3.xml`
- Purpose: Canonical API to obtain username with fallback prompting.
- Important symbols/configuration: prompt precedence (`arg` → `PAM_USER_PROMPT` → default `"login: "`), sets `PAM_USER`.
- Dependencies: `pam_start`, `pam_get_item`, `pam_conv`.
- Integration role: Normalizes user identity acquisition for modules/apps.
- Risks: Conversation-driven retrieval can return async-like `PAM_CONV_AGAIN`; caller must handle non-fatal retries.
- Study notes: Returned pointer is owned by PAM; do not modify/free.

### FILE: `sources/base-system/linux-pam/doc/man/pam_getenv.3.xml`
- Purpose: Read one PAM environment variable value by name.
- Important symbols/configuration: `pam_getenv(pamh,name)` returns pointer or `NULL`.
- Dependencies: `pam_appl.h`; interacts with `pam_putenv`/`pam_getenvlist`.
- Integration role: Lightweight env lookup within transaction.
- Risks: Returned memory is PAM-owned; no error code disambiguation beyond `NULL`.
- Study notes: Best when only a single variable is needed.

### FILE: `sources/base-system/linux-pam/doc/man/pam_getenvlist.3.xml`
- Purpose: Export full PAM environment as newly allocated `char **`.
- Important symbols/configuration: returns NULL-terminated `name=value` array; caller must free all.
- Dependencies: `pam_appl.h`; compatible with `execle(3)` envp format.
- Integration role: Bridge from PAM environment to child-process environment.
- Risks: Memory leak risk if caller forgets deep free.
- Study notes: Complements `pam_misc_drop_env` helper.

### FILE: `sources/base-system/linux-pam/doc/man/pam_info.3.xml`
- Purpose: Extension helpers to send informational text via conversation callback.
- Important symbols/configuration: `pam_info`, `pam_vinfo`.
- Dependencies: `pam_ext.h`, `stdarg`, conversation support.
- Integration role: User-facing non-error messaging from modules/library.
- Risks: Same conversation failure modes as `pam_error`.
- Study notes: Linux-PAM extension; non-portable across strict PAM implementations.

### FILE: `sources/base-system/linux-pam/doc/man/pam_item_types_ext.inc.xml`
- Purpose: Reusable include listing Linux-PAM-specific item types.
- Important symbols/configuration: `PAM_FAIL_DELAY`, `PAM_XDISPLAY`, `PAM_XAUTHDATA`, `PAM_AUTHTOK_TYPE`.
- Dependencies: Included by `pam_set_item` and `pam_get_item`.
- Integration role: Central extension item documentation reused across pages.
- Risks: Naming consistency risk with `pam_xauth_data` page (`PAM_XAUTH_DATA` vs `PAM_XAUTHDATA`).
- Study notes: Key portability boundary marker for consumers.

### FILE: `sources/base-system/linux-pam/doc/man/pam_item_types_std.inc.xml`
- Purpose: Reusable include listing core/portable PAM item types.
- Important symbols/configuration: `PAM_SERVICE`, `PAM_USER`, `PAM_TTY`, `PAM_RUSER`, `PAM_RHOST`, `PAM_AUTHTOK`, `PAM_OLDAUTHTOK`, `PAM_CONV`.
- Dependencies: Included by `pam_set_item` and `pam_get_item`.
- Integration role: Defines shared semantic vocabulary for handle items.
- Risks: Trust-level caveats for `PAM_RUSER`/`PAM_RHOST` can be misunderstood by app authors.
- Study notes: Highlights that `PAM_USER` may be remapped by modules over time.

### FILE: `sources/base-system/linux-pam/doc/man/pam_misc_drop_env.3.xml`
- Purpose: libpam_misc helper to securely free env arrays.
- Important symbols/configuration: `pam_misc_drop_env(char **env)` zeroes memory before free.
- Dependencies: `security/pam_misc.h`; complements `pam_getenvlist`.
- Integration role: Safer cleanup utility for environment copies.
- Risks: Non-standard extension; callers must ensure env format is compatible.
- Study notes: Useful in security-sensitive contexts to reduce secret remnants.

### FILE: `sources/base-system/linux-pam/doc/man/pam_misc_paste_env.3.xml`
- Purpose: Upload external env list into PAM environment.
- Important symbols/configuration: `pam_misc_paste_env(pamh, user_envp)` returns `PAM_SUCCESS` on success.
- Dependencies: `security/pam_misc.h`; related to `pam_putenv`.
- Integration role: Bulk-import path for env synchronization.
- Risks: Potentially imports untrusted variables if input not filtered.
- Study notes: Extension in `libpam_misc`, not core standard.

### FILE: `sources/base-system/linux-pam/doc/man/pam_misc_setenv.3.xml`
- Purpose: BSD-like wrapper for setting PAM env variables.
- Important symbols/configuration: `pam_misc_setenv(pamh,name,value,readonly)`; readonly blocks overwrite.
- Dependencies: `pam_putenv`, `security/pam_misc.h`.
- Integration role: Convenience API over `NAME=value` string formatting.
- Risks: `readonly` semantics can surprise callers expecting unconditional set.
- Study notes: Good for cleaner module/app code where BSD-style API preferred.

### FILE: `sources/base-system/linux-pam/doc/man/pam_open_session.3.xml`
- Purpose: Documents app call to begin PAM-managed session.
- Important symbols/configuration: `pam_open_session(pamh, flags)`, `PAM_SILENT`.
- Dependencies: expects prior auth/credentials setup; paired with `pam_close_session`.
- Integration role: Entry hook for session modules (mount/audit/init).
- Risks: Running without needed privileges may cause module failures.
- Study notes: Shares `xml:id="pam_send"` typo pattern with close-session page.

### FILE: `sources/base-system/linux-pam/doc/man/pam_prompt.3.xml`
- Purpose: Extension wrapper around conversation for prompt/response exchange.
- Important symbols/configuration: `pam_prompt`, `pam_vprompt`, `style`, heap-allocated `response`.
- Dependencies: `pam_ext.h`, conversation callback contract.
- Integration role: Reduces boilerplate for modules needing formatted prompts.
- Risks: Caller must `free(response)` on success; conversation failures propagate.
- Study notes: Linux-PAM extension, complements `pam_info`/`pam_error`.

### FILE: `sources/base-system/linux-pam/doc/man/pam_putenv.3.xml`
- Purpose: Set/delete PAM environment variables.
- Important symbols/configuration: accepts `NAME=value`, `NAME=`, or `NAME`(delete); operates on copy unlike libc `putenv`.
- Dependencies: `pam_appl.h`; read via `pam_getenv`/`pam_getenvlist`.
- Integration role: Core env mutation API during auth/session setup.
- Risks: Delete on missing variable returns `PAM_BAD_ITEM`; callers must handle this intentionally.
- Study notes: Memory ownership differs from libc `putenv`, safer API surface.

### FILE: `sources/base-system/linux-pam/doc/man/pam_set_data.3.xml`
- Purpose: Store module-private data plus cleanup callback in PAM context.
- Important symbols/configuration: `pam_set_data(..., cleanup)`; cleanup sees `error_status` with `PAM_DATA_REPLACE`/`PAM_DATA_SILENT`.
- Dependencies: `pam_modules.h`, `pam_get_data`, `pam_end`.
- Integration role: Module state persistence across calls and controlled teardown.
- Risks: Pointer ownership/lifetime errors if module frees/modifies too early.
- Study notes: Central for modules needing transactional state without globals.

### FILE: `sources/base-system/linux-pam/doc/man/pam_set_item.3.xml`
- Purpose: Set/update typed PAM transaction items.
- Important symbols/configuration: includes standard/ext item lists; special pointer types for `PAM_CONV` and `PAM_FAIL_DELAY`.
- Dependencies: `pam_modules.h`; includes item-type `.inc.xml` files.
- Integration role: Primary mutator for handle metadata used by modules.
- Risks: Using Linux-only items harms portability; auth tokens are reset before returning to applications.
- Study notes: API copies data (except function-pointer semantics for certain items).

### FILE: `sources/base-system/linux-pam/doc/man/pam_setcred.3.xml`
- Purpose: App API to establish/refresh/delete credentials after auth.
- Important symbols/configuration: flags `PAM_ESTABLISH_CRED`, `PAM_DELETE_CRED`, `PAM_REINITIALIZE_CRED`, `PAM_REFRESH_CRED`, optional `PAM_SILENT`.
- Dependencies: workflow with `pam_authenticate`, `pam_open_session`, `pam_close_session`; app-level UID/GID setup expected.
- Integration role: Credential lifecycle boundary between auth and session.
- Risks: Misordered calls can leave stale credentials; app must still manage UID/GID/initgroups separately.
- Study notes: SEE ALSO section id naming appears inconsistent (`pam_set_data-see_also`).

### FILE: `sources/base-system/linux-pam/doc/man/pam_sm_acct_mgmt.3.xml`
- Purpose: Module-side contract for account-management hook.
- Important symbols/configuration: signature `(pamh, flags, argc, argv)`; `PAM_DISALLOW_NULL_AUTHTOK`.
- Dependencies: `pam_modules.h`; invoked via app `pam_acct_mgmt`.
- Integration role: Defines what module implementers should do in account phase.
- Risks: Ambiguity around token-null policy can cause differing module behavior.
- Study notes: Mirrors app-side semantics but from module implementer view.

### FILE: `sources/base-system/linux-pam/doc/man/pam_sm_authenticate.3.xml`
- Purpose: Module-side authentication entrypoint contract.
- Important symbols/configuration: same signature family; `PAM_DISALLOW_NULL_AUTHTOK` semantics called out.
- Dependencies: `pam_modules.h`; dispatched during `pam_authenticate`.
- Integration role: Standardized module auth function ABI.
- Risks: Returning success on NULL token when flag absent may be surprising/insecure if stack misconfigured.
- Study notes: Pair with `pam_sm_setcred` to understand full auth-stack module responsibilities.

### FILE: `sources/base-system/linux-pam/doc/man/pam_sm_chauthtok.3.xml`
- Purpose: Module-side password/token update contract.
- Important symbols/configuration: two-phase flags `PAM_PRELIM_CHECK` then `PAM_UPDATE_AUTHTOK`; optional `PAM_CHANGE_EXPIRED_AUTHTOK`.
- Dependencies: `pam_modules.h`; driven by `pam_chauthtok`.
- Integration role: Explains required module behavior for safe token changes.
- Risks: Module authors must handle two-pass logic correctly; `sufficient` control can skip some prelim checks.
- Study notes: Critical for designing robust password-changing modules.

### FILE: `sources/base-system/linux-pam/doc/man/pam_sm_close_session.3.xml`
- Purpose: Module-side session teardown function contract.
- Important symbols/configuration: minimal valid flags (`0` or `PAM_SILENT`), return `PAM_SESSION_ERR|PAM_SUCCESS`.
- Dependencies: `pam_modules.h`; called by `pam_close_session`.
- Integration role: Cleanup endpoint for session modules.
- Risks: Inaccurate return values can hide teardown failures.
- Study notes: SEE ALSO includes self-reference (likely harmless redundancy).

### FILE: `sources/base-system/linux-pam/doc/man/pam_sm_open_session.3.xml`
- Purpose: Module-side session start function contract.
- Important symbols/configuration: minimal flag contract; return `PAM_SESSION_ERR|PAM_SUCCESS`.
- Dependencies: `pam_modules.h`; called by `pam_open_session`.
- Integration role: Startup hook for session-side module work.
- Risks: Any expensive/fragile session init here directly affects login path.
- Study notes: Symmetric counterpart to `pam_sm_close_session`.

### FILE: `sources/base-system/linux-pam/doc/man/pam_sm_setcred.3.xml`
- Purpose: Module-side credential alteration contract.
- Important symbols/configuration: credential flags mirror app API; notes traversal follows auth-stack path from `pam_authenticate`.
- Dependencies: `pam_modules.h`; called via `pam_setcred`.
- Integration role: Module-level implementation details for credential state updates.
- Risks: Misunderstanding “auth stack reuse” semantics can produce inconsistent setcred behavior.
- Study notes: Non-success returns are treated as required failures at aggregate level.

### FILE: `sources/base-system/linux-pam/doc/man/pam_start.3.xml`
- Purpose: Initialize PAM transaction and obtain `pam_handle_t`.
- Important symbols/configuration: `pam_start` and `pam_start_confdir`; sets `PAM_SERVICE`/`PAM_USER`; requires `pam_conv`.
- Dependencies: policy files `/etc/pam.d/<service>` fallback `/etc/pam.conf`.
- Integration role: Mandatory first call for all PAM app workflows.
- Risks: Handle reuse across concurrent authentications is unsupported; error leaves `*pamh` undefined.
- Study notes: `pam_start_confdir` is valuable for tests/chroots/custom policy roots.

### FILE: `sources/base-system/linux-pam/doc/man/pam_strerror.3.xml`
- Purpose: Map PAM error code to localized string.
- Important symbols/configuration: `pam_strerror(pamh, errnum)`; locale-sensitive via `LC_MESSAGES`.
- Dependencies: `pam_appl.h`, locale configuration.
- Integration role: Uniform human-readable diagnostics across PAM callers.
- Risks: Caller may incorrectly assume static/global locale-invariant text.
- Study notes: Returns string pointer always; never modify it.

### FILE: `sources/base-system/linux-pam/doc/man/pam_syslog.3.xml`
- Purpose: Extension logging helpers for PAM/library/modules.
- Important symbols/configuration: `pam_syslog`, `pam_vsyslog`; syslog `priority` is facility|level.
- Dependencies: `syslog.h`, `pam_ext.h`, `stdarg`.
- Integration role: Standardized logging path inside PAM ecosystem.
- Risks: Logging sensitive auth data is possible if format usage is careless.
- Study notes: Void-return API; failures are not surfaced as PAM codes.

### FILE: `sources/base-system/linux-pam/doc/man/pam_xauth_data.3.xml`
- Purpose: Documents `struct pam_xauth_data` for passing X auth data through PAM items.
- Important symbols/configuration: fields `namelen/name`, `datalen/data`; set/get via PAM item.
- Dependencies: `pam_appl.h`; references `pam_get_item`/`pam_set_item`.
- Integration role: Enables GUI/X-aware modules to access display auth context.
- Risks: Item name inconsistency in docs (`PAM_XAUTH_DATA` vs `PAM_XAUTHDATA`) can confuse implementers.
- Study notes: PAM copies structure and pointed fields on set, so caller ownership remains local.

