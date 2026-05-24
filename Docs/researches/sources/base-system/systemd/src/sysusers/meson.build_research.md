# Research: sources/base-system/systemd/src/sysusers/meson.build

Source group: `group-008848-44ccf5a9dab6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/sysusers/meson.build`
- **Purpose:** Builds the `systemd-sysusers` tool when `ENABLE_SYSUSERS=1`.
- **Build gate:** `if conf.get('ENABLE_SYSUSERS') != 1` then `subdir_done()`, so this whole component is optional at configure time.
- **Targets defined:**
- `systemd-sysusers` using `extract: files('sysusers.c')`.
- `systemd-sysusers.standalone` reusing objects from `systemd-sysusers` and linking static wrappers/libs.
- **Key dependencies:** `libaudit_cflags` for both binaries; standalone links `libc_wrapper_static`, `libbasic_static`, `libshared_static`, `libsystemd_static`.
- **Integration role:** Provides both the normal installed binary and a static-style standalone variant, useful for environments that need fewer runtime shared-library assumptions.
- **Risks/notes:** Feature availability depends on meson option state; audit-related compile flags are wired at build level, so missing audit setup may alter behavior/feature set.

## `sources/base-system/systemd/src/sysusers/sysusers.c`
- **Purpose:** Implements `systemd-sysusers`, which parses sysusers config and creates/updates `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow` (or under `--root` / `--image`).
- **Primary model:**
- `Item` represents one config directive (`u`, `g`, `m`, `r`) plus parsed fields and state (`todo_user`, `todo_group`, `id_set_strict`, `locked`).
- `Context` tracks pending users/groups/members, existing account DB snapshots, UID/GID range allocation state, and audit FD.
- **Core config semantics (`parse_line`):**
- `u`: add user; supports UID, optional `UID:GID` or `UID:groupname`, home, shell, `!` lock modifier.
- `g`: add group; supports GID; no `!`.
- `m`: add membership user→group mapping; can implicitly trigger user/group creation later.
- `r`: add UID/GID allocation range.
- Specifier expansion is applied to fields; names/shell/home/GECOS are validated.
- **Execution flow (`run`):**
- Parse CLI (`--root`, `--image`, `--replace`, `--inline`, `--dry-run`, `--cat-config`, etc.).
- Optionally mount image and treat mountpoint as `arg_root`.
- Read config files and credential-provided extra lines (`sysusers.extra`), plus password/shell credentials.
- Build default allocation range from `login.defs` if none provided.
- Add implicit users/groups from member lines.
- Lock passwd DB, load existing passwd/group databases, process groups then users, then write files.
- **Write strategy and safety:**
- Writes to labeled temp files, preserves rights, validates collisions, keeps NIS tail entries (`+`/`-`) at end.
- Creates backups as `file-` before renaming temp files into place.
- Emits audit events for created users/groups (host mode only, not `--root`/`--image`, not dry-run).
- **Key dependencies:** Heavy use of internal systemd utility layers for parsing, NSS helpers, uid ranges, file IO, labeling/SMACK, credentials, image dissection/mounting, audit, hashing/maps.
- **Integration role:** This is the account provisioning backend used by sysusers configs (typically from packages/units) to ensure system accounts exist deterministically at boot/build/install time.
- **Risks / edge cases worth attention:**
- `process_item()` return values are ignored in the final group/user loops, so per-item failures can be logged but not propagated as fatal.
- Multi-file commit is sequential (`group` → `gshadow` → `passwd` → `shadow`), so a late failure can leave partial updates despite backups/locking.
- In `write_temporary_group()`, new-group error logging references `gr->gr_name` in the add loop, which may be stale/NULL; should likely use `i->name`.
- `make_backup()` returns raw `errno` on rename failure instead of negative errno style used elsewhere.
- NSS-based existence checks are skipped for alternate roots and are still TOCTOU-sensitive relative to final writes.
- **Study notes:**
- Focus first on `parse_line()`, `process_item()`, `add_user()/add_group()`, and `write_files()` to understand behavior.
- Track how `id_set_strict` changes semantics (required existing GID / UID↔GID collision checks).
- Compare dry-run/log paths vs actual write paths; they diverge in locking, auditing, and filesystem mutation.

