# Research: sources/arch-packaging/archinstall/archinstall/applications/audio.py

## Purpose
Implements audio stack selection during installation, including package selection for PipeWire or PulseAudio and optional firmware package injection based on detected hardware requirements.

## Important Symbols / Config
- `AudioApp.pulseaudio_packages`: returns `['pulseaudio']`.
- `AudioApp.pipewire_packages`: returns PipeWire ecosystem packages (`pipewire`, ALSA/JACK/Pulse bridges, `wireplumber`, etc.).
- `AudioApp._enable_pipewire(install_session, users)`: for each user, creates `~/.config/systemd/user/default.target.wants`, fixes ownership via chroot `chown -R`, and symlinks `pipewire-pulse.service` and `pipewire-pulse.socket`.
- `AudioApp.install(install_session, audio_config, users)`: dispatches by `audio_config.audio` enum (`NO_AUDIO`, `PIPEWIRE`, `PULSEAUDIO`), and conditionally adds `sof-firmware` / `alsa-firmware` via `SysInfo` checks.

## Dependencies
- `archinstall.lib.hardware.SysInfo` for firmware decisions.
- `archinstall.lib.models.application.Audio` and `AudioConfiguration` for selection.
- `archinstall.lib.models.users.User` for per-user setup.
- `Installer` API methods: `add_additional_packages`, `arch_chroot`.
- `archinstall.lib.log.debug` for trace logging.

## Integration Role
Acts as an application-level installer module invoked by higher-level install orchestration when audio configuration is present. It bridges abstract config (`AudioConfiguration`) to concrete package/service setup in target root.

## Risks / Caveats
- `chown -R /home/<user>` is broad and can be expensive or unexpectedly rewrite ownership if home content was pre-staged.
- `_enable_pipewire` no-ops when `users is None`; system may have PipeWire packages installed without user-level links if caller omits users.
- Uses shell command strings in chroot; usernames with unusual characters could be fragile if upstream validation is weak.
- No explicit default/`case _` branch in `match`; relies on enum exhaustiveness.

## Study Notes
- This module mixes package-layer and user-session service-layer concerns, unlike simpler app modules in this folder.
- PipeWire enablement is done via symlink creation rather than `systemctl --user enable`, likely to avoid runtime user session assumptions during install.
