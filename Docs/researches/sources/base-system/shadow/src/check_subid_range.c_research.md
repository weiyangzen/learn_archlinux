# Research: sources/base-system/shadow/src/check_subid_range.c

Source group: `group-004546-6e1d6e2d076e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/src/.gitignore`
- **Purpose:** Ignores built binaries generated from `src/` tools in shadow-utils (e.g., `passwd`, `groupadd`, `chage`, `getsubids`).
- **Important symbols/config:** Leading `/` anchors ignore rules to this directory only; list includes both production tools and subid test/helper binaries.
- **Dependencies:** Mirrors `Makefile.am` program targets.
- **Integration role:** Keeps source tree clean during local builds/autotools workflows.
- **Risks / study notes:** If new binaries are added but not listed, repo noise appears; if stale entries remain, low impact but may hide unexpected artifacts.

### `sources/base-system/shadow/src/.indent.pro`
- **Purpose:** Canonical GNU indent style config for this directory.
- **Important symbols/config:** `-kr` (K&R style), `-i8` (8-space indent), `-bad`, `-pcs`, `-l80`.
- **Dependencies:** Used by developers/tools invoking `indent`.
- **Integration role:** Enforces legacy formatting consistency in C sources.
- **Risks / study notes:** Diverges from many modern style guides; mechanical reformatting can create large diffs.

### `sources/base-system/shadow/src/Makefile.am`
- **Purpose:** Automake build/install definition for all core shadow `src` executables.
- **Important symbols/config:** Program groups (`bin_PROGRAMS`, `sbin_PROGRAMS`, `ubin_PROGRAMS`, `usbin_PROGRAMS`), privilege bits (`suidperms`, `sgidperms`), feature gates (`WITH_SU`, `WITH_TCB`, `ENABLE_SUBIDS`, `ENABLE_LASTLOG`, `FCAPS`, `USE_PAM`).
- **Dependencies:** Links against `libshadow.la`, optional PAM/audit/SELinux/cap/econf/libsubid libs; per-binary `*_LDADD` and `*_CPPFLAGS`.
- **Integration role:** Central wiring for which binaries exist, where installed, and post-install permission/capability adjustments (`chmod`, `setcap`, symlinks).
- **Risks / study notes:** Privilege handling is security-critical; conditional blocks can drift across distros/build flags; verify `ENABLE_SUBIDS`/`FCAPS` logic for `newuidmap/newgidmap`.

### `sources/base-system/shadow/src/chage.c`
- **Purpose:** Manage password aging/account expiration fields for a user (`/etc/shadow` + `/etc/passwd` interplay).
- **Important symbols/config:** Flags `-d/-E/-I/-l/-m/-M/-W/-i/-R/-P`; globals `mindays/maxdays/lstchgdate/warndays/inactdays/expdate`; key functions `process_flags`, `get_defaults`, `update_age`, `open_files/close_files`, `fail_exit`.
- **Dependencies:** `pwio`/`shadowio`, SELinux/audit hooks, date parsing (`strtoday`, `day_to_str`), localization/logging.
- **Integration role:** Writes shadow aging policy atomically via lock/open/update/close/unlock flow; supports read-only listing for non-root (self only).
- **Risks / study notes:** Overflow/edge-date handling is explicit but delicate; mixed privilege transitions (`setreuid/setregid`) and chroot/prefix SELinux bypass logic need careful auditing.

### `sources/base-system/shadow/src/check_subid_range.c`
- **Purpose:** Test utility to verify whether an owner has a specific subuid/subgid range.
- **Important symbols/config:** CLI shape `owner [u|g] start count`; `have_sub_uids` / `have_sub_gids`; exit `0` success, `1` failure.
- **Dependencies:** `subordinateio`, ID parsers (`get_uid`, `str2ul`), logging init.
- **Integration role:** Diagnostic/testing helper for subordinate ID allocation behavior.
- **Risks / study notes:** Minimal argument validation and terse failure signaling; intended for scripts/tests, not user-friendly admin workflows.

### `sources/base-system/shadow/src/chfn.c`
- **Purpose:** Change GECOS fields in passwd entry (full name, room, work/home phone, other).
- **Important symbols/config:** Restriction logic via `CHFN_RESTRICT`; auth via PAM or `CHFN_AUTH`; field flags `-f/-r/-w/-h/-o`; `update_gecos`.
- **Dependencies:** `pwio`, `getdef`, optional PAM/SELinux, cache flushers (`nscd`, `sssd`), field validators.
- **Integration role:** User self-service profile edits with policy gates; writes `/etc/passwd` under lock.
- **Risks / study notes:** Root/non-root behavior differs sharply; input legality checks are strict but fixed-size buffers and legacy field length assumptions (80 chars) are important constraints.

### `sources/base-system/shadow/src/chgpasswd.c`
- **Purpose:** Batch-update **group** passwords from stdin (`group:newpass` lines).
- **Important symbols/config:** `-e` (already encrypted), `-c` crypt method, `-s` rounds/cost; optional shadow-group path under `SHADOWGRP`.
- **Dependencies:** `groupio` (+ `sgroupio`), crypto helpers (`crypt_make_salt`, `pw_encrypt`), parsing helpers, logging/cache flush.
- **Integration role:** Transaction-like bulk group password change: accumulate updates, abort all on any parse/update error.
- **Risks / study notes:** Plaintext input handling and hash-method config are high risk; mixed `group`/`gshadow` synchronization logic should be regression-tested across shadow/non-shadow group states.

### `sources/base-system/shadow/src/chpasswd.c`
- **Purpose:** Batch-update **user** passwords from stdin (`user:newpass` lines), with optional PAM path.
- **Important symbols/config:** `-e/-c/-s/-R/-P`; `get_salt`; `is_valid_hash` gate when `-e`; dual path `use_pam` vs direct file edits.
- **Dependencies:** PAM (optional), `pwio`/`shadowio`, `getdef` defaults for creating shadow entries, crypto and hash validation utilities.
- **Integration role:** Core bulk password administration tool; updates passwd/shadow and sets `sp_lstchg`.
- **Risks / study notes:** Behavior differs significantly with PAM and `-P` prefix; note partial-update semantics with PAM (cannot roll back like file-based mode).

### `sources/base-system/shadow/src/chsh.c`
- **Purpose:** Change login shell in passwd entry.
- **Important symbols/config:** `-s` shell, `-R`; shell policy via `/etc/shells` or libeconf vendor+etc merge (`HAVE_VENDORDIR`), restricted-shell checks.
- **Dependencies:** `pwio`, `getdef`, optional PAM/SELinux, shell listing APIs (`getusershell` or econf).
- **Integration role:** Enforces policy for non-root shell changes, then commits passwd update and flushes caches.
- **Risks / study notes:** Root gets warnings but may set invalid shell; non-root path is stricter. Audit focus: restricted-shell logic and existence/executable checks.

### `sources/base-system/shadow/src/faillog.c`
- **Purpose:** Inspect and modify per-UID failure counters/limits in faillog database.
- **Important symbols/config:** Modes `-a/-u/-t/-l/-m/-r`; core ops `print`, `reset`, `setmax`, `set_locktime`; sparse-file offset logic via `lookup_faillog`.
- **Dependencies:** `faillog.h`, passwd iteration APIs, numeric parsers, time formatting.
- **Integration role:** Administrative maintenance for account lockout metadata.
- **Risks / study notes:** Sparse-file math/overflow handling is explicit and critical; range operations can touch many UIDs, including non-existing users with `-a`.

### `sources/base-system/shadow/src/free_subid_range.c`
- **Purpose:** Test helper to release a subordinate ID range for a user (`subuid` or `subgid`).
- **Important symbols/config:** `-g` toggles gid mode; calls `subid_ungrant_uid_range` / `subid_ungrant_gid_range`.
- **Dependencies:** `subid` library, getopt, numeric parsing.
- **Integration role:** Developer/testing utility for subid allocator behavior.
- **Risks / study notes:** Lacks robust parse-error checks on `str2ul` return values; should not be treated as hardened admin CLI.

### `sources/base-system/shadow/src/get_subid_owners.c`
- **Purpose:** Query owners (UIDs) of a given subordinate uid/gid.
- **Important symbols/config:** `-g` for subgid query; `subid_get_uid_owners` / `subid_get_gid_owners`; prints one UID per line.
- **Dependencies:** `subid` library, ID parsers, simple CLI handling.
- **Integration role:** Introspection utility for debugging ownership conflicts in subid maps.
- **Risks / study notes:** Error paths are coarse (`No owners found`); naming/help text is slightly inconsistent (`subuid` wording with `-g`).

### `sources/base-system/shadow/src/getsubids.c`
- **Purpose:** List subordinate ID ranges assigned to a user (uid or gid mode).
- **Important symbols/config:** `-g` selects gid ranges; uses `subid_get_uid_ranges` / `subid_get_gid_ranges`; outputs indexed lines.
- **Dependencies:** `subid` API, string helpers, stdio/stdlib.
- **Integration role:** Read-only diagnostics for namespace/subid allocation state.
- **Risks / study notes:** Checks `ranges` pointer but not negative `count` explicitly; caller-facing output format is script-friendly but not stable-spec’d here.

### `sources/base-system/shadow/src/gpasswd.c`
- **Purpose:** Administer group membership/admins and group password.
- **Important symbols/config:** Modes `-a/-d/-M/-A/-r/-R` or interactive password change; shadow-group conditional behavior (`SHADOWGRP`); extensive syslog/audit cleanup hooks.
- **Dependencies:** `groupio` (+ `sgroupio`), password prompt/encryption helpers, list manipulation helpers, cleanup framework.
- **Integration role:** High-impact group-management command coordinating `/etc/group` and `/etc/gshadow` with logging/audit coverage.
- **Risks / study notes:** Complex control flow and many mutually exclusive flags; permission model differs with/without shadow groups; signal handling around tty password input deserves security review.

### `sources/base-system/shadow/src/groupadd.c`
- **Purpose:** Create a new group (optionally system group, fixed gid, initial members, password).
- **Important symbols/config:** `-g/-o/-f/-r/-p/-U/-K/-R/-P`; gid selection via `find_new_gid`; pre/post hooks via `run_parts`.
- **Dependencies:** `groupio` (+ optional `sgroupio`), `getdef`, name validators, prefix-aware passwd/group lookup.
- **Integration role:** Provisioning entrypoint for group DB updates, including optional gshadow entry creation.
- **Risks / study notes:** `-p` expects encrypted password (danger if misunderstood); hook scripts in `/etc/shadow-maint/*` add integration surface and failure modes.

### `sources/base-system/shadow/src/groupdel.c`
- **Purpose:** Delete a group from group databases.
- **Important symbols/config:** `-f` bypasses primary-group safety check; `-R/-P` namespace options; pre/post `run_parts` hooks.
- **Dependencies:** `groupio` (+ optional `sgroupio`), passwd iteration for primary-group check, cleanup/audit/logging framework.
- **Integration role:** Removes group entries and keeps gshadow in sync.
- **Risks / study notes:** Forced deletion can orphan users’ primary gid semantics; primary-group scan is linear and prefix-sensitive.

### `sources/base-system/shadow/src/groupmod.c`
- **Purpose:** Modify existing group attributes (name, gid, password, members).
- **Important symbols/config:** `-n/-g/-o/-p/-U/-a`; updates primary gids in passwd when gid changes (`update_primary_groups`); conditional gshadow updates.
- **Dependencies:** `groupio`, `pwio`, optional `sgroupio`, cleanup reporting structures, prefix lookups.
- **Integration role:** Central mutator for group metadata with synchronized multi-file updates.
- **Risks / study notes:** Multi-database transaction complexity is high; membership replacement vs append (`-a`) is easy to misuse; partial failure handling should be tested under IO errors.

### `sources/base-system/shadow/src/grpck.c`
- **Purpose:** Validate and optionally repair group/gshadow database integrity.
- **Important symbols/config:** `-r` read-only, `-s` sort, `-S` silence warnings, optional custom file paths; functions `check_grp_file`, `check_sgr_file`, `check_members`.
- **Dependencies:** `commonio` internals, `groupio`/`sgroupio`, name validators, interactive `yes_or_no`.
- **Integration role:** Consistency checker/repair tool for malformed, duplicate, or cross-file mismatched entries.
- **Risks / study notes:** Interactive repair decisions are stateful and can be destructive; warning silencing may hide drift between group and gshadow membership sets.

### `sources/base-system/shadow/src/grpconv.c`
- **Purpose:** Convert to shadow-group mode by creating/updating `/etc/gshadow` and normalizing `/etc/group` passwords to `x`.
- **Important symbols/config:** Built only with `SHADOWGRP`; scans both DBs, removes stale gshadow entries, syncs members/password placement.
- **Dependencies:** `groupio`, `sgroupio`, lock/open/update flows, cache flush.
- **Integration role:** Migration utility toward split credential storage (`group` + `gshadow`).
- **Risks / study notes:** One-way semantic move for password location; failures mid-process can leave mixed states if not fully committed.

### `sources/base-system/shadow/src/grpunconv.c`
- **Purpose:** Reverse of `grpconv`: move passwords back into `/etc/group`, then delete `/etc/gshadow`.
- **Important symbols/config:** Requires `SHADOWGRP`; updates only entries where group password is `x`, then `unlink(_PATH_GSHADOW)`.
- **Dependencies:** `groupio`, `sgroupio`, lock sequencing, cache flush.
- **Integration role:** Migration/compatibility utility for non-shadow group-password setups.
- **Risks / study notes:** Destructive step (`unlink /etc/gshadow`) is high impact; ensure backup/rollback strategy before use.

### `sources/base-system/shadow/src/lastlog.c`
- **Purpose:** Read/filter/update `/var/log/lastlog` records.
- **Important symbols/config:** Display filters `-u/-t/-b/-a`; mutation ops `-C` clear, `-S` set-now (require `-u`); LASTLOG_UID_MAX policy handling.
- **Dependencies:** `lastlog.h`, passwd iteration, time formatting, audit hooks, sparse-file offset logic.
- **Integration role:** Operational visibility into login recency and controlled record maintenance.
- **Risks / study notes:** Sparse-file addressing and UID-range logic are key correctness points; `-C/-S` can silently reshape audit/forensics expectations if misused.

