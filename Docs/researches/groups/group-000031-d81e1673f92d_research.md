# Group Research Trace: group-000031-d81e1673f92d

## Scope Summary
Reviewed all manifest files for `archinstall.lib.profile` selection/handling flow.

- `__init__.py`: empty package marker.
- `profile_menu.py`: async TUI workflow for profile, graphics driver, and greeter choices with dependency toggling and preview rendering.
- `profiles_handler.py`: profile registry, dynamic profile import, serialization, and installation application logic.

## Cross-File Integration Notes
- `profile_menu.py` calls into singleton `profile_handler` (from `profiles_handler.py`) to obtain top-level profiles and reset profile state transitions.
- `ProfileConfiguration` selected in menu is consumed by `ProfileHandler.install_profile_config()` to perform package/service operations during install.
- Safety checks are split: menu layer prompts for Sway + proprietary Nvidia; handler layer applies final package mapping and greeter service setup.

## Key Risks Across Group
- Dynamic execution of profile Python modules from URL/local path in `profiles_handler.py` is a primary trust boundary.
- Hard process exit on duplicate profile names can terminate larger workflows abruptly.
- Minor capability-gating mismatch risk in menu greeter enablement condition.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/profile/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/profile/profile_menu.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/profile/profiles_handler.py_research.md`
