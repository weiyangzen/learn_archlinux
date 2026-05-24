# Research: sources/multimedia/pipewire/pipewire-alsa/conf/99-pipewire-default.conf

Source group: `group-025531-91a5343d1019`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/pipewire-alsa/conf/50-pipewire.conf`

### Purpose
Defines named ALSA PCM/CTL endpoints backed by PipeWire (`pcm.pipewire`, `ctl.pipewire`) and exposes tunable defaults via `defaults.pipewire.*`.

### Important symbols/configuration
- `defaults.pipewire.*`: global fallback values (server name, node id, exclusivity, role, rate/format/channels, period/buffer sizing).
- `pcm.pipewire`:
  - Declares ALSA config arguments with `@args [...]`.
  - Each arg default uses `@func refer` to corresponding `defaults.pipewire.*`.
  - `type pipewire` plugin with both `playback_node` and `capture_node` bound to `$NODE`.
  - Optional tuning passthrough: `exclusive`, `role`, `rate`, `format`, `channels`, `period_bytes`, `buffer_bytes`.
  - `hint` metadata makes device visible/described in client UIs.
- `ctl.pipewire`:
  - Minimal control interface to same server via `type pipewire`, `server $SERVER`.

### Dependencies
- ALSA configuration language features (`@args`, `@func refer`, `pcm.*`, `ctl.*`).
- PipeWire ALSA plugin (`type pipewire`) available at runtime.
- PipeWire server instance name defaulting to `"pipewire-0"`.

### Integration role
This is the reusable base profile: it defines a parameterized ALSA-to-PipeWire bridge that other configs/users can reference, override, or instantiate with specific nodes/latency settings.

### Risks
- Mismatched node/server names can produce silent failures or fallback behavior.
- Setting low-level timing/buffer params incorrectly can cause underruns or latency regressions.
- Using one `$NODE` for playback and capture may be unsuitable for split-device setups unless overridden.

### Study notes
- `-1` node values indicate automatic/default node selection behavior.
- `defaults.pipewire.*` acts as central policy; changing these influences all consumers of `pcm.pipewire`/`ctl.pipewire`.
- `exclusive` and buffer sizing are key knobs for pro-audio vs desktop-latency tradeoffs.

---

## FILE: `sources/multimedia/pipewire/pipewire-alsa/conf/99-pipewire-default.conf`

### Purpose
Overrides ALSA system defaults so `default` PCM/CTL route to PipeWire.

### Important symbols/configuration
- `pcm.!default`:
  - `type pipewire`, `playback_node "-1"`, `capture_node "-1"`.
  - Hint description marks PipeWire as current default ALSA output path.
- `ctl.!default`:
  - `type pipewire` for default control device.

### Dependencies
- Depends on PipeWire ALSA plugin.
- Assumes ALSA loads this file from `alsa.conf.d` with ordering where `99-...` applies late.

### Integration role
This is the activation layer: even apps using plain ALSA `default` automatically go through PipeWire without app-specific config changes.

### Risks
- Can conflict with other `!default` overrides if multiple packages install competing late files.
- If PipeWire daemon/plugin is unavailable, ALSA default path may break for legacy clients.

### Study notes
- Filename prefix `99-` suggests intentional high-priority override in include order.
- Keeps config minimal by relying on plugin defaults and auto-node selection.

---

## FILE: `sources/multimedia/pipewire/pipewire-alsa/conf/meson.build`

### Purpose
Installs ALSA PipeWire config snippets into the correct data directory during build/install.

### Important symbols/configuration
- `alsaconfdir = pipewire_datadir / 'alsa' / 'alsa.conf.d'`
- `install_data(['50-pipewire.conf', '99-pipewire-default.conf'], install_dir: alsaconfdir)`

### Dependencies
- Meson build system.
- `pipewire_datadir` defined by parent build context.
- Runtime ALSA include path expecting `alsa/alsa.conf.d`.

### Integration role
Ensures both base bridge config (`50-...`) and default override (`99-...`) are deployed together, enabling ALSA→PipeWire behavior out of the box.

### Risks
- Incorrect `pipewire_datadir` packaging path would prevent ALSA from loading these snippets.
- Omitting either file changes behavior (named device only vs global default override).

### Study notes
- Clear two-layer model in packaging: capability file (`50`) + policy/default file (`99`).
- Installation location reflects standard ALSA drop-in mechanism rather than patching main `alsa.conf`.

