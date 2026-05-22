# Research: sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/utils.py

## Purpose
Provides shared seat-access selection utilities for Wayland-oriented desktop/window-manager profiles.

## Important symbols/config
- `SeatAccess(Enum)` with values:
- `seatd`
- `polkit`
- `select_seat_access(profile_name: str, default: str | None) -> SeatAccess`:
- Builds translated header explaining seat access.
- Creates `MenuItem` list from enum values.
- Uses `MenuItemGroup(..., sort_items=True)` and applies default.
- Runs async `Selection` with `allow_skip=False`.
- Returns chosen `SeatAccess` or raises `ValueError` on unexpected result type.

## Dependencies
- TUI/menu primitives: `Selection`, `MenuItem`, `MenuItemGroup`, `ResultType`.
- Translation helper `tr`.
- Python `Enum`.

## Integration role
- Shared helper consumed by `hyprland.py`, `labwc.py`, `niri.py`, `sway.py`.
- Standardizes UX and return contract for seat backend configuration.

## Risks
- Hard failure (`ValueError`) if menu result type is not selection; no local recovery.
- `default` is stringly-typed, so mismatches can silently miss intended default preselection.

## Study notes
- Key abstraction point; changes here fan out to multiple profile flows.
