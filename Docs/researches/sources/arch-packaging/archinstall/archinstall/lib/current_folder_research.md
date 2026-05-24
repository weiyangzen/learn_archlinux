# Folder Research: sources/arch-packaging/archinstall/archinstall/lib

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 17
- Recursive files: 87
- Direct child folders: 15

## Direct Child Folders

- `sources/arch-packaging/archinstall/archinstall/lib/applications`
- `sources/arch-packaging/archinstall/archinstall/lib/authentication`
- `sources/arch-packaging/archinstall/archinstall/lib/bootloader`
- `sources/arch-packaging/archinstall/archinstall/lib/disk`
- `sources/arch-packaging/archinstall/archinstall/lib/general`
- `sources/arch-packaging/archinstall/archinstall/lib/locale`
- `sources/arch-packaging/archinstall/archinstall/lib/menu`
- `sources/arch-packaging/archinstall/archinstall/lib/mirror`
- `sources/arch-packaging/archinstall/archinstall/lib/models`
- `sources/arch-packaging/archinstall/archinstall/lib/network`
- `sources/arch-packaging/archinstall/archinstall/lib/packages`
- `sources/arch-packaging/archinstall/archinstall/lib/pacman`
- `sources/arch-packaging/archinstall/archinstall/lib/profile`
- `sources/arch-packaging/archinstall/archinstall/lib/user`
- `sources/arch-packaging/archinstall/archinstall/lib/utils`

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/__init__.py`

- Status: `OK`
- - Purpose: Empty package marker for `archinstall.lib`. It defines no runtime logic, imports, or constants.
- - Important symbols/config: None.

### `sources/arch-packaging/archinstall/archinstall/lib/args.py`

- Status: `OK`
- - Purpose: CLI and config ingestion layer. Defines command-line arguments, loads JSON config/credentials (file or URL), decrypts credentials when needed, and normalizes everything into typed `ArchConfig` and `Argument...
- - Important symbols/config: `Arguments` (pydantic dataclass), `ArchConfigType` enum, `ArchConfig` dataclass (`safe_config`, `unsafe_config`, `from_config`), `ArchConfigHandler` (`_define_arguments`, `_parse_args`, `_p...

### `sources/arch-packaging/archinstall/archinstall/lib/boot.py`

- Status: `OK`
- - Purpose: Context manager for temporary booting the target root filesystem using `systemd-nspawn`, then running commands inside that booted environment.
- - Important symbols/config: `Boot` class with singleton-like `_active_boot`, lifecycle methods `__enter__`/`__exit__`, readiness detection via `b' login:'`, wrappers `SysCommand()` and `SysCommandWorker()` that proxy...

### `sources/arch-packaging/archinstall/archinstall/lib/command.py`

- Status: `OK`
- - Purpose: Process execution abstraction for interactive and non-interactive system commands with logging, tracing, and error normalization.
- - Important symbols/config: `SysCommandWorker` (pty-backed, epoll polling, buffered output, `write`, `poll`, `__contains__`), `SysCommand` (high-level blocking wrapper), `run()` (subprocess helper), `locate_binary()`,...

### `sources/arch-packaging/archinstall/archinstall/lib/configuration.py`

- Status: `OK`
- - Purpose: Serializes selected install configuration for preview, confirmation, and persistence (`user_configuration.json` and `user_credentials.json`).
- - Important symbols/config: `ConfigurationOutput` (`user_config_to_json`, `user_credentials_to_json`, `as_summary`, `save*` methods), async `save_config()` flow (selection UI, destination prompt, optional credentials...

### `sources/arch-packaging/archinstall/archinstall/lib/crypt.py`

- Status: `OK`
- - Purpose: Password hashing and credential-file encryption/decryption utilities.
- - Important symbols/config: `crypt_yescrypt()` (uses `libcrypt` and `YESCRYPT_COST_FACTOR` from `/etc/login.defs`), `_get_fernet()` (Argon2id KDF), `encrypt()`/`decrypt()` format `$argon2id$<salt>$<token>`.

### `sources/arch-packaging/archinstall/archinstall/lib/exceptions.py`

- Status: `OK`
- - Purpose: Central exception taxonomy for installer/runtime failure classes.
- - Important symbols/config: `RequirementError`, `DiskError`, `UnknownFilesystemFormat`, `SysCallError` (captures `message`, `exit_code`, `worker_log`), `HardwareIncompatibilityError`, `ServiceException`, `PackageError...

### `sources/arch-packaging/archinstall/archinstall/lib/global_menu.py`

- Status: `OK`
- - Purpose: Main guided-install TUI orchestration menu. Builds option set, connects each option to selection handlers, validates readiness, and generates install preview.
- - Important symbols/config: `GlobalMenu(AbstractMenu)` with `_get_menu_options()`, `_missing_configs()`, `_validate_bootloader()`, preview methods (`_prev_*`), action methods (`_select_*`, `_mirror_configuration`, `_s...

### `sources/arch-packaging/archinstall/archinstall/lib/hardware.py`

- Status: `OK`
- - Purpose: Hardware/environment introspection for installer decisions (UEFI, CPU vendor, GPU family, VM detection, memory, battery, network types).
- - Important symbols/config: `CpuVendor`, `GfxPackage`, `GfxDriver` enums; cached `_SysInfo` collectors (`cpu_info`, `mem_info`, `loaded_modules`, `graphics_devices`); static facade `SysInfo`.

### `sources/arch-packaging/archinstall/archinstall/lib/installer.py`

- Status: `OK`
- - Purpose: Primary installation execution engine. Handles mount/import flow, base package bootstrap, locale/network/service setup, encryption hooks, user management, initramfs, UKI, and bootloader installation.
- - Important symbols/config: `Installer` class and major methods: `mount_ordered_layout`, `minimal_installation`, `mkinitcpio`, `set_mirrors`, `genfstab`, `add_bootloader` (Systemd/Grub/Limine/Efistub/Refind), `create_...

### `sources/arch-packaging/archinstall/archinstall/lib/linux_path.py`

- Status: `OK`
- - Purpose: Small `Path` extension focused on Linux filesystem-root-relative operations and executable-bit toggling.
- - Important symbols/config: `LPath(Path)` methods `fs_root()`, `relative_to_root()`, `add_exec()`, `remove_exec()`.

### `sources/arch-packaging/archinstall/archinstall/lib/log.py`

- Status: `OK`
- - Purpose: Logging framework for terminal output, persistent install log files, optional journald forwarding, and log-sharing upload support.
- - Important symbols/config: `Logger` (`path`, `directory`, `log`, `get_content`), global `logger`, level helpers (`info`, `debug`, `warn`, `error`), ANSI styling (`Font`, `_stylize_output`), `share_install_log()`.

### `sources/arch-packaging/archinstall/archinstall/lib/networking.py`

- Status: `OK`
- - Purpose: Networking utilities for interface enumeration, keyring update, URL fetches, ICMP ping, and timeout-controlled download measurement.
- - Important symbols/config: `DownloadTimer` context manager (SIGALRM timeout), `list_interfaces`, `enrich_iface_types`, `update_keyring`, `fetch_data_from_url`, ICMP helpers (`calc_checksum`, `build_icmp`, `ping`).

### `sources/arch-packaging/archinstall/archinstall/lib/pathnames.py`

- Status: `OK`
- - Purpose: Central constant paths for pacman/mirror configuration and ArchISO mount context.
- - Important symbols/config: `ARCHISO_MOUNTPOINT`, `MIRRORLIST`, `PACMAN_CONF`.

### `sources/arch-packaging/archinstall/archinstall/lib/plugins.py`

- Status: `OK`
- - Purpose: Plugin discovery/loading and runtime registry for extending installer behavior.
- - Important symbols/config: global `plugins` dict; entry-point auto-loading via `metadata.entry_points().select(group='archinstall.plugin')`; decorator hook `plugin()`; dynamic loaders `_localize_path`, `_import_via_p...

### `sources/arch-packaging/archinstall/archinstall/lib/translationhandler.py`

- Status: `OK`
- - Purpose: Internationalization manager for language discovery, translation activation, translation coverage metadata, and console-font handling in ISO runtime.
- - Important symbols/config: `Language` dataclass, `TranslationHandler` (`activate`, `apply_console_font`, `save_console_font`, `restore_console_font`, language lookup helpers), deferred translation mechanism `tr()` vi...

### `sources/arch-packaging/archinstall/archinstall/lib/version.py`

- Status: `OK`
- - Purpose: Resolve installed `archinstall` package version string.
- - Important symbols/config: `get_version()` using `importlib.metadata.version('archinstall')` with broad exception fallback to `'Archinstall version not found'`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
