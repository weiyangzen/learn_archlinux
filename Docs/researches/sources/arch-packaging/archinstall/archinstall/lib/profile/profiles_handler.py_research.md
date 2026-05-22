# Research: sources/arch-packaging/archinstall/archinstall/lib/profile/profiles_handler.py

## Purpose
Implements profile lifecycle management via `ProfileHandler`: discovery/import, serialization/deserialization, selection reset behavior, and installation-time application of profile, greeter, and GPU driver choices.

## Important Symbols / Config
- `ProfileSerialization(TypedDict)`: schema for persisted profile config (`main`, `details`, `custom_settings`, `path`).
- `class ProfileHandler` key fields:
  - `_profiles`: lazily cached profile list
  - `_url_path`: remembers source path/URL used for custom profile import
- Serialization APIs:
  - `to_json(profile)`
  - `parse_profile_config(profile_config)`
- Query APIs:
  - `get_profile_by_name`, `get_top_level_profiles`, `get_server_profiles`, `get_desktop_profiles`, `get_custom_profiles`
- Install-time APIs:
  - `install_greeter(install_session, greeter)`
  - `install_gfx_driver(install_session, driver)`
  - `install_profile_config(install_session, profile_config)`
- Import/discovery internals:
  - `_import_profile_from_url`
  - `_process_profile_file`
  - `_load_profile_class`
  - `_find_available_profiles`
  - `_verify_unique_profile_names`
  - `_is_legacy`
- Reset API:
  - `reset_top_level_profiles(exclude=[])`
- Singleton export:
  - `profile_handler = ProfileHandler()`

## Dependencies
- Core libs: `importlib.util`, `inspect`, `sys`, `pathlib.Path`, `tempfile.NamedTemporaryFile`, `collections.Counter`.
- Domain types: `Profile`, `GreeterType`, `CustomSetting`, `ProfileConfiguration`, `GfxDriver`, `GfxPackage`.
- System integration: `fetch_data_from_url`, installer interface (`TYPE_CHECKING`), logging (`debug/info/error`), i18n `tr`.

## Integration Role
- Central registry and mutator for available profiles, including custom profile modules loaded from local path or URL.
- Acts as bridge from UI-selected profile config to package/service operations on installer session.
- Enforces uniqueness of profile names globally to prevent ambiguous selection behavior.

## Risks
- Security surface: `_import_profile_from_url` and `_process_profile_file` execute Python code from file/URL via module loading; trust boundary depends on input source control.
- Failure mode: duplicate profile names trigger `sys.exit(1)`, hard-stopping process instead of recoverable error propagation.
- Legacy detection is heuristic (`'__packages__'` substring scan) and may misclassify unusual files.
- `NamedTemporaryFile(delete=False)` path is not cleaned up here; temporary artifact lifecycle is external.
- `parse_profile_config` backward-compatibility alias (`Kde` -> `KDE Plasma`) is embedded and may require future cleanup tracking.

## Study Notes
- Nvidia open-kernel optimization: converts `nvidia-open-dkms` to `nvidia-open` and removes `dkms` when only mainline kernels are selected; otherwise adds kernel headers for DKMS path.
- Greeter installer includes post-edit of `/etc/lightdm/lightdm.conf` for `LightdmSlick` only.
- Profile cache is lazy-loaded once and then mutated in-memory by add/remove custom profile operations.
