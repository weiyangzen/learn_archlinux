# Research: sources/desktop/flatpak/profile/flatpak.fish

Source group: `group-009705-4699dd761866`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/profile/flatpak.csh`
- **Purpose:** C shell profile hook that prepends Flatpak export data paths into `XDG_DATA_DIRS` so desktop files/icons/appdata from Flatpak installs are discoverable.
- **Important symbols/config:** `_flatpak` (presence check via `where flatpak`), `XDG_DATA_HOME` defaulting to `$HOME/.local/share`, `XDG_DATA_DIRS` defaulting to `/usr/local/share:/usr/share`, `_new_dirs` accumulator, `flatpak --installations` output transformed to `.../exports/share`.
- **Dependencies:** Requires `flatpak`; uses csh/tcsh features (`${%var}`, `foreach`, pattern matching with `=~`); uses `head`; depends on Flatpak CLI output format.
- **Integration role:** Installed as session/profile script for csh-compatible shells; ensures user and system Flatpak installations are included before existing XDG data dirs while avoiding duplicates (including trailing-slash variants).
- **Risks/edge cases:** Uses command substitution split on whitespace, so installation paths with spaces would break; matching logic is string-based and may have subtle false positives on unusual path shapes; relies on `where` availability and csh-specific `%` length semantics.
- **Study notes:** The script explicitly unsets `G_MESSAGES_DEBUG` and forces `GIO_USE_VFS=local` when querying installations, likely to stabilize/quiet Flatpak path discovery in login environments.

### `sources/desktop/flatpak/profile/flatpak.fish`
- **Purpose:** Fish-shell equivalent profile logic to inject Flatpak export `share` directories into `XDG_DATA_DIRS`.
- **Important symbols/config:** `type -q flatpak` gate, `set -x --path XDG_DATA_DIRS` (path-aware exported list), defaults for `XDG_DATA_DIRS` and local `XDG_DATA_HOME`, `installations` list built from local + `flatpak --installations`, reverse iteration `{$installations[-1..1]}/exports/share`, `set -p` prepend.
- **Dependencies:** Fish shell semantics (`set -q`, list indexing/ranges, `contains`); Flatpak CLI; environment variables `G_MESSAGES_DEBUG` and `GIO_USE_VFS`.
- **Integration role:** Vendor fish config snippet (installed under fish `vendor_conf.d`) to keep Flatpak app metadata visible in Fish user sessions.
- **Risks/edge cases:** Assumes fish path-list behavior for dedupe; spaces in installation paths are safer than sh/csh due to list handling, but brace expansion and list construction still depend on fish parsing expectations; ordering behavior is intentional but non-obvious (reverse loop + prepend).
- **Study notes:** Compared with sh/csh versions, fish is structurally cleaner due to native path lists and explicit `contains` checks.

### `sources/desktop/flatpak/profile/flatpak.sh`
- **Purpose:** POSIX sh profile hook adding Flatpak export paths to `XDG_DATA_DIRS`.
- **Important symbols/config:** `command -v flatpak` guard, subshell pipeline computing `new_dirs`, fallback `XDG_DATA_HOME` and `XDG_DATA_DIRS`, duplicate suppression via `case ":$XDG_DATA_DIRS:"` checks, final export/assignment with optional prefix.
- **Dependencies:** POSIX shell, `flatpak`, `read`, parameter expansion; behavior depends on newline-delimited installation paths from Flatpak.
- **Integration role:** Generic shell profile script for sh-compatible environments (likely sourced during session startup) to make Flatpak desktop resources discoverable system-wide per-user session.
- **Risks/edge cases:** `read -r` loop is newline-safe but not robust if paths contain newlines; duplicate detection is string-pattern based; if `XDG_DATA_DIRS` has unusual formatting, dedupe may miss equivalents.
- **Study notes:** This is the reference implementation pattern mirrored by csh/fish variants: discover installs, map to `/exports/share`, prepend missing paths, keep existing defaults intact.

### `sources/desktop/flatpak/profile/meson.build`
- **Purpose:** Build/install manifest wiring shell-specific profile snippets into their target install locations.
- **Important symbols/config:** `install_data('flatpak.csh','flatpak.sh', install_dir : profile_dir)` and `install_data('flatpak.fish', install_dir : get_option('datadir') / 'fish' / 'vendor_conf.d')`.
- **Dependencies:** Meson build system; externally defined `profile_dir`; standard `datadir` option.
- **Integration role:** Ensures runtime profile scripts are distributed to appropriate shell startup locations so path augmentation happens automatically.
- **Risks/edge cases:** Correctness depends on `profile_dir` being defined appropriately by parent Meson files; fish install path assumes distro/system fish reads `vendor_conf.d` from configured `datadir`.
- **Study notes:** Separation by shell file type indicates intentional multi-shell support rather than runtime shell detection in a single script.

