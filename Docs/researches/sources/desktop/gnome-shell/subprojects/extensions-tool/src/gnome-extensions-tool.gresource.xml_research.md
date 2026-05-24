# Research: sources/desktop/gnome-shell/subprojects/extensions-tool/src/gnome-extensions-tool.gresource.xml

Source group: `group-010338-941f8c9ea23f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-create.c`
- Purpose: Implements `gnome-extensions create`, scaffolding a new extension directory under `~/.local/share/gnome-shell/extensions/<uuid>`.
- Important symbols/configuration: `TEMPLATES_PATH`, `TEMPLATE_KEY`, `get_shell_version()`, `create_metadata()`, `create_settings_schema()`, `copy_extension_template()`, `prompt_metadata()`, `handle_create()` with options like `--uuid`, `--name`, `--description`, `--template`, `--prefs`, `--interactive`.
- Dependencies: GLib/GIO (`GFile`, `GOptionContext`, resource APIs), `GDesktopAppInfo`, UNIX stdin streams, helper APIs from `common.h` (`get_shell_proxy`, help/option helpers).
- Integration role: Bridges embedded template resources and filesystem output; also queries GNOME Shell over D-Bus for shell major version to seed `metadata.json`.
- Risks: JSON escaping only handles `"` and `\` (control chars/newlines in user input may produce invalid JSON); no strict UUID format validation; relies on available Shell proxy for version lookup.
- Study notes: Template discovery is resource-driven (`.desktop` files define template metadata); interactive template matching supports numeric choice and case-insensitive substring match (`strcasestr`).

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-disable.c`
- Purpose: Implements `gnome-extensions disable <uuid>`.
- Important symbols/configuration: `disable_extension_dbus()`, `disable_extension_gsettings()`, fallback strategy in `disable_extension()`.
- Dependencies: D-Bus proxy to `org.gnome.Shell.Extensions`; GSettings keys `enabled-extensions` and `disabled-extensions`.
- Integration role: Prefers live Shell API call (`DisableExtension`) and falls back to direct settings mutation when D-Bus is unavailable.
- Risks: Fallback only touches settings state, so behavior may differ from full Shell-side disable semantics.
- Study notes: CLI enforces exactly one UUID and returns `2` for operational failure.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-enable.c`
- Purpose: Implements `gnome-extensions enable <uuid>`.
- Important symbols/configuration: `enable_extension_dbus()`, `enable_extension_gsettings()`, same single-UUID argument handling pattern.
- Dependencies: Same D-Bus + GSettings stack as disable; uses `EnableExtension` RPC.
- Integration role: Symmetric counterpart to disable; updates both enabled and disabled lists in fallback path.
- Risks: Same fallback divergence risk from true Shell activation lifecycle.
- Study notes: Error message explicitly reports missing extension when D-Bus returns `false`.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-info.c`
- Purpose: Implements `gnome-extensions info <uuid>` (and supports `show` via `main.c` alias).
- Important symbols/configuration: `show_extension_info()`, `GetExtensionInfo` D-Bus method, `print_extension_info(info, DISPLAY_DETAILED)`.
- Dependencies: Shell D-Bus interface; shared rendering utility in `main.c/common.h`.
- Integration role: Read-only inspector for extension metadata/state from GNOME Shell.
- Risks: Hard dependency on running Shell D-Bus endpoint (no fallback path).
- Study notes: Validates existence by checking returned dict contains `"uuid"` key.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-install.c`
- Purpose: Implements `gnome-extensions install <bundle.zip>` by extracting and deploying an extension bundle.
- Important symbols/configuration: `install_extension()`, archive extraction with `AutoarExtractor`, `load_metadata()`, optional `--force`, `--print-uuid`, schema compile step via `glib-compile-schemas --strict`.
- Dependencies: `gnome-autoar`, `json-glib`, GLib/GIO subprocess and filesystem APIs, `file_delete_recursively()` helper.
- Integration role: Moves unpacked extension into user extensions dir and prepares runtime schemas.
- Risks: Assumes `metadata.json` has valid `"uuid"`; external tool dependency (`glib-compile-schemas`) can fail post-install; extraction destination collision logic appends ` (n)` names.
- Study notes: Cleans temporary extraction directory on failure; returns `2` for install-time errors.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-list.c`
- Purpose: Implements `gnome-extensions list` with filters and optional detailed output.
- Important symbols/configuration: `ListFilterFlags`, `list_extensions()`, filters for user/system, enabled/disabled, active/inactive, prefs, updates; `--details`.
- Dependencies: Shell `ListExtensions` D-Bus response (`a{sa{sv}}`-style map), shared enums/constants (`TYPE_USER`, `STATE_ACTIVE`).
- Integration role: Primary inventory/reporting command over current Shell-known extensions.
- Risks: Uses numeric `double` fields for `type/state`; depends on shell-side schema consistency; no offline fallback.
- Study notes: Default behavior includes both sides of each filter pair unless explicitly narrowed.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-pack.c`
- Purpose: Implements `gnome-extensions pack`, producing `<uuid>.shell-extension.zip` from source tree.
- Important symbols/configuration: `ExtensionPack` struct, `extension_pack_add_source()`, required files check (`extension.js`, `metadata.json`), optional schemas/locales pipeline, `extension_pack_compress()`.
- Dependencies: `gnome-autoar` (compression), `json-glib` (metadata), `msgfmt` subprocess for `.po` -> `.mo`, GLib/GIO filesystem APIs.
- Integration role: Build/distribution path for extension bundles consumed by install/upload workflows.
- Risks: In `extension_pack_compress()`, `g_signal_connect(..., err)` passes a NULL `GError*` value instead of `&err`, so compressor error callback may dereference invalid data; external `msgfmt` requirement may break locale packaging on missing toolchains.
- Study notes: Auto-detects `schemas/*.gschema.xml` and default `po/` directory; supports extra files and forced overwrite.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-prefs.c`
- Purpose: Implements `gnome-extensions prefs <uuid>` to open extension preferences UI.
- Important symbols/configuration: `launch_extension_prefs()`, checks `hasPrefs` property, invokes `OpenExtensionPrefs`.
- Dependencies: Shell D-Bus API; shared `get_extension_property()`.
- Integration role: Thin launcher integrating CLI with Shell’s preferences opening flow.
- Risks: Fully dependent on Shell D-Bus availability and correctness of `hasPrefs`.
- Study notes: Strips remote D-Bus error prefix before user-facing error output.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-reset.c`
- Purpose: Implements `gnome-extensions reset <uuid>` by removing UUID from enabled/disabled lists.
- Important symbols/configuration: `reset_extension()` uses `settings_list_remove()` on both keys.
- Dependencies: GSettings schema `org.gnome.shell`; shared settings helpers.
- Integration role: Local state cleanup command when user wants neutral extension enablement state.
- Risks: No D-Bus path; only settings-level reset.
- Study notes: File header includes a malformed comment fragment (`g_option_context_add_group...`) likely an accidental edit artifact, but functional code below is straightforward.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-uninstall.c`
- Purpose: Implements `gnome-extensions uninstall <uuid>`.
- Important symbols/configuration: `uninstall_extension()`, type gate against `TYPE_SYSTEM`, `UninstallExtension` D-Bus call.
- Dependencies: Shell D-Bus; shared property accessor for `type`.
- Integration role: Removal workflow delegated to Shell service (not raw filesystem delete in this command).
- Risks: Missing null-check for `response` after `g_dbus_proxy_call_sync()` before `g_variant_get()` can crash on call failure.
- Study notes: Explicitly blocks uninstall of system extensions with user-facing error.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/command-upload.c`
- Purpose: Implements authenticated upload of extension zip files to extensions.gnome.org API.
- Important symbols/configuration: `EGO_URL_BASE`, token cache helpers, `ensure_credentials()` (interactive prompt with terminal echo suppression), `session_get_login_token()`, `session_upload_file()`, `--accept-tos` hard gate.
- Dependencies: `libsoup` HTTP client, `json-glib`, GIO file/stream APIs, POSIX `termios`.
- Integration role: Release/deployment command for publishing extension versions upstream.
- Risks: Credential handling allows CLI `--password` (visible via process list/shell history); token cache file creation mode relies on defaults (no explicit restrictive chmod); upload continues per-file and may yield partial success.
- Study notes: Supports `--password-file` including stdin (`-`); cached token includes expiry validation before reuse.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/commands.h`
- Purpose: Declares command entrypoints (`handle_*`) for dispatch from `main.c`.
- Important symbols/configuration: One function per subcommand, consistent signature `(int argc, char *argv[], gboolean do_help)`.
- Dependencies: GLib base types.
- Integration role: Command routing contract between dispatcher and command implementation units.
- Risks: Header must stay synchronized with compiled command source list.
- Study notes: Includes newer `handle_upload()` in API surface.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/common.h`
- Purpose: Shared enums and helper function declarations used across command modules.
- Important symbols/configuration: `ExtensionType`, `ExtensionState`, `DisplayFormat`, helpers for D-Bus, GSettings list mutation, info printing, recursive delete, option group/help.
- Dependencies: GIO types and GLib conventions.
- Integration role: Central interface for cross-command behavior and shared Shell/GSettings abstractions.
- Risks: Enum numeric values must match Shell protocol expectations (`type/state` are compared numerically in list/uninstall flows).
- Study notes: Keeps command files small by centralizing repetitive utilities.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/gnome-extensions-tool.gresource.xml`
- Purpose: Declares embedded runtime resources (extension templates and template metadata).
- Important symbols/configuration: Prefix `/org/gnome/extensions-tool`; includes `.desktop` descriptors and template file trees (`plain`, `indicator`, `quick-settings`, plus `prefs.js`).
- Dependencies: GLib resource compiler pipeline.
- Integration role: Backing store for `command-create.c` template discovery/copying without external template files at runtime.
- Risks: Resource list must remain aligned with template code expecting specific paths/names.
- Study notes: `00-plain.desktop` naming suggests ordering control in template listing.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/main.c`
- Purpose: Program entrypoint, command dispatch, shared helper implementations.
- Important symbols/configuration: `main()`, `usage()`, `handle_version()`, `get_option_group()` with global `--quiet`; shared helpers `get_shell_proxy()`, `get_shell_settings()`, `get_extension_property()`, settings list mutators, recursive delete, extension info printer.
- Dependencies: GLib/GIO, gettext/i18n, locale APIs.
- Integration role: Binds CLI UX, shared plumbing, and all command handlers into one executable.
- Risks: Some helpers print errors directly, so command-level error policy is partly centralized; recursive delete has no guardrails beyond passed path.
- Study notes: Supports `help`, `--help`, `--version`, and alias `show -> info`; command table includes `upload`.

### `sources/desktop/gnome-shell/subprojects/extensions-tool/src/meson.build`
- Purpose: Build definition for `gnome-extensions` executable and generated resources/config.
- Important symbols/configuration: `config.h` generation (`GETTEXT_PACKAGE`, `VERSION`, `LOCALEDIR`, `HAVE_BIND_TEXTDOMAIN_CODESET`), source list, `subdir('templates')`, `gnome.compile_resources(...)`, executable dependencies.
- Dependencies: Meson + GNOME build modules; link deps `gio`, `gio-unix`, `autoar`, `json-glib`, `libsoup`.
- Integration role: Ensures templates are compiled into binary resources and all command modules are built into a single CLI tool.
- Risks: Missing dependency packages/tooling will fail build; source list/manual resource declarations require maintenance when adding commands/templates.
- Study notes: Resource compile uses both source dir and build dir, enabling generated template artifacts from `subdir('templates')`.

