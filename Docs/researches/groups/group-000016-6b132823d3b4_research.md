# Group Research Trace: group-000016-6b132823d3b4

## Scope summary
This group covers 22 modules under `archinstall/default_profiles/desktops`, mostly declarative desktop/window-manager profile definitions plus one shared utility module.

## Cross-file findings
- Common pattern: each profile subclasses `Profile` and overrides `packages`; many also override `default_greeter_type`.
- Wayland adaptive profiles (`hyprland`, `labwc`, `niri`, `sway`) share seat-access selection pattern via `desktops/utils.py`.
- `plasma.py` is the most complex profile, combining localized TUI selection and package metadata previews.
- `awesome.py` and `bspwm.py` uniquely perform filesystem/chroot provisioning actions beyond package declarations.
- `__init__.py` is an empty namespace marker.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/awesome.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/bspwm.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/budgie.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/cinnamon.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/cosmic.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/deepin.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/enlightenment.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/gnome.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/hyprland.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/i3.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/labwc.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/lxqt.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/mate.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/niri.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/plasma.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/qtile.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/river.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/sway.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/utils.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/xfce4.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/default_profiles/desktops/xmonad.py_research.md`
