# Research: sources/base-system/shadow/etc/shadow-maint/Makefile.am

Source group: `group-004428-87d4f1604bb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/etc/shadow-maint/Makefile.am`

### Purpose
Defines Automake distribution metadata for `shadow-maint` helper scripts, specifically scripts run before deleting groups/users.

### Important Symbols / Configuration
- `shadowmaint_files`:
  - `groupdel-pre.d/01-kill_group_procs.sh`
  - `userdel-pre.d/01-kill_user_procs.sh`
- `EXTRA_DIST = $(shadowmaint_files)`:
  - Ensures these scripts are included in source tarballs (`make dist`) even if not directly built/installed by standard targets.

### Dependencies
- Build system dependency on **Automake** variable semantics (`EXTRA_DIST`).
- Runtime relevance depends on external hook execution logic (not shown here) that would consume `groupdel-pre.d/*` and `userdel-pre.d/*`.

### Integration Role
- Acts as packaging glue in the Shadow project’s maintenance-hook area.
- Connects maintenance scripts to release artifacts so downstream packagers/users receive pre-delete process cleanup scripts.

### Risks
- If new maintenance scripts are added but not appended to `shadowmaint_files`, they may be omitted from distributed tarballs.
- If paths drift (renames/moves), stale entries can cause dist failures or missing expected scripts.

### Study Notes
- Verify corresponding `Makefile.am`/`configure.ac` install rules to confirm whether these scripts are only distributed or also installed.
- Inspect hook runner implementation to validate execution order and failure behavior for `01-kill_*_procs.sh`.

