# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/hyprland.py

## Purpose
Defines `HyprlandProfile`, a Wayland desktop profile that includes seat-access choice as interactive custom setting.

## Important symbols/config
- `HyprlandProfile(Profile)` with:
- Name: `Hyprland`
- `ProfileType.DesktopEnv`
- `display_server=DisplayServerType.Wayland`
- `support_gfx_driver=True`
- Initializes `custom_settings = {CustomSetting.SeatAccess: None}`.
- `packages`: includes `hyprland`, `dunst`, `kitty`, `uwsm`, `dolphin`, `wofi`, `xdg-desktop-portal-hyprland`, `qt5-wayland`, `qt6-wayland`, `polkit-kde-agent`, `grim`, `slurp`.
- `default_greeter_type`: `GreeterType.Sddm`.
- `services`: returns selected seat access backend (`seatd`/`polkit`) when set.
- `do_on_select`: async call to `select_seat_access(...)` and persists chosen value.

## Dependencies
- Uses `select_seat_access` helper from sibling `utils.py`.
- Uses `CustomSetting`, profile enums/base from profile framework.

## Integration role
- Integrates TUI-driven seat backend selection into profile selection lifecycle.
- Couples selected seat backend to enabled services and potentially package strategy.

## Risks
- Seat-access selection is mandatory (`allow_skip=False` in helper); failures block selection flow.
- `services` expects valid stored string value; malformed state could lead to wrong service enablement.

## Study notes
- Similar custom-setting pattern appears in `sway.py`, `niri.py`, and `labwc.py`.
