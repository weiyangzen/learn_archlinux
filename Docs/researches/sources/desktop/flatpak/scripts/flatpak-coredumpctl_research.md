# Research: sources/desktop/flatpak/scripts/flatpak-coredumpctl

Source group: `group-009707-52c87ff6fdaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/scripts/flatpak-bisect`

**Purpose**
- CLI helper to bisect Flatpak app/runtime regressions by switching installed commits and tracking “good”/“bad” markers in a local cache file.

**Important symbols / configuration**
- `get_bisection_data()`: initializes bisect state dict (`ref`, `good`, `bad`, `refs`, `log`, `messages`).
- `Bisector.load_cache()` / `dump_data()`: persists state at `~/.cache/flatpak/<name>-<branch>-bisect.status`.
- `setup_flatpak_app()`: resolves installed user ref via GI Flatpak API (`Flatpak.Installation.new_user()`).
- Subcommands:
  - `start`: refresh to latest and load commit history.
  - `bad`, `good`: mark current installed commit and move midpoint.
  - `checkout <commit>`: update to specific commit.
  - `log`: print cached or live OSTree history.
  - `reset`: remove cache and update back to latest.
- `download_history()`: pulls up to depth 250 metadata commits via `ostree pull --commit-metadata-only`.
- `load_refs()`: parses `ostree log` into ordered commit list and per-commit log text.

**Dependencies**
- Python3 stdlib: `argparse`, `os`, `json`, `subprocess`, `re`.
- PyGObject (`gi`) with `Flatpak 1.0`, `GLib`.
- External executables: `flatpak`, `ostree`; optional `$PAGER`.

**Integration role**
- Installed as an executable script (via Meson) in Flatpak tooling set; provides operational debugging/regression workflow without changing core Flatpak code.

**Risks / edge cases**
- Likely bug: uses `self.data['message']` once in `set_reference_commits`; stored key is `messages` (can raise `KeyError`).
- Assumes commits are in `self.data['refs']`; unusual repo states may break midpoint logic.
- Uses `exit()` inside methods (hard process termination).
- `--depth=250` may miss older regressions.
- Cache key is only `name+branch`; runtime/app distinction not encoded in filename.

**Study notes**
- Read together with OSTree log format expectations; parser relies on lines starting with `commit <hash>`.
- Bisect behavior is “manual mark + auto-midpoint checkout”, not a full git-style bisect command loop.

---

### `sources/desktop/flatpak/scripts/flatpak-coredumpctl`

**Purpose**
- Wrapper to open Flatpak app coredumps in `gdb` by extracting dumps with `coredumpctl` and launching `gdb` inside Flatpak runtime/build environment.

**Important symbols / configuration**
- `CoreDumper.clean_args()`: enforces either `--build-directory` or `APP`.
- `run()`:
  - Verifies `coredumpctl` availability.
  - Builds Flatpak invocation:
    - `flatpak run --command=gdb --devel <app>` or
    - `flatpak build <builddir> gdb`.
  - Adds filesystem access: `--filesystem=home`, `--filesystem=<tmpdir>`, plus `--extra-flatpak-args`.
  - Runs `coredumpctl dump <matches>` into tempfile; parses stderr for `Executable: ...`.
  - Strips `/newroot` prefix, then runs gdb with `<executable> <corefile>` + `--gdb-arguments`.

**Dependencies**
- Python3 stdlib: `argparse`, `re`, `shutil`, `sys`, `subprocess`, `shlex`, `tempfile`.
- External executables: `coredumpctl`, `flatpak`, `gdb`.

**Integration role**
- Developer support utility for post-crash debugging of sandboxed apps, bridging host coredump data into Flatpak debug sessions.

**Risks / edge cases**
- `re.findall(".*Executable: (.*)", stderr)` expects a matching line; missing/changed output causes unpack failure.
- If executable is not `/newroot`-prefixed, warning is printed but command still proceeds (may fail later).
- Argument parsing via `shlex.split` is flexible but can still mis-handle complex quoting from user input.
- Requires sufficient permissions/access to coredumps (`coredumpctl` policies).

**Study notes**
- Key design detail: host coredump retrieval + sandboxed debugger execution, with tempfiles as the handoff boundary.

---

### `sources/desktop/flatpak/scripts/meson.build`

**Purpose**
- Meson install manifest for the two Python helper scripts.

**Important symbols / configuration**
- `install_data(...)` installs:
  - `flatpak-bisect`
  - `flatpak-coredumpctl`
- Target directory: `get_option('bindir')`.
- Mode: executable (`rwxr-xr-x`).

**Dependencies**
- Meson build system; no runtime logic here.

**Integration role**
- Ensures both scripts are shipped as user-invocable CLI tools alongside Flatpak binaries.

**Risks / edge cases**
- Uses `install_data` with executable mode; works, but packaging expectations may differ across distros/tooling versus `install_script` patterns.

**Study notes**
- Confirms these scripts are intended as installed developer utilities, not internal-only helpers.

