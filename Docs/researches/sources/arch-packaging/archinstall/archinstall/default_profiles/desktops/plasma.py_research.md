# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/plasma.py

## Purpose
Defines KDE Plasma profile logic with flavor selection (`plasma-meta`, `plasma`, `plasma-desktop`) through interactive TUI flow.

## Important symbols/config
- `PlasmaFlavor(StrEnum)`:
- Values: `Meta`, `Plasma`, `Desktop`.
- `show()`: labels recommended option.
- `package_details()`: builds translated preview text with type/description and dependency/group details.
- Uses `available_package(...)` and `package_group_info(...)` for metadata introspection.
- `packages()`: maps flavor to install targets.
- `PlasmaProfile(Profile)`:
- Name: `KDE Plasma`
- `ProfileType.DesktopEnv`
- `display_server=DisplayServerType.Wayland`
- `support_gfx_driver=True`
- `packages` property reads `CustomSetting.PlasmaFlavor`, defaults to `plasma-meta`.
- `default_greeter_type`: `GreeterType.PlasmaLoginManager`.
- `_select_flavor()`: async menu construction with right-side previews.
- `do_on_select()` invokes flavor selection.

## Dependencies
- Profile framework: `CustomSetting`, display/greeter/profile types.
- TUI/menu stack: `Selection`, `MenuItem`, `MenuItemGroup`, `ResultType`.
- Packaging metadata APIs: `available_package`, `package_group_info`.
- Translation helper: `tr`.

## Integration role
- Most feature-rich desktop profile in this set; binds package metadata, localization, and interactive menu UX.
- Persists flavor choice in custom settings used later by package resolution.

## Risks
- Depends on runtime package metadata availability; missing info degrades preview detail.
- Divergent metadata handling (`package_group_info` vs `available_package`) can produce inconsistent detail semantics.
- Custom-setting value must remain in sync with `PlasmaFlavor` enum strings.

## Study notes
- Good reference implementation for advanced profile selection UX patterns.
- Default-to-recommended behavior is explicit and robust when setting is absent.
