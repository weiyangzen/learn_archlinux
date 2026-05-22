# Group Research Trace: group-000020-3cd4e2ad4b2e

## Scope
Reviewed authentication-layer files under `archinstall/lib/authentication` for installer UI capture and runtime U2F application behavior.

## Group Summary
- The group contains one structural package file and two functional modules.
- `authentication_menu.py` collects auth selections from TUI, including optional U2F mode and passwordless sudo toggle.
- `authentication_handler.py` applies selected U2F settings into target install through package installation, user key enrollment, and PAM edits.
- The flow is: menu/model capture -> handler execution during installation.

## Key Cross-File Integration Notes
- `AuthenticationConfiguration` is the shared contract between menu and handler.
- U2F login methods map from enum display selection in UI to concrete PAM rule strictness (`sufficient` vs `required`).
- Device presence is validated in UI; handler assumes provided config is actionable.

## Risks Observed Across Group
- Backend command handling relies on a private worker trace field for PIN prompt detection.
- PAM editing is line-based and coarse; manual custom PAM lines containing `pam_u2f.so` are removed.
- Some UX/control-flow ambiguity for skip behavior in passwordless sudo confirmation.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/authentication/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/authentication/authentication_handler.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/authentication/authentication_menu.py_research.md`
