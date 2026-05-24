# Research: sources/desktop/flatpak/icon-validator/validate-icon.c

Source group: `group-009673-5543f1b5b33b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/icon-validator/meson.build`
**Purpose**
- Builds and installs a small helper executable: `flatpak-validate-icon`.

**Important symbols/configuration**
- `executable('flatpak-validate-icon', ...)` defines the binary target.
- `install : true` and `install_dir : get_option('libexecdir')` place it in libexec (helper-style internal tool, not necessarily user-facing in `$PATH`).
- `sources : ['validate-icon.c']` ties build to the validator implementation.
- `dependencies : [ gdk_pixbuf_dep ]` requires GdkPixbuf at build/link time.

**Dependencies**
- Meson project options (`libexecdir`).
- A predeclared `gdk_pixbuf_dep` dependency from the parent build.

**Integration role**
- Registers this validator as an installed runtime component used by Flatpak-side workflows that need icon validation.

**Risks**
- If `gdk_pixbuf_dep` is missing/misconfigured, build fails.
- Installing only to `libexecdir` means callers must know exact helper location or invoke via wrapper logic.

**Study notes**
- This file is intentionally minimal; behavior and security model are entirely in `validate-icon.c`.

---

## `sources/desktop/flatpak/icon-validator/validate-icon.c`
**Purpose**
- Validates icon files (format, size bounds, square shape), then emits machine-readable metadata via `GKeyFile` format.
- Optionally re-executes itself inside a bubblewrap sandbox (`--sandbox`) before validation.

**Important symbols/configuration**
- `validate_icon(arg_width, arg_height, filename)`: core validation path.
- `allowed_formats = { "png", "jpeg", "svg" }`: whitelist.
- `ICON_VALIDATOR_GROUP = "Icon Validator"`: output keyfile group name.
- Output keys: `format`, `width` (currently no explicit `height` key).
- `opt_sandbox` + `entries[]`: CLI option handling.
- `flatpak_get_bwrap()`: uses env `FLATPAK_BWRAP`, else `HELPER` macro (defined elsewhere).
- `rerun_in_sandbox(...)`: constructs bubblewrap args and `execvpe()` into sandboxed self.
- `path_is_usrmerged(...)`: detects merged-usr directories for correct bind/symlink behavior.

**Dependencies**
- GLib/GIO-style utilities: `GOptionContext`, `GKeyFile`, memory auto-cleanup macros, env helpers, `g_stat`.
- GdkPixbuf: format sniffing and full image load.
- Linux-specific runtime assumptions: `/proc/self/exe`, `readlink`, `execvpe`, bubblewrap availability.
- External constant `HELPER` (not defined in this file).

**Integration role**
- Serves as a shared validator utility (canonical upstream in Flatpak; copied in `xdg-desktop-portal` per comment).
- Produces stable extensible stdout metadata for consumers like dynamic launcher portal logic.
- Sandboxed mode reduces trust surface when parsing untrusted icon files.

**Risks**
- Width/height parsing uses `g_ascii_strtoll` but does not validate full-string parse or overflow-to-`int` explicitly.
- Non-sandbox mode directly parses input files in current process.
- Sandbox exec uses `execvpe(..., NULL)` environment pointer; behavior depends on libc semantics and may be fragile across platforms.
- SVG handling uses generic max `4096x4096` sanity bound even though intrinsic sizing semantics differ from raster.
- Emits only width (not height) in output; consumers must assume square after validation.

**Study notes**
- Validation sequence: detect format/dimensions -> enforce format whitelist -> enforce max bounds -> fully decode image -> enforce square -> print keyfile.
- Sandbox mounts are intentionally minimal (`/usr`, needed libs/dirs, icon path, tmpfs/proc/dev) and network/ipc/pid are unshared.
- Logging includes full reconstructed command line (`g_info`) which is useful for debugging sandbox invocation.

