# Research: `pacman-init.service` (multi-user target link)

## Source
- Manifest path: `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/multi-user.target.wants/pacman-init.service`
- Filesystem form: symlink to `../pacman-init.service`
- Unit file payload size (target): 363 bytes, ASCII text

## Purpose
This unit initializes and populates Pacman’s GnuPG keyring in the ArchISO releng environment so package signature verification works before downstream package-management tasks.

## Important Symbols / Config
- `[Unit] Description=Initializes Pacman keyring`
- `Requires=etc-pacman.d-gnupg.mount`: mount must exist for key storage path.
- `After=etc-pacman.d-gnupg.mount time-sync.target`: waits for mount and clock sync milestone.
- `BindsTo=etc-pacman.d-gnupg.mount`: service lifecycle tied to mount presence.
- `Before=archlinux-keyring-wkd-sync.service`: enforces ordering for subsequent keyring sync.
- `[Service] Type=oneshot`, `RemainAfterExit=yes`: run once and keep active state.
- `ExecStart=/usr/bin/pacman-key --init`
- `ExecStart=/usr/bin/pacman-key --populate`
- `[Install] WantedBy=multi-user.target`

## Dependencies
- Requires systemd mount unit `etc-pacman.d-gnupg.mount`.
- Uses `/usr/bin/pacman-key` and underlying GnuPG tooling.
- Timing dependency on `time-sync.target` to reduce trust/signature issues caused by invalid system time.
- Ordered relative to `archlinux-keyring-wkd-sync.service`.

## Integration Role
As an enabled `multi-user.target` wanted unit, this service prepares trust material during boot, providing a prerequisite for secure package operations in the live environment.

## Risks
- If mount unit fails, keyring init cannot proceed (`Requires` + `BindsTo`).
- If time is significantly wrong before/at execution, key validation workflows can still degrade despite `After=time-sync.target` (target reached does not guarantee strict NTP correctness).
- Repeated boots with persisted keyring state may hide transient init issues; diagnosing requires journal checks.

## Study Notes
- This path is an enablement symlink; canonical unit file sits at `etc/systemd/system/pacman-init.service`.
- The two-step `--init` then `--populate` sequence indicates first-boot trust bootstrap semantics rather than continuous key maintenance.
