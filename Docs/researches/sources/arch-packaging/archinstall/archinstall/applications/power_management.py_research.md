# Research: sources/arch-packaging/archinstall/archinstall/applications/power_management.py

## Purpose
Configures power management daemon selection during install, choosing between `power-profiles-daemon` and `tuned` stack.

## Important Symbols / Config
- `PowerManagementApp.ppd_packages`: `['power-profiles-daemon']`.
- `PowerManagementApp.tuned_packages`: `['tuned', 'tuned-ppd']`.
- `PowerManagementApp.ppd_services`: `['power-profiles-daemon.service']`.
- `PowerManagementApp.tuned_services`: `['tuned.service']`.
- `PowerManagementApp.install(install_session, power_management_config)`:
  - `PowerManagement.POWER_PROFILES_DAEMON`: install/enable PPD.
  - `PowerManagement.TUNED`: install/enable tuned.

## Dependencies
- `archinstall.lib.models.application.PowerManagement`, `PowerManagementConfiguration`.
- `Installer` API for package addition and service enablement.
- `debug` logging.

## Integration Role
Represents a policy switch in install-time service composition for laptop/desktop power behavior.

## Risks / Caveats
- Module does not resolve potential conflicts with other tuning stacks beyond selected choice.
- No explicit handling for unknown enum values.

## Study Notes
- `tuned-ppd` inclusion suggests compatibility/interoperability with PPD-oriented workflows when tuned is selected.
