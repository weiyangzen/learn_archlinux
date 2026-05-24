# Research: sources/multimedia/pipewire/src/daemon/pipewire.conf.avail/10-rates.conf.in

Source group: `group-025613-de673066ae0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `10-rates.conf.in`
**Purpose**
Adds a wider default sample-rate set for PipeWire’s clock negotiation.

**Important symbols / configuration**
- `context.properties`
- `default.clock.allowed-rates = [ 44100 48000 88200 96000 ]`
  - Expands allowed rates beyond a single default, covering common music/pro-audio rates.

**Dependencies**
- Consumed by PipeWire daemon config parser.
- Effective behavior depends on device/client rate support and resampler behavior in the graph.

**Integration role**
- Optional config snippet installed under `pipewire.conf.avail`, intended to be enabled by users/admins as part of modular daemon tuning.

**Risks**
- More rate switching can increase graph renegotiation frequency.
- Hardware/clients that poorly handle rate changes may show glitches or fallback behavior.
- Higher rates (`88200/96000`) can increase CPU/bandwidth use.

**Study notes**
- Compare runtime behavior with fixed-rate setups.
- Check how enabled rates interact with policy/session manager decisions.

---

## `20-upmix.conf.in`
**Purpose**
Enables and tunes channel upmixing for streams (e.g., stereo to multichannel).

**Important symbols / configuration**
- `stream.properties`
- `channelmix.upmix = true`
- `channelmix.upmix-method = psd` (comment indicates alternatives: `none`, `simple`)
- `channelmix.lfe-cutoff = 150`
- `channelmix.fc-cutoff = 12000`
- `channelmix.rear-delay = 12.0`

**Dependencies**
- Relies on PipeWire channelmix processing path and support for these stream properties.
- Output depends on sink channel layout and downstream device capabilities.

**Integration role**
- Optional available snippet for system-wide/default stream processing characteristics.

**Risks**
- Upmix coloration may be undesirable for critical listening.
- Cutoff/delay choices are heuristic and may not fit all speaker setups.
- Could create inconsistent perceived balance across different sinks.

**Study notes**
- Validate how `psd` differs perceptually/technically from `simple`.
- Test with multiple content types (music, speech, movies) and layouts (2.0/5.1/7.1).

---

## `50-raop.conf.in`
**Purpose**
Enables discovery/loading path for RAOP (AirPlay audio) sinks through mDNS.

**Important symbols / configuration**
- `context.modules` list entry:
  - `name = libpipewire-module-raop-discover`
  - `condition = [ { module.raop = !false } ]` (load unless explicitly disabled)

**Dependencies**
- Requires `libpipewire-module-raop-discover` to be built/installed.
- Depends on network/mDNS availability for discovery.

**Integration role**
- Optional module activation snippet in `pipewire.conf.avail` to provide dynamic RAOP sink discovery.

**Risks**
- Network discovery can add attack surface/noise on untrusted networks.
- If module missing, enabling snippet may produce load errors.
- RAOP latency/sync behavior may vary by endpoint.

**Study notes**
- Confirm exact semantics of `!false` in PipeWire condition evaluation.
- Correlate with package build options to ensure module presence.

---

## `meson.build` (in `pipewire.conf.avail`)
**Purpose**
Build-system logic to generate and validate available config snippets from `.in` templates.

**Important symbols / configuration**
- `conf_files = [ '10-rates.conf', '20-upmix.conf', '50-raop.conf' ]`
- `configure_file(...)`:
  - input: `@0@.in`
  - output: final `.conf`
  - `configuration : conf_config`
  - install dir: `pipewire_confdatadir / 'pipewire.conf.avail'`
- `test('validate-json-pipewire-@c@', spa_json_dump_exe, args : res)`
  - Per-file syntax/format validation via SPA JSON dump tool.

**Dependencies**
- Meson build system.
- `conf_config` substitution context.
- `spa_json_dump_exe` test tool availability.

**Integration role**
- Ensures these modular configs are generated, installed, and syntax-checked during build/test pipeline.

**Risks**
- Misleading test name (`validate-json`) may hide that syntax is SPA/pipewire style, not strict JSON.
- New snippet files must be added to `conf_files`; omission silently skips install/validation.
- Build/test failures if `spa_json_dump_exe` missing in some environments.

**Study notes**
- Trace where `conf_config` is defined to understand template substitution scope.
- Check whether validation runs in all build profiles or only when tests are enabled.

