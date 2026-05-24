# Research: sources/multimedia/alsa-utils/alsactl/conf/alsa-card-wait@.service.in

Source group: `group-023218-742d8f2f32dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/alsactl/conf/90-alsa-restore.rules.in`

- **Purpose:** udev rule template that restores ALSA card state when `sound` control devices appear, with special handling for HDA+ACP combined hardware and optional daemon/non-daemon restore modes.
- **Important symbols/configuration:**
  - Match trigger: `ACTION=="add"`, `SUBSYSTEM=="sound"`, `KERNEL=="controlC*"`, `KERNELS!="card*"`, optional `@extratest@`.
  - Card index capture: `ENV{ALSA_CARD_NUMBER}="$attr{device/number}"`.
  - HDA analog marker file: writes `ALSA_CARD_HDA_ANALOG=<num>` into `/run/udev/alsa-hda-analog-card` when `snd_hda_intel` with capture node `pcmC<num>D0c`.
  - ACP detection gates: `acp3x/acp6x/acp63/acp-dmic-*` paths jump to `alsa_hda_analog`.
  - Restore command choice:
    - `restore` when `TEST!="@daemonswitch@"`
    - `nrestore` when `TEST=="@daemonswitch@"`
  - Deferred init: if `ALSA_CARD_STATE=="waiting"`, sets `SYSTEMD_WANTS=alsa-card-wait@<num>.service`.
- **Dependencies:**
  - udev rule engine and `RUN`/`IMPORT{program}` support.
  - `/bin/sh`, `/usr/bin/cat`, `@sbindir@/alsactl@args@`.
  - Runtime file in `/run/udev/`.
  - Systemd unit `alsa-card-wait@.service`.
- **Integration role:** bridge between kernel device discovery and ALSA state restoration; also links udev result (`ALSA_CARD_STATE`) to systemd follow-up for delayed-ready cards.
- **Risks/edge cases:**
  - Shared marker file `/run/udev/alsa-hda-analog-card` may be fragile with multiple qualifying cards/events.
  - Hardware-path `TEST==...` checks are highly platform-specific; mismatches skip combined-card override.
  - `IMPORT{program}`/shell execution and file writes add runtime failure points.
- **Study notes:** template placeholders (`@extratest@`, `@daemonswitch@`, `@sbindir@`, `@args@`) are build-time substitutions that determine behavior across distro/config variants.

## `sources/multimedia/alsa-utils/alsactl/conf/alsa-card-wait@.service.in`

- **Purpose:** one-shot systemd template service to complete ALSA restore for cards marked as `waiting`.
- **Important symbols/configuration:**
  - Unit instance `%I` (shown in description), command uses `%i`.
  - `Type=oneshot`, `RemainAfterExit=no`.
  - `ExecStart=@sbindir@/alsactl@args@ wrestore %i`.
- **Dependencies:**
  - Triggered via `SYSTEMD_WANTS` from udev rule.
  - Requires `alsactl` binary with `wrestore` support.
- **Integration role:** second-stage restore path for devices not ready during initial udev restore pass.
- **Risks/edge cases:**
  - If `wrestore` fails, waiting-state recovery may be incomplete.
  - Relies on correct card index propagation from udev environment.
- **Study notes:** this is narrowly scoped; behavior is almost entirely driven by udev-set state and `alsactl` semantics.

## `sources/multimedia/alsa-utils/alsactl/conf/alsa-restore.service.in`

- **Purpose:** classic boot/shutdown ALSA state management service (restore on start, store on stop) when daemon mode is disabled.
- **Important symbols/configuration:**
  - `ConditionPathExists=!@daemonswitch@` selects non-daemon scheme.
  - `ConditionPathExistsGlob=/dev/snd/control*` ensures sound control devices exist.
  - `ExecStart=-... alsactl restore`, `ExecStop=-... alsactl store` (`-` ignores command failure).
  - `Type=oneshot`, `RemainAfterExit=true`.
- **Dependencies:**
  - systemd service manager.
  - `/dev/snd/control*` device nodes.
  - `alsactl` executable.
- **Integration role:** lifecycle-level state persistence alternative to runtime daemon mode; complements udev-triggered per-card handling.
- **Risks/edge cases:**
  - Failure suppression (`-`) can mask restore/store problems.
  - Device glob condition may skip execution in unusual startup ordering.
- **Study notes:** mutually exclusive with `alsa-state.service` via `@daemonswitch@` presence logic.

## `sources/multimedia/alsa-utils/alsactl/conf/alsa-state.service.in`

- **Purpose:** daemon-based ALSA state manager service, enabled when daemon switch file exists.
- **Important symbols/configuration:**
  - `ConditionPathExists=@daemonswitch@` selects this scheme.
  - `ExecStart=-@sbindir@/alsactl -s -n 19 -c rdaemon`.
  - `ExecStop=-@sbindir@/alsactl -s kill save_and_quit`.
  - `Type=simple`.
- **Dependencies:**
  - systemd.
  - `alsactl` daemon-related subcommands/options.
  - switch file path substituted at build time.
- **Integration role:** long-running alternative to oneshot restore/store, intended to manage restore/store through daemon workflow.
- **Risks/edge cases:**
  - Start/stop errors are ignored due to `-`, reducing visibility.
  - Correct behavior depends on daemon control command compatibility (`kill save_and_quit`).
- **Study notes:** this file and `alsa-restore.service.in` implement the documented two-scheme model; only one should activate based on switch-file condition.

