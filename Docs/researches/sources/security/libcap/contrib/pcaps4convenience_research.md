# Research: sources/security/libcap/contrib/pcaps4convenience

Source group: `group-026748-7ed388be2f18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/contrib/Makefile`
- **Purpose**: Thin aggregator for contrib subprojects; forwards `all` and `clean` targets into each `bug*` directory.
- **Important symbols/config**:
  - `.PHONY: all clean`
  - Loop: `for x in bug* ; do $(MAKE) -C $$x $@ || exit 1 ; done`
- **Dependencies**: POSIX shell, `make`, and matching `bug*` directories.
- **Integration role**: Local contrib build orchestration only; not core libcap runtime logic.
- **Risks**:
  - If `bug*` matches nothing, shell may pass literal `bug*` (depends on shell/glob behavior), causing a failing `make -C`.
  - Stops on first failing subdir (`|| exit 1`), which is good for fail-fast but hides later failures.
- **Study notes**: This is a recursive-make fanout pattern; simple but brittle around glob expansion edge cases.

---

### `sources/security/libcap/contrib/pcaps4convenience`
- **Purpose**: Converts selected user-facing binaries from default privilege model to file capabilities (`setcap`), and can revert them.
- **Important symbols/config**:
  - Capability mapping variables (numeric IDs): `eject=2,17`, `killall=5`, etc.
  - `APPSARRAY=( eject killall modprobe ntpdate qemu route )`
  - `SET=ie` (inheritable+effective model; comments warn `pe` is less restrictive).
- **Dependencies**:
  - Requires root (`id -u == 0`), `which`, `setcap`.
  - Requires FS xattr support + kernel file capabilities (`CONFIG_SECURITY_FILE_CAPABILITIES`).
  - Operationally assumes PAM/capability policy alignment when using inheritable flow.
- **Integration role**: Admin helper script in `contrib`; demonstrates capability-based hardening/migration for convenience tools.
- **Risks / defects in script logic**:
  - Loop bug: `until [ $COUNTER == $UPPER ]` skips the last app in `APPSARRAY`.
  - Test bug: `"$FOUND"=="no"` lacks spacing; in `[` tests this can misbehave and weaken guard logic.
  - Hardcoded `PATH` includes typo `:usr/local/sbin` (missing leading `/`).
  - Uses `which -a` and “first non-symlink” heuristic; may pick unexpected binary on multi-install systems.
- **Study notes**: Numeric capability IDs reduce readability; mapping comments to names is essential for auditing.

---

### `sources/security/libcap/contrib/pcaps4server`
- **Purpose**: Reconfigures server daemons to run as dedicated unprivileged users with file capabilities and non-root SUID startup behavior; supports convert/revert.
- **Important symbols/config**:
  - `APPS` list built incrementally: `apache2 samba bind dhcpd cupsd` (apache1 exists but disabled).
  - Per-service `{service}_convert` / `{service}_revert` functions manage:
    - user/group creation (`useradd`, `groupadd` with fixed IDs),
    - ownership rewrites (`chown`),
    - config edits (`sed -i` for `User`/`Group`),
    - privilege toggles (`chmod u+s/u-s`, `setcap ...=ep` / `setcap -r`).
  - `VERBOSE="-v"` controls command verbosity.
- **Dependencies**:
  - Root required, plus system admin tools: `id`, `groupadd/useradd/userdel/groupdel`, `chown`, `chmod`, `sed`, `setcap`.
  - Hardcoded Slackware-like filesystem paths and daemon locations.
- **Integration role**: Legacy operational migration utility in contrib; not a generic distro-agnostic installer.
- **Risks / defects**:
  - Hardcoded UIDs/GIDs and paths can collide/break on modern systems.
  - Global revert case typo: `rev|renvert)` (misspelling) can break expected `rev` behavior in that code path.
  - Script declares `#!/bin/sh` but uses bashisms (`==`, `echo -e`), reducing portability.
  - Security model intentionally sets non-root SUID bit so “every user can start daemons”; this may be unacceptable in many environments.
  - Broad `chown -R` and config rewrites are invasive and hard to rollback safely if interrupted.
- **Study notes**: This is an opinionated historical hardening experiment; treat as reference, not drop-in production automation.

---

### `sources/security/libcap/contrib/pcaps4suid0`
- **Purpose**: Converts SUID-root binaries to file capabilities (or reverts), targeting either `pe` (legacy setuid-like) or `ie` (PAM-assisted inheritable model).
- **Important symbols/config**:
  - Capability mappings for binaries like `ping`, `traceroute`, `passwd`, `mount`, etc. (numeric capability IDs).
  - `APPSARRAY=( ping traceroute chsh chfn Xorg chage passwd unix_chkpwd mount umount )`
  - `SET=ie` enabled by default (`SET=pe` commented).
- **Dependencies**:
  - Root, `which`, `chmod`, `setcap`.
  - FS xattr support and kernel file capability support.
  - For `ie` semantics, practical dependency on PAM capability inheritance policy (`pam_cap.so` context from comments).
- **Integration role**: Contrib migration script for legacy SUID-to-capabilities transitions.
- **Risks / defects**:
  - Same loop-off-by-one pattern as `pcaps4convenience`: last app not processed.
  - Same `[` test spacing issue (`"$FOUND"=="no"`), likely logic fragility.
  - Uses `which -a` + first non-symlink selection; ambiguous on systems with multiple binary copies.
  - Reversion blindly restores `u+s` on target files, which may not match original distro permissions/state.
- **Study notes**: Script captures the core tradeoff between `pe` and `ie`; strong candidate for modernization with idempotent checks and explicit per-file state tracking.

