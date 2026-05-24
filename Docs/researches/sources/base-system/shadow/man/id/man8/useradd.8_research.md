# Research: sources/base-system/shadow/man/id/man8/useradd.8

Source group: `group-004484-5dd08c33915b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/man/id/man8/useradd.8`

**Purpose**
- Indonesian man page for `useradd(8)`: documents creating new users and managing `useradd -D` defaults.
- Captures classic `shadow`/Red Hat-era behavior, including per-user group creation notes and system-account handling.

**Important Symbols / Configuration**
- Core create-user flags: `-c -d -e -f -g -G -m -M -n -r -s -u [-o]`.
- Default-management mode: `-D` with `-b -e -f -g -s`.
- Behavior-defining files:
  - `/etc/default/useradd` for defaults.
  - `/etc/login.defs` for system-wide UID/home policy (`UID_MIN` mentioned).
  - `/etc/skel` as skeleton source when `-m` creates home.
- Account lifecycle knobs:
  - Expiry date (`-e`, format documented as `MM/DD/YY`).
  - Inactive days after password expiry (`-f`, includes `0` and `-1` semantics).

**Dependencies**
- Direct integration with account databases: `/etc/passwd`, `/etc/shadow`, `/etc/group`.
- Group existence is required for `-g` and `-G`.
- References related admin tools: `groupadd/groupmod/groupdel`, `usermod/userdel`, `passwd`, `chfn`, `chsh`.

**Integration Role**
- Serves as operator-facing contract for local account provisioning policy.
- Bridges command-line options with persistent system policy files (`login.defs`, `default/useradd`) and filesystem state (`/etc/skel`, home directories).

**Risks / Caveats**
- Contains distribution-specific and potentially dated assumptions:
  - Red Hat-specific notes (`-n`, `-r` behavior).
  - UID guidance like “>999” and “0–999 system accounts” may differ on modern systems.
- Date format requirement (`MM/DD/YY`) can cause operator error in non-US locales.
- Explicit limitation: cannot add users to NIS groups from client side; must be done on NIS server.
- Minor textual quality issues in translation (typos) could reduce operational clarity.

**Study Notes**
- Treat this as historical/translation documentation; verify runtime behavior against the installed `useradd` on target distro.
- When auditing account automation, map each option here to current defaults in `/etc/default/useradd` and `/etc/login.defs`.
- Pay special attention to `-m/-M`, `-r`, UID allocation, and expiry/inactive semantics, since these are common sources of provisioning drift.

