# Research: sources/arch-packaging/archinstall/README.md

## Purpose
Main project overview and operator guide covering installation modes, config-driven runs, testing workflows, profile options, troubleshooting, and mission scope.

## Important symbols/config
- Entry usage: `archinstall` guided script default, optional `--script`, `--config`, `--creds`, `--creds-decryption-key`.
- Credential handling note: hashes user passwords (`yescrypt`), optional encrypted credentials file, env var `ARCHINSTALL_CREDS_DECRYPTION_KEY`.
- Test guidance includes live ISO upgrade flow, local loop-device install tests, and QEMU boot commands.
- Community/support channels: Discord, Matrix, IRC, docs, GitHub issues.
- States strategic direction: library-first architecture with guided installer built atop it.

## Dependencies
- Operationally depends on Arch tooling (`pacman`, `archlinux-keyring`, qemu/edk2 paths for VM tests).
- References scripts/examples/docs in repo for automation usage.

## Integration role
Acts as onboarding and operations manual for end users, contributors, and testers; links policy docs and practical execution paths.

## Risks
- Command examples can age (package names/versions/ISO dates/UEFI paths).
- Includes external links and historical recommendations that may diverge from current code behavior.

## Study notes
README balances end-user guided install usage with developer-centric scripting/testing patterns; it is a key coordination artifact.
