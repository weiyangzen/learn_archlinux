# Research: sources/multimedia/pipewire/src/daemon/pipewire-pulse.conf.avail/20-upmix.conf.in

Source group: `group-025612-9b2eabe5369a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/daemon/pipewire-pulse.conf.avail/20-upmix.conf.in`

**Purpose**
- Optional PipeWire Pulse config fragment that enables and tunes channel upmixing behavior for streams.

**Important symbols / configuration**
- `stream.properties`: property map applied to streams.
- `channelmix.upmix = true`: turns on upmixing.
- `channelmix.upmix-method = psd`: selects upmix algorithm (`none`, `simple` noted as alternatives).
- `channelmix.lfe-cutoff = 150`: low-pass cutoff for LFE generation.
- `channelmix.fc-cutoff = 12000`: frequency cutoff related to center channel handling.
- `channelmix.rear-delay = 12.0`: rear-channel delay (likely ms-scale timing parameter).

**Dependencies**
- Consumed by PipeWire’s Pulse daemon config system (`pipewire-pulse.conf.avail` include-style fragments).
- Relies on channel mixer properties understood by PipeWire audio processing.

**Integration role**
- Acts as a packaged, installable preset users/admins can enable to alter multichannel virtualization/upmix defaults.

**Risks / caveats**
- Upmix can color stereo material; method choice and cutoff values may produce different imaging or bass behavior.
- Rear delay and cutoff tuning may not suit all speaker layouts/headphones.
- Misinterpretation of units (especially delay/cutoffs) can lead to undesirable audio output.

**Study notes**
- This file is small but high-impact: behavior is driven almost entirely by property keys and numeric tuning.
- Inline comment documents supported `upmix-method` alternatives directly in source.


## `sources/multimedia/pipewire/src/daemon/pipewire-pulse.conf.avail/meson.build`

**Purpose**
- Build/install logic for Pulse config fragments in `pipewire-pulse.conf.avail`, plus syntax validation during build tests.

**Important symbols / configuration**
- `conf_files = ['20-upmix.conf']`: declares managed config fragments.
- `configure_file(...)`:
  - `input : '@0@.in'.format(c)` → template input file.
  - `output : c` → generated config filename.
  - `configuration : conf_config` → allows token substitution from Meson config data.
  - `install_dir : pipewire_confdatadir / 'pipewire-pulse.conf.avail'` → final install location.
- `test('validate-json-pulse-@c@', spa_json_dump_exe, args : res)`:
  - Runs parser/validator tool on generated file per fragment.

**Dependencies**
- Meson build system primitives (`foreach`, `configure_file`, `test`).
- `conf_config` and `pipewire_confdatadir` provided by wider build configuration.
- `spa_json_dump_exe` test utility from SPA/PipeWire tooling.

**Integration role**
- Ensures `.in` templates become installed runtime config files.
- Adds CI/build-time guardrail by validating generated config syntax before shipping.

**Risks / caveats**
- If a new `.conf.in` is added but omitted from `conf_files`, it won’t be installed/validated.
- Validation name says “json”, but files are PipeWire/SPA-style config; incorrect assumptions about strict JSON could mislead edits.
- Failures here block build/test pipeline for config syntax issues.

**Study notes**
- Pattern is extensible: adding another fragment only requires appending to `conf_files`.
- The test is per-file, making regressions easy to localize.

