# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/boot-menu-enable-with-timeout-invalid.x86_64-latest.err

Source group: `group-029800-25b9a893e22e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `audio-jack-full.x86_64-latest.args`
- **Purpose:** Golden argv output for full JACK audio backend translation.
- **Key config:** `-audiodev ... driver=jack` with explicit `in/out` mixing, fixed settings, voices, buffer length, sample format/rate, `server-name/client-name/connect-ports`.
- **Dependencies/role:** Depends on JACK-capable QEMU; validates libvirt XML→QEMU CLI mapping.
- **Risks/study:** Many backend-specific keys can regress silently if naming/boolean conversion changes.

### FILE: `audio-jack-full.x86_64-latest.xml`
- **Purpose:** Canonicalized post-parse domain XML for JACK full config.
- **Key config:** `<audio type='jack'>` with full `<input>/<output><settings.../>`; expanded controller models and CPU stanza.
- **Dependencies/role:** Serves as normalized expected XML in round-trip tests.
- **Risks/study:** Confirm camelCase XML attrs (`mixingEngine`, `bufferLength`) map to QEMU dash keys.

### FILE: `audio-jack-full.xml`
- **Purpose:** Source fixture XML for JACK full configuration.
- **Key config:** Same audio payload as latest XML, but less auto-expanded defaults.
- **Dependencies/role:** Input to canonicalization and argv generation tests.
- **Risks/study:** Differences vs `-latest.xml` show what libvirt auto-fills (CPU/check/controller model names).

### FILE: `audio-jack-minimal.x86_64-latest.args`
- **Purpose:** Minimal JACK backend argv expectation.
- **Key config:** `-audiodev '{"id":"audio1","driver":"jack"}'` only.
- **Dependencies/role:** Verifies minimal audio element doesn’t emit optional knobs.
- **Risks/study:** Good baseline for detecting unintended default emission.

### FILE: `audio-jack-minimal.x86_64-latest.xml`
- **Purpose:** Canonical XML for minimal JACK audio.
- **Key config:** `<audio id='1' type='jack'/>`.
- **Dependencies/role:** Expected normalized XML for minimal path.
- **Risks/study:** Ensure no implicit `<input>/<output>` subelements appear.

### FILE: `audio-jack-minimal.xml`
- **Purpose:** Source minimal JACK XML fixture.
- **Key config:** Bare `<audio type='jack'/>`.
- **Dependencies/role:** Input for parser/formatter and argv tests.
- **Risks/study:** Tracks minimal user-authored syntax stability.

### FILE: `audio-many-backends.x86_64-latest.args`
- **Purpose:** Multi-backend audio mapping test across none/ALSA/PA/PipeWire plus device binding.
- **Key config:** Four `-audiodev` objects; VNC bound to `audio2`; sound devices (AC97/ICH6/ES1370) bound to different IDs; `PIPEWIRE_RUNTIME_DIR`.
- **Dependencies/role:** Exercises ID cross-references between graphics/sound/audio objects.
- **Risks/study:** ID/link consistency is fragile; backend aliasing (`pa` vs `pulseaudio`) must stay correct.

### FILE: `audio-many-backends.x86_64-latest.xml`
- **Purpose:** Canonical XML for mixed backend topology.
- **Key config:** `<graphics ...><audio id='2'/>`; multiple `<sound>` with optional `<audio id=.../>`; four `<audio>` definitions.
- **Dependencies/role:** Validates linkage resolution and canonical ordering.
- **Risks/study:** Test catches regression where sound device uses wrong audio backend or default fallback.

### FILE: `audio-many-backends.xml`
- **Purpose:** Source fixture for multi-audio backend scenario.
- **Key config:** Same functional topology as latest.
- **Dependencies/role:** Seed for canonical/argv tests.
- **Risks/study:** Useful for studying per-device audio attachment semantics.

### FILE: `audio-none-best.x86_64-latest.args`
- **Purpose:** “Best” variant for `none` backend with timer and detailed stream settings.
- **Key config:** `driver=none`, `timer-period=50`, full `in/out` settings (mixing/fixed/voices/frequency/channels/format).
- **Dependencies/role:** Ensures even null backend preserves structured tuning options.
- **Risks/study:** Counterintuitive but valid: no-output backend still accepts stream parameters.

### FILE: `audio-none-best.x86_64-latest.xml`
- **Purpose:** Canonical XML for `audio type='none'` best-case.
- **Key config:** `timerPeriod='50'`, `<input>/<output>` with settings.
- **Dependencies/role:** Round-trip validator for null backend extended options.
- **Risks/study:** Confirm `timerPeriod` and autoconversion of booleans remain stable.

### FILE: `audio-none-best.xml`
- **Purpose:** Source XML for none-backend best variant.
- **Key config:** Full audio substructure retained.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Distinguishes “best” from “full/minimal” naming patterns.

### FILE: `audio-none-full.x86_64-latest.args`
- **Purpose:** Full `none` backend test without timer-period.
- **Key config:** Detailed `in/out` includes buffer lengths; no top-level timer.
- **Dependencies/role:** Checks optional field omission behavior.
- **Risks/study:** Helps detect accidental promotion of optional defaults.

### FILE: `audio-none-full.x86_64-latest.xml`
- **Purpose:** Canonical XML for full `none` backend.
- **Key config:** `<audio type='none'>` with `bufferLength` on both directions.
- **Dependencies/role:** Expected normalized form.
- **Risks/study:** Confirms buffer settings persist despite no real backend.

### FILE: `audio-none-full.xml`
- **Purpose:** Source full `none` audio fixture.
- **Key config:** Same functional parameters.
- **Dependencies/role:** Parser/formatter input.
- **Risks/study:** Baseline for comparison with `best` (timer) and `minimal`.

### FILE: `audio-none-minimal.x86_64-latest.args`
- **Purpose:** Minimal `none` backend argv fixture.
- **Key config:** Only `-audiodev {"driver":"none"}`.
- **Dependencies/role:** Validates default-minimal emission.
- **Risks/study:** Guards against implicit stream subobject injection.

### FILE: `audio-none-minimal.x86_64-latest.xml`
- **Purpose:** Canonical minimal none-audio XML.
- **Key config:** `<audio id='1' type='none'/>`.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Keep minimal path strict.

### FILE: `audio-none-minimal.xml`
- **Purpose:** Source minimal none-audio fixture.
- **Key config:** Bare `<audio .../>`.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Confirms parser accepts sparse backend config.

### FILE: `audio-oss-best.x86_64-latest.args`
- **Purpose:** OSS backend “best” mapping with timer and device-specific I/O tuning.
- **Key config:** `driver=oss`, `timer-period=50`, per-direction `dev`, `buffer-count`, `try-poll`.
- **Dependencies/role:** Tests OSS-specific key mapping.
- **Risks/study:** Boolean conversions (`try-poll`) and path handling are regression-prone.

### FILE: `audio-oss-best.x86_64-latest.xml`
- **Purpose:** Canonical OSS best XML.
- **Key config:** `<audio type='oss' timerPeriod='50'>` + per-direction `dev/bufferCount/tryPoll`.
- **Dependencies/role:** Normalization oracle.
- **Risks/study:** Check no swap between input/output device paths.

### FILE: `audio-oss-best.xml`
- **Purpose:** Source OSS best fixture.
- **Key config:** Mirrors canonical intent.
- **Dependencies/role:** Input for conversion tests.
- **Risks/study:** Captures richer OSS option surface.

### FILE: `audio-oss-full.x86_64-latest.args`
- **Purpose:** Full OSS backend with global backend knobs.
- **Key config:** `try-mmap`, `exclusive`, `dsp-policy=3` plus detailed `in/out`.
- **Dependencies/role:** Validates backend-level + stream-level option composition.
- **Risks/study:** `dsp-policy` enum handling and bool flags may drift across qemu/libvirt versions.

### FILE: `audio-oss-full.x86_64-latest.xml`
- **Purpose:** Canonical XML for full OSS config.
- **Key config:** `<audio ... tryMMap='yes' exclusive='yes' dspPolicy='3'>`.
- **Dependencies/role:** Expected normalized representation.
- **Risks/study:** Attribute naming style conversion is key coverage point.

### FILE: `audio-oss-full.xml`
- **Purpose:** Source full OSS fixture.
- **Key config:** Includes global OSS knobs and detailed stream settings.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Useful for edge-case validation of rarely-used OSS options.

### FILE: `audio-oss-minimal.x86_64-latest.args`
- **Purpose:** Minimal OSS backend argv.
- **Key config:** `-audiodev {"driver":"oss"}` only.
- **Dependencies/role:** Baseline minimal mapping.
- **Risks/study:** Catches accidental default additions.

### FILE: `audio-oss-minimal.x86_64-latest.xml`
- **Purpose:** Canonical minimal OSS XML.
- **Key config:** `<audio id='1' type='oss'/>`.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Keeps minimal regression scope narrow.

### FILE: `audio-oss-minimal.xml`
- **Purpose:** Source minimal OSS fixture.
- **Key config:** Bare OSS audio definition.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Stability sentinel for basic backend acceptance.

### FILE: `audio-pipewire-best.x86_64-latest.args`
- **Purpose:** PipeWire backend “best” mapping.
- **Key config:** `PIPEWIRE_RUNTIME_DIR`, `timer-period=50`, per-direction `name`, `buffer-length`.
- **Dependencies/role:** Tests env var propagation + pipewire-specific keys.
- **Risks/study:** Runtime dir env dependency is host-sensitive.

### FILE: `audio-pipewire-best.x86_64-latest.xml`
- **Purpose:** Canonical PipeWire best XML.
- **Key config:** `runtimeDir='/run/user/1000'`, per-direction `name`, tuning settings.
- **Dependencies/role:** Normalization reference for pipewire backend.
- **Risks/study:** Ensure runtime dir is preserved in XML and CLI consistently.

### FILE: `audio-pipewire-best.xml`
- **Purpose:** Source PipeWire best fixture.
- **Key config:** Same functional content as canonical.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Provides coverage for PipeWire naming fields.

### FILE: `audio-pipewire-full.x86_64-latest.args`
- **Purpose:** Full PipeWire config with stream metadata and latency.
- **Key config:** per-direction `stream-name`, `latency`, `name`, `buffer-length`; timer and runtime env.
- **Dependencies/role:** Validates advanced PipeWire field mapping.
- **Risks/study:** Stream metadata keys are easy to mis-map (`streamName` vs `stream-name`).

### FILE: `audio-pipewire-full.x86_64-latest.xml`
- **Purpose:** Canonical full PipeWire XML.
- **Key config:** `<input/output ... streamName='food' latency='...'>`.
- **Dependencies/role:** Round-trip expected XML.
- **Risks/study:** Latency units/semantics not encoded here; parser only validates structure.

### FILE: `audio-pipewire-full.xml`
- **Purpose:** Source full PipeWire fixture.
- **Key config:** Includes streamName/latency fields.
- **Dependencies/role:** Input for conversion tests.
- **Risks/study:** Compare with “best” variant (no streamName/latency).

### FILE: `audio-pipewire-minimal.x86_64-latest.args`
- **Purpose:** Minimal PipeWire backend argv.
- **Key config:** `-audiodev {"driver":"pipewire"}` plus runtime env.
- **Dependencies/role:** Baseline mapping.
- **Risks/study:** Ensure no implicit runtimeDir leakage unless intended.

### FILE: `audio-pipewire-minimal.x86_64-latest.xml`
- **Purpose:** Canonical minimal PipeWire XML.
- **Key config:** `<audio id='1' type='pipewire'/>`.
- **Dependencies/role:** Normalized expected output.
- **Risks/study:** Minimal sanity path.

### FILE: `audio-pipewire-minimal.xml`
- **Purpose:** Source minimal PipeWire fixture.
- **Key config:** Bare backend tag.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Detects parser regressions on minimal config.

### FILE: `audio-pulseaudio-best.x86_64-latest.args`
- **Purpose:** PulseAudio “best” backend mapping.
- **Key config:** `driver=pa`, `timer-period=50`, `server=acme.example.org`, per-direction `name` and tuning.
- **Dependencies/role:** Tests aliasing from XML `pulseaudio` to QEMU `pa`.
- **Risks/study:** Server-name field mapping and backend alias translation are core checks.

### FILE: `audio-pulseaudio-best.x86_64-latest.xml`
- **Purpose:** Canonical pulseaudio best XML.
- **Key config:** `type='pulseaudio'`, `serverName`, timerPeriod, per-direction settings.
- **Dependencies/role:** Expected normalized XML.
- **Risks/study:** Confirm strict preservation of `serverName`.

### FILE: `audio-pulseaudio-best.xml`
- **Purpose:** Source PulseAudio best fixture.
- **Key config:** Same semantic config.
- **Dependencies/role:** Input for canonicalization/argv generation.
- **Risks/study:** Useful reference for pa/pulseaudio naming split.

### FILE: `audio-pulseaudio-full.x86_64-latest.args`
- **Purpose:** Full PulseAudio config without timerPeriod, with stream metadata/latency.
- **Key config:** `server`, per-direction `stream-name`, `latency`, `buffer-length`.
- **Dependencies/role:** Validates advanced PA parameters.
- **Risks/study:** Stream fields can be dropped if parser backend schema lags.

### FILE: `audio-pulseaudio-full.x86_64-latest.xml`
- **Purpose:** Canonical full PulseAudio XML.
- **Key config:** `serverName`, per-direction `streamName`, `latency`.
- **Dependencies/role:** Normalized expected output.
- **Risks/study:** Check omission of timerPeriod is intentional.

### FILE: `audio-pulseaudio-full.xml`
- **Purpose:** Source full PA fixture.
- **Key config:** Full stream metadata.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Compare against best/minimal to understand optionality.

### FILE: `audio-pulseaudio-minimal.x86_64-latest.args`
- **Purpose:** Minimal PA backend argv fixture.
- **Key config:** `-audiodev {"driver":"pa"}`.
- **Dependencies/role:** Baseline backend mapping.
- **Risks/study:** Ensures no server defaults are force-emitted.

### FILE: `audio-pulseaudio-minimal.x86_64-latest.xml`
- **Purpose:** Canonical minimal pulseaudio XML.
- **Key config:** `<audio id='1' type='pulseaudio'/>`.
- **Dependencies/role:** Expected normalized XML.
- **Risks/study:** Minimal acceptance test.

### FILE: `audio-pulseaudio-minimal.xml`
- **Purpose:** Source minimal PA fixture.
- **Key config:** Bare `<audio type='pulseaudio'/>`.
- **Dependencies/role:** Parser input.
- **Risks/study:** Coverage for simple pa config.

### FILE: `audio-sdl-best.x86_64-latest.args`
- **Purpose:** SDL backend best mapping.
- **Key config:** `SDL_AUDIODRIVER=pulseaudio`, timerPeriod, input/output tuning with output buffer length.
- **Dependencies/role:** Tests SDL driver env->XML driver field mapping.
- **Risks/study:** SDL audio-driver env dependence may vary by runtime.

### FILE: `audio-sdl-best.x86_64-latest.xml`
- **Purpose:** Canonical SDL best XML.
- **Key config:** `type='sdl' driver='pulseaudio'` with timer and stream settings.
- **Dependencies/role:** Expected normalized state.
- **Risks/study:** `driver` attribute here is backend-subdriver, not domain-level driver.

### FILE: `audio-sdl-best.xml`
- **Purpose:** Source SDL best fixture.
- **Key config:** Includes subdriver and directional settings.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Distinguishes SDL-specific options from PA backend options.

### FILE: `audio-sdl-full.x86_64-latest.args`
- **Purpose:** Full SDL backend mapping with buffer counts.
- **Key config:** Per-direction `buffer-count`, `buffer-length`; no timer.
- **Dependencies/role:** Validates less-common SDL stream knobs.
- **Risks/study:** Buffer-count support/version compatibility can regress.

### FILE: `audio-sdl-full.x86_64-latest.xml`
- **Purpose:** Canonical SDL full XML.
- **Key config:** `bufferCount` and `bufferLength` on input/output; `driver='pulseaudio'`.
- **Dependencies/role:** Normalization oracle.
- **Risks/study:** Ensure both directions keep independent buffer counts.

### FILE: `audio-sdl-full.xml`
- **Purpose:** Source full SDL fixture.
- **Key config:** Rich SDL tuning fields.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Compare with best for timer presence behavior.

### FILE: `audio-sdl-minimal.x86_64-latest.args`
- **Purpose:** Minimal SDL backend argv.
- **Key config:** `-audiodev {"driver":"sdl"}`.
- **Dependencies/role:** Baseline conversion test.
- **Risks/study:** Guards against accidental `SDL_AUDIODRIVER` injection.

### FILE: `audio-sdl-minimal.x86_64-latest.xml`
- **Purpose:** Canonical minimal SDL XML.
- **Key config:** `<audio id='1' type='sdl'/>`.
- **Dependencies/role:** Expected output.
- **Risks/study:** Simple parser sanity.

### FILE: `audio-sdl-minimal.xml`
- **Purpose:** Source minimal SDL fixture.
- **Key config:** Bare SDL audio element.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Minimal path coverage.

### FILE: `audio-spice-best.x86_64-latest.args`
- **Purpose:** SPICE audio backend best mapping with graphics coupling.
- **Key config:** `-audiodev driver=spice`, timerPeriod; `-spice ...`; added `cirrus-vga`.
- **Dependencies/role:** Tests backend requiring SPICE graphics context.
- **Risks/study:** Audio backend validity depends on graphics transport setup.

### FILE: `audio-spice-best.x86_64-latest.xml`
- **Purpose:** Canonical SPICE best XML.
- **Key config:** `<graphics type='spice'>`; `<audio type='spice' timerPeriod='50'>`; explicit video device.
- **Dependencies/role:** Ensures coordinated graphics/audio translation.
- **Risks/study:** Missing graphics should invalidate/alter spice audio behavior.

### FILE: `audio-spice-best.xml`
- **Purpose:** Source SPICE best fixture.
- **Key config:** Bootstraps SPICE graphics plus audio.
- **Dependencies/role:** Input test fixture.
- **Risks/study:** Reference for coupled feature requirements.

### FILE: `audio-spice-full.x86_64-latest.args`
- **Purpose:** Full SPICE backend (no timer) with buffer lengths.
- **Key config:** `driver=spice`, detailed `in/out` buffer settings, SPICE server options.
- **Dependencies/role:** Validates full stream config on SPICE backend.
- **Risks/study:** Option-set overlap with non-SPICE backends can hide backend-specific issues.

### FILE: `audio-spice-full.x86_64-latest.xml`
- **Purpose:** Canonical SPICE full XML.
- **Key config:** `<audio type='spice'>` with `bufferLength` fields.
- **Dependencies/role:** Normalized expected form.
- **Risks/study:** Confirms timer omission pathway.

### FILE: `audio-spice-full.xml`
- **Purpose:** Source SPICE full fixture.
- **Key config:** Similar to latest semantic config.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Compare with best/minimal to study optional knobs.

### FILE: `audio-spice-minimal.x86_64-latest.args`
- **Purpose:** Minimal SPICE backend mapping.
- **Key config:** `-audiodev {"driver":"spice"}` with required `-spice` and video.
- **Dependencies/role:** Ensures minimal spice audio still triggers graphics stack.
- **Risks/study:** Tight coupling with SPICE graphics can break if defaults shift.

### FILE: `audio-spice-minimal.x86_64-latest.xml`
- **Purpose:** Canonical minimal SPICE XML.
- **Key config:** `<audio id='1' type='spice'/>` plus `<graphics type='spice'>`.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Validates minimal but complete SPICE topology.

### FILE: `audio-spice-minimal.xml`
- **Purpose:** Source minimal SPICE fixture.
- **Key config:** Basic spice graphics and audio declarations.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Good baseline for mandatory cross-device dependencies.

### FILE: `autoindex.x86_64-latest.args`
- **Purpose:** Complex q35 auto-index/address assignment test.
- **Key config:** Large PCIe bridge/switch tree, many USB controllers, disk bootindex, watchdog reset, audio none.
- **Dependencies/role:** Exercises auto-addressing/index logic and deterministic device ordering.
- **Risks/study:** Highly sensitive golden file; small allocator changes cause broad diffs.

### FILE: `autoindex.x86_64-latest.xml`
- **Purpose:** Canonical fully-expanded XML for autoindex scenario.
- **Key config:** Explicit controller indexes/addresses, USB master ports, SATA/watchdog/panic-related defaults.
- **Dependencies/role:** Oracle for detailed topology expansion.
- **Risks/study:** Useful map of how sparse controller declarations become explicit QEMU topology.

### FILE: `autoindex.xml`
- **Purpose:** Sparse source fixture for autoindex test.
- **Key config:** Many controllers declared by model only, minimal addresses.
- **Dependencies/role:** Input that should auto-expand into `-latest.xml`/args.
- **Risks/study:** Core coverage for auto-index logic in parser/formatter.

### FILE: `balloon-ccw-deflate.s390x-latest.args`
- **Purpose:** s390x virtio-balloon CCW autodeflate mapping test.
- **Key config:** `virtio-balloon-ccw`, `deflate-on-oom=true`, explicit `devno`.
- **Dependencies/role:** Validates ccw address translation on s390 machine type.
- **Risks/study:** CCW hex formatting (`fe.0.000a`) consistency is critical.

### FILE: `balloon-ccw-deflate.s390x-latest.xml`
- **Purpose:** Canonical s390x balloon XML.
- **Key config:** `<memballoon model='virtio' autodeflate='on'>` with `<address type='ccw' ...>`.
- **Dependencies/role:** Normalized expected output on non-PCI architecture.
- **Risks/study:** Platform-specific default devices (panic s390, pci-root entry) may vary.

### FILE: `balloon-ccw-deflate.xml`
- **Purpose:** Source s390x balloon fixture.
- **Key config:** Minimal ccw balloon with autodeflate.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Devno formatting differs (`0x0a` vs canonical `0x000a`) and is normalized.

### FILE: `balloon-device-auto.x86_64-latest.args`
- **Purpose:** Balloon device auto-placement on x86 PCI bus.
- **Key config:** `virtio-balloon-pci` placed at `addr=0x2`.
- **Dependencies/role:** Verifies automatic address assignment in CLI output.
- **Risks/study:** Address allocator changes can invalidate expected slot.

### FILE: `balloon-device-auto.x86_64-latest.xml`
- **Purpose:** Canonical XML for auto-placed balloon.
- **Key config:** `<memballoon model='virtio'><address type='pci' ... slot='0x02'/>`.
- **Dependencies/role:** Expected normalized placement.
- **Risks/study:** Demonstrates defaults added absent explicit source balloon in sparse inputs.

### FILE: `balloon-device-auto.xml`
- **Purpose:** Sparse source fixture for auto-added/default balloon behavior.
- **Key config:** Disk only in source; no explicit balloon.
- **Dependencies/role:** Tests libvirt default insertion of virtio balloon.
- **Risks/study:** Default-device policy changes would alter this significantly.

### FILE: `balloon-device-deflate-off.x86_64-latest.args`
- **Purpose:** Balloon autodeflate off mapping test.
- **Key config:** `virtio-balloon-pci` with `deflate-on-oom=false` at fixed slot.
- **Dependencies/role:** Validates boolean off conversion.
- **Risks/study:** Inverted bool logic is a common regression risk.

### FILE: `balloon-device-deflate-off.x86_64-latest.xml`
- **Purpose:** Canonical XML for autodeflate off.
- **Key config:** `<memballoon ... autodeflate='off'>`.
- **Dependencies/role:** Expected normalized representation.
- **Risks/study:** Explicit off should not be dropped as default/no-op.

### FILE: `balloon-device-deflate-off.xml`
- **Purpose:** Source fixture for autodeflate off.
- **Key config:** Human-readable decimal PCI address in source.
- **Dependencies/role:** Input for normalization and args generation.
- **Risks/study:** Address format normalization (decimal→hex) is intentional.

### FILE: `balloon-device-deflate.x86_64-latest.args`
- **Purpose:** Balloon autodeflate on mapping test.
- **Key config:** `deflate-on-oom=true`.
- **Dependencies/role:** Pair with off case for bool mapping symmetry.
- **Risks/study:** Ensures explicit `on` is emitted when configured.

### FILE: `balloon-device-deflate.x86_64-latest.xml`
- **Purpose:** Canonical autodeflate on XML.
- **Key config:** `<memballoon ... autodeflate='on'>`.
- **Dependencies/role:** Normalization oracle.
- **Risks/study:** Compare with default balloon behavior to avoid conflation.

### FILE: `balloon-device-deflate.xml`
- **Purpose:** Source autodeflate on fixture.
- **Key config:** Includes explicit PCI address and autodeflate.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Decimal source address normalized in canonical outputs.

### FILE: `balloon-device-period.x86_64-latest.args`
- **Purpose:** Balloon stats-period translation test.
- **Key config:** Same balloon device; no explicit CLI property in snippet (stats handled via monitor/runtime in some versions).
- **Dependencies/role:** Ensures XML stats element is accepted and preserved.
- **Risks/study:** Absence of direct CLI knob may hide partial support differences by QEMU version.

### FILE: `balloon-device-period.x86_64-latest.xml`
- **Purpose:** Canonical XML with balloon stats period.
- **Key config:** `<stats period='10'/>` under `<memballoon>`.
- **Dependencies/role:** Normalization expected state for management-plane polling setup.
- **Risks/study:** Distinguish guest stats collection config from balloon sizing behavior.

### FILE: `balloon-device-period.xml`
- **Purpose:** Source stats-period fixture.
- **Key config:** Balloon with explicit PCI address and stats period.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Element ordering differences are normalized.

### FILE: `balloon-device.x86_64-latest.args`
- **Purpose:** Base explicit virtio balloon device mapping.
- **Key config:** `virtio-balloon-pci` at fixed slot.
- **Dependencies/role:** Baseline balloon device behavior.
- **Risks/study:** Fundamental reference used by other balloon variants.

### FILE: `balloon-device.x86_64-latest.xml`
- **Purpose:** Canonical baseline balloon XML.
- **Key config:** `<memballoon model='virtio'>` with PCI address.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** No autodeflate/stats attributes; good control sample.

### FILE: `balloon-device.xml`
- **Purpose:** Source baseline balloon fixture.
- **Key config:** Simple virtio balloon + disk.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Verifies default/explicit behavior boundary.

### FILE: `balloon-mmio-deflate.aarch64-latest.args`
- **Purpose:** ARM virtio-mmio balloon autodeflate test.
- **Key config:** `virtio-balloon-device` (MMIO), `deflate-on-oom=true`, machine `virt`, `gic-version=2`.
- **Dependencies/role:** Validates non-PCI balloon transport mapping on aarch64.
- **Risks/study:** Architecture-specific defaults (GIC, CPU fallback) can affect canonical outputs.

### FILE: `balloon-mmio-deflate.aarch64-latest.xml`
- **Purpose:** Canonical aarch64 balloon XML.
- **Key config:** `<address type='virtio-mmio'/>`, `autodeflate='on'`.
- **Dependencies/role:** Expected normalized output for ARM virt machine.
- **Risks/study:** Ensure transport type remains mmio, not silently converted to PCI.

### FILE: `balloon-mmio-deflate.xml`
- **Purpose:** Source aarch64 mmio balloon fixture.
- **Key config:** Sparse XML with balloon and mmio address.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Canonical adds many defaults (features/cpu/check/currentMemory).

### FILE: `blkdeviotune-group-num.x86_64-latest.args`
- **Purpose:** Block device IO tune with group names and numeric limits across two disks.
- **Key config:** Two qcow2-on-host_device chains; iotune includes total/read/write limits, max values, group names.
- **Dependencies/role:** Tests XML iotune metadata mapping into blockdev/device setup.
- **Risks/study:** Group-name semantics may depend on QEMU support outside visible CLI.

### FILE: `blkdeviotune-group-num.x86_64-latest.xml`
- **Purpose:** Canonical XML for iotune with group names.
- **Key config:** `<iotune>` fields include `group_name` per disk and multiple limit dimensions.
- **Dependencies/role:** Expected normalized representation.
- **Risks/study:** Validate per-disk isolation of tune values.

### FILE: `blkdeviotune-group-num.xml`
- **Purpose:** Source iotune group-num fixture.
- **Key config:** Same two-disk iotune structure.
- **Dependencies/role:** Input for parser and argv tests.
- **Risks/study:** High field count makes missing-field regressions likely.

### FILE: `blkdeviotune-max-length.x86_64-latest.args`
- **Purpose:** iotune max-length attribute coverage.
- **Key config:** Same two-disk setup; XML includes `*_max_length` fields.
- **Dependencies/role:** Ensures parser preserves burst-window style controls.
- **Risks/study:** QEMU exposure of these fields may vary; watch for no-op loss.

### FILE: `blkdeviotune-max-length.x86_64-latest.xml`
- **Purpose:** Canonical XML with max-length attributes.
- **Key config:** `total_bytes_sec_max_length`, `read_iops_sec_max_length`, etc.
- **Dependencies/role:** Normalized expected state.
- **Risks/study:** Many similarly named keys increase swap/miswire risk.

### FILE: `blkdeviotune-max-length.xml`
- **Purpose:** Source max-length iotune fixture.
- **Key config:** Full iotune matrix across two disks.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Good candidate for schema-based validation tooling.

### FILE: `blkdeviotune-max.x86_64-latest.args`
- **Purpose:** iotune max limits (without max_length) coverage.
- **Key config:** `*_max` fields across total and read/write dimensions.
- **Dependencies/role:** Mid-complexity variant between base and max-length tests.
- **Risks/study:** Distinguish sustained limits vs max burst limits in implementation.

### FILE: `blkdeviotune-max.x86_64-latest.xml`
- **Purpose:** Canonical XML for max-limit iotune variant.
- **Key config:** Includes max fields, excludes max_length.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Ensures optional families are independently handled.

### FILE: `blkdeviotune-max.xml`
- **Purpose:** Source max-limit iotune fixture.
- **Key config:** Two disks with diverse constraints.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Regression sentinel for iotune parser completeness.

### FILE: `blkdeviotune.x86_64-latest.args`
- **Purpose:** Base blockdev iotune coverage.
- **Key config:** Disk1 total bytes/iops; disk2 read/write bytes plus total iops.
- **Dependencies/role:** Foundational iotune mapping test.
- **Risks/study:** Mixed style (total vs directional) catches merge/override bugs.

### FILE: `blkdeviotune.x86_64-latest.xml`
- **Purpose:** Canonical base iotune XML.
- **Key config:** Two disks, minimal iotune fields per disk.
- **Dependencies/role:** Expected normalized representation.
- **Risks/study:** Ensure per-disk iotune not accidentally globalized.

### FILE: `blkdeviotune.xml`
- **Purpose:** Source base iotune fixture.
- **Key config:** Same intent with fewer auto-filled defaults.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Shows default controller expansion differences vs latest.

### FILE: `blkiotune-device.x86_64-latest.args`
- **Purpose:** Domain-level blkiotune with per-host-device throttling metadata.
- **Key config:** Runtime argv mostly unchanged; limits are cgroup/host policy, not direct QEMU per-device flags here.
- **Dependencies/role:** Tests libvirt config acceptance/persistence more than CLI flags.
- **Risks/study:** Easy to misinterpret as no-op because limits may apply outside argv.

### FILE: `blkiotune-device.x86_64-latest.xml`
- **Purpose:** Canonical XML for global + per-device blkio tuning.
- **Key config:** `<blkiotune><weight>...<device><path>...`.
- **Dependencies/role:** Expected management-plane representation.
- **Risks/study:** Host path-based rules depend on stable device naming (`/dev/sda`, `/dev/sdb`).

### FILE: `blkiotune-device.xml`
- **Purpose:** Source blkio-per-device fixture.
- **Key config:** Weight plus per-device iops/bytes caps.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Good reference for cgroup-based throttling schema.

### FILE: `blkiotune.x86_64-latest.args`
- **Purpose:** Global blkiotune weight only test.
- **Key config:** Domain has `<blkiotune><weight>800</weight>`; no unique CLI flags shown.
- **Dependencies/role:** Validates config persistence with minimal runtime side effects.
- **Risks/study:** Distinguish host policy settings from QEMU argv.

### FILE: `blkiotune.x86_64-latest.xml`
- **Purpose:** Canonical XML for global blkio weight.
- **Key config:** `<blkiotune><weight>800</weight></blkiotune>`.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Important as simplest blkio tuning case.

### FILE: `blkiotune.xml`
- **Purpose:** Source global blkiotune fixture.
- **Key config:** Minimal weight definition plus core devices.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Ensures parser keeps global tuning block intact.

### FILE: `boot-cdrom.x86_64-latest.args`
- **Purpose:** Boot from CD-ROM path validation.
- **Key config:** `-boot strict=on`; CD device with `bootindex=1`.
- **Dependencies/role:** Tests mapping from `<os><boot dev='cdrom'/>` to device boot index.
- **Risks/study:** Boot order inference can differ by machine/firmware.

### FILE: `boot-cdrom.x86_64-latest.xml`
- **Purpose:** Canonical XML for cdrom boot.
- **Key config:** `<boot dev='cdrom'/>`, CD disk marked readonly and addressed on IDE bus1.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Confirm only cdrom has boot priority.

### FILE: `boot-cdrom.xml`
- **Purpose:** Source cdrom boot fixture.
- **Key config:** Sparse controller declarations.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Canonicalization adds controller models/inputs/audio defaults.

### FILE: `boot-complex.x86_64-latest.args`
- **Purpose:** Complex boot precedence across CD/network/virtio disk/floppy.
- **Key config:** Mixed `bootindex` on CD, NIC, virtio disk; global `isa-fdc.bootindexA=4`; multiple storage buses.
- **Dependencies/role:** Stress test for multi-device boot synthesis.
- **Risks/study:** Order resolution across global FDC and per-device indices is subtle.

### FILE: `boot-complex.x86_64-latest.xml`
- **Purpose:** Canonical complex boot XML.
- **Key config:** `<os><boot dev='cdrom'/'network'/'hd'/'fd'/>`; diverse disks and interfaces.
- **Dependencies/role:** Expected normalized topology + boot semantics.
- **Risks/study:** Useful to trace how boot list maps into explicit `bootindex` fields.

### FILE: `boot-complex.xml`
- **Purpose:** Source complex boot fixture (unordered device declarations).
- **Key config:** Same resources declared in non-canonical order.
- **Dependencies/role:** Input to ordering and index normalization tests.
- **Risks/study:** Verifies libvirt deterministic ordering independent of source order.

### FILE: `boot-dev+order.x86_64-latest.err` *(listed as `boot-dev+order.x86_64-latest.err` in manifest as `boot-dev+order.x86_64-latest.err` equivalent)*
- **Purpose:** Expected failure when mixing legacy `<os><boot dev>` and per-device `<boot order>`.
- **Key config:** Error text forbids configuration mix.
- **Dependencies/role:** Negative validation test for mutually exclusive boot models.
- **Risks/study:** Critical UX guardrail; message wording is part of golden output.

### FILE: `boot-dev+order.xml`
- **Purpose:** Invalid source fixture triggering mixed boot model error.
- **Key config:** Both `<os><boot ...>` and per-device/interface `<boot order='...'>`.
- **Dependencies/role:** Input for validation-path testing.
- **Risks/study:** Ensures parser rejects ambiguous precedence.

### FILE: `boot-floppy-q35.x86_64-latest.args`
- **Purpose:** q35 floppy boot configuration validation.
- **Key config:** `isa-fdc.bootindexA=1`, explicit q35 root ports, xHCI, floppy image.
- **Dependencies/role:** Tests floppy boot on q35 (non-legacy PCI layout).
- **Risks/study:** q35 vs pc machine differences in controllers/boot globals are easy regression points.

### FILE: `boot-floppy-q35.x86_64-latest.xml`
- **Purpose:** Canonical q35 floppy-boot XML.
- **Key config:** `<boot dev='fd'/>`, FDC controller, qemu-xhci, watchdog.
- **Dependencies/role:** Expected normalized q35 topology.
- **Risks/study:** Verifies automatic SATA/watchdog defaults on q35 profile.

### FILE: `boot-floppy-q35.xml`
- **Purpose:** Source q35 floppy fixture.
- **Key config:** Includes controller addressing hints.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Reference for q35-specific boot handling.

### FILE: `boot-floppy.x86_64-latest.args`
- **Purpose:** Legacy pc floppy-first boot test.
- **Key config:** `global isa-fdc.bootindexA=1`, IDE disk plus floppy file backend.
- **Dependencies/role:** Ensures floppy boot priority translation in pc machine.
- **Risks/study:** Global fdc bootindex usage is architecture/machine dependent.

### FILE: `boot-floppy.x86_64-latest.xml`
- **Purpose:** Canonical pc floppy boot XML.
- **Key config:** `<boot dev='fd'/>`, disk + floppy device, FDC controller.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Confirms FDC controller insertion when floppy present.

### FILE: `boot-floppy.xml`
- **Purpose:** Source pc floppy boot fixture.
- **Key config:** Sparse declarations for disk/floppy/controllers.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Baseline for floppy boot behavior.

### FILE: `boot-menu-disable-drive.x86_64-latest.args`
- **Purpose:** Boot menu disabled with drive-based boot selection.
- **Key config:** `-boot menu=off,strict=on` and CD bootindex.
- **Dependencies/role:** Tests `<bootmenu enable='no'/>` mapping.
- **Risks/study:** Confirms bootmenu flag applies even with per-device bootindex.

### FILE: `boot-menu-disable-drive.x86_64-latest.xml`
- **Purpose:** Canonical XML for disabled boot menu.
- **Key config:** `<bootmenu enable='no'/>` + `<boot dev='cdrom'/>`.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Distinguish from timeout cases where timeout may be dropped when disabled.

### FILE: `boot-menu-disable-drive.xml`
- **Purpose:** Source disabled boot-menu fixture.
- **Key config:** Includes cdrom and minimal controllers.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Tracks strict behavior around UI boot chooser.

### FILE: `boot-menu-disable-with-timeout.x86_64-latest.args`
- **Purpose:** Canonical behavior when timeout exists in source but menu is disabled.
- **Key config:** Still emits `menu=off` without splash-time.
- **Dependencies/role:** Tests timeout suppression under disabled menu.
- **Risks/study:** Important normalization rule: timeout ignored when bootmenu disabled.

### FILE: `boot-menu-disable-with-timeout.x86_64-latest.xml`
- **Purpose:** Canonical XML after normalization of disabled menu + timeout input.
- **Key config:** Timeout removed; only `<bootmenu enable='no'/>`.
- **Dependencies/role:** Expected normalized state.
- **Risks/study:** Confirms parser drops semantically invalid timeout combo.

### FILE: `boot-menu-disable-with-timeout.xml`
- **Purpose:** Source fixture with disabled menu and timeout (to be normalized).
- **Key config:** `<bootmenu enable='no' timeout='3000'/>`.
- **Dependencies/role:** Input for normalization rule test.
- **Risks/study:** Demonstrates intentional lossy normalization.

### FILE: `boot-menu-disable.x86_64-latest.args`
- **Purpose:** Basic disabled boot menu argv mapping.
- **Key config:** `-boot menu=off,strict=on`.
- **Dependencies/role:** Direct mapping test.
- **Risks/study:** Baseline for disable behavior.

### FILE: `boot-menu-disable.x86_64-latest.xml`
- **Purpose:** Canonical disabled boot-menu XML.
- **Key config:** `<bootmenu enable='no'/>`.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Use as control against timeout variants.

### FILE: `boot-menu-disable.xml`
- **Purpose:** Source disabled menu fixture.
- **Key config:** Same user intent with sparse defaults.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Tracks backward compatibility of simple bootmenu syntax.

### FILE: `boot-menu-enable-with-timeout-invalid.x86_64-latest.err`
- **Purpose:** Expected validation error for timeout above limit.
- **Key config:** Range check `[0,65535]`.
- **Dependencies/role:** Negative test for schema/value validation.
- **Risks/study:** Error boundary is strict and part of compatibility contract.

### FILE: `boot-menu-enable-with-timeout-invalid.xml`
- **Purpose:** Invalid source fixture (`timeout='65536'`).
- **Key config:** Boot menu enabled with out-of-range timeout.
- **Dependencies/role:** Input to value-range validator.
- **Risks/study:** Prevents integer overflow/undefined behavior paths.

### FILE: `boot-menu-enable-with-timeout.x86_64-latest.args`
- **Purpose:** Valid enabled menu with timeout mapping.
- **Key config:** `-boot menu=on,splash-time=3000,strict=on`.
- **Dependencies/role:** Tests timeout conversion into QEMU splash-time.
- **Risks/study:** Unit assumptions (ms) must stay aligned.

### FILE: `boot-menu-enable-with-timeout.x86_64-latest.xml`
- **Purpose:** Canonical XML for enabled menu + timeout.
- **Key config:** `<bootmenu enable='yes' timeout='3000'/>`.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Compare with disabled-with-timeout normalization behavior.

### FILE: `boot-menu-enable-with-timeout.xml`
- **Purpose:** Source valid timeout fixture.
- **Key config:** Same user-intent values.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Confirms persistence of timeout when enabled.

### FILE: `boot-menu-enable.x86_64-latest.args`
- **Purpose:** Basic enabled boot-menu mapping.
- **Key config:** `-boot menu=on,strict=on`.
- **Dependencies/role:** Core bootmenu-on path.
- **Risks/study:** Minimal enable baseline.

### FILE: `boot-menu-enable.x86_64-latest.xml`
- **Purpose:** Canonical enabled menu XML.
- **Key config:** `<bootmenu enable='yes'/>`.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Useful control for timeout/no-timeout variants.

### FILE: `boot-menu-enable.xml`
- **Purpose:** Source enabled menu fixture.
- **Key config:** Sparse declarations, bootmenu enabled.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Tracks default handling when only enable flag provided.

### FILE: `boot-multi.x86_64-latest.args`
- **Purpose:** Multi-entry legacy boot device list with boot menu on.
- **Key config:** `-boot menu=on,strict=on`, cdrom device bootindex=1.
- **Dependencies/role:** Tests legacy boot list ordering behavior.
- **Risks/study:** Legacy boot list semantics can conflict with per-device order models.

### FILE: `boot-multi.x86_64-latest.xml`
- **Purpose:** Canonical XML for multi-boot list.
- **Key config:** `<boot dev='cdrom/hd/network/fd'/>` + `<bootmenu enable='yes'/>`.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Validates preserved order of multiple `<boot dev>` entries.

### FILE: `boot-multi.xml`
- **Purpose:** Source multi-boot fixture.
- **Key config:** Same boot-dev sequence and bootmenu.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Reference for legacy-style boot preference lists.

### FILE: `boot-network.x86_64-latest.args`
- **Purpose:** Network-first boot translation test.
- **Key config:** `-boot strict=on`; no per-device bootindex shown.
- **Dependencies/role:** Verifies os boot dev mapping for network case.
- **Risks/study:** Network boot behavior may depend on NIC presence/firmware defaults.

### FILE: `boot-network.x86_64-latest.xml`
- **Purpose:** Canonical XML for network boot.
- **Key config:** `<boot dev='network'/>` with local disk present.
- **Dependencies/role:** Expected normalized output.
- **Risks/study:** Ensures network boot preference does not remove disk devices.

### FILE: `boot-network.xml`
- **Purpose:** Source network boot fixture.
- **Key config:** Sparse domain with network boot directive.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Baseline for non-disk-first boot behavior.

### FILE: `boot-order.x86_64-latest.args`
- **Purpose:** Per-device boot order mapping across cdrom, NIC, virtio disk, floppy.
- **Key config:** bootindex on cdrom=1, NIC=2, virtio disk=3, global `isa-fdc.bootindexB=4`.
- **Dependencies/role:** Tests device-level order mode (without `<os><boot dev>`).
- **Risks/study:** Mixed global/per-device implementation for floppy is subtle.

### FILE: `boot-order.x86_64-latest.xml`
- **Purpose:** Canonical XML for per-device boot ordering.
- **Key config:** Empty `<os>` boot list; boot orders on devices/interfaces.
- **Dependencies/role:** Expected normalized representation of per-device model.
- **Risks/study:** Ensures no legacy `<boot dev>` is synthesized.

### FILE: `boot-order.xml`
- **Purpose:** Source fixture for per-device boot order.
- **Key config:** Boot order assigned to cdrom/network disk/floppy/interface.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Key contrast with invalid `boot-dev+order` fixture.

### FILE: `broken-xml-invalid.x86_64-latest.err`
- **Purpose:** Golden parser error output for malformed XML.
- **Key config:** Reports line/column and failed start tag.
- **Dependencies/role:** Negative test for XML parser diagnostics.
- **Risks/study:** Message stability matters if tests assert exact text.

### FILE: `broken-xml-invalid.xml`
- **Purpose:** Intentionally malformed XML fixture.
- **Key config:** Truncated `<dom`.
- **Dependencies/role:** Input to parser-failure path.
- **Risks/study:** Minimal malformed case for deterministic error location.

### FILE: `channel-guestfwd.x86_64-latest.args`
- **Purpose:** Guestfwd channel mapping to user-mode network.
- **Key config:** `-chardev pipe ...`; `-netdev user,guestfwd=tcp:10.0.2.1:4600-chardev:...`.
- **Dependencies/role:** Tests channel target type `guestfwd` translation into netdev guest forwarding.
- **Risks/study:** Cross-object linkage (channel↔netdev↔chardev) is error-prone.

### FILE: `channel-guestfwd.x86_64-latest.xml`
- **Purpose:** Canonical XML for guestfwd channel.
- **Key config:** `<channel type='pipe'>` with `<target type='guestfwd' address='10.0.2.1' port='4600'/>`.
- **Dependencies/role:** Expected normalized representation.
- **Risks/study:** Ensure target address/port formatting survives round-trip.

### FILE: `channel-guestfwd.xml`
- **Purpose:** Source guestfwd channel fixture.
- **Key config:** Pipe source path + guestfwd target.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Useful for validating non-virtio channel target types.

### FILE: `channel-qemu-vdagent-features.x86_64-latest.args`
- **Purpose:** QEMU vdagent channel with feature toggles enabled.
- **Key config:** `-chardev qemu-vdagent ... clipboard=on,mouse=on`; virtio-serial port binding; VNC graphics.
- **Dependencies/role:** Tests new qemu-vdagent char backend and feature flags mapping.
- **Risks/study:** Backend availability/version-gating in QEMU can break this path.

### FILE: `channel-qemu-vdagent-features.x86_64-latest.xml`
- **Purpose:** Canonical XML for feature-enabled qemu-vdagent channel.
- **Key config:** `<channel type='qemu-vdagent'><source><clipboard copypaste='yes'/><mouse mode='client'/>`.
- **Dependencies/role:** Expected normalized output with graphics/virtio-serial context.
- **Risks/study:** Note arch mismatch in XML (`i686`) vs emulator binary (`x86_64`) is intentional in fixture but worth tracking.

### FILE: `channel-qemu-vdagent-features.xml`
- **Purpose:** Source qemu-vdagent feature fixture.
- **Key config:** Virtio-serial channel at port 3; clipboard/mouse source options.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Element order in source differs; canonicalization should normalize.

### FILE: `channel-qemu-vdagent.x86_64-latest.args`
- **Purpose:** Baseline qemu-vdagent channel with features disabled/server mode.
- **Key config:** `clipboard=off,mouse=off` in chardev; virtio serial and VNC present.
- **Dependencies/role:** Companion to feature-enabled variant.
- **Risks/study:** Boolean inversion mapping (`off`→`copypaste='no'`, `mouse mode='server'`) must remain correct.

### FILE: `channel-qemu-vdagent.x86_64-latest.xml`
- **Purpose:** Canonical XML for baseline qemu-vdagent channel.
- **Key config:** `<clipboard copypaste='no'/>`, `<mouse mode='server'/>`.
- **Dependencies/role:** Expected normalized representation.
- **Risks/study:** Confirms default semantics for disabled features.

### FILE: `channel-qemu-vdagent.xml`
- **Purpose:** Source baseline qemu-vdagent fixture.
- **Key config:** Same channel/graphics/virtio-serial topology.
- **Dependencies/role:** Input fixture.
- **Risks/study:** Compare with features variant to isolate only source-option diffs.

### FILE: `channel-spicevmc.x86_64-latest.args`
- **Purpose:** SPICE VMC channel mapping test.
- **Key config:** `-chardev spicevmc,name=vdagent`; virtserialport `com.redhat.spice.0`; SPICE graphics with TLS and secure channel.
- **Dependencies/role:** Validates classic SPICE agent channel translation.
- **Risks/study:** Requires SPICE stack and cert paths; transport/security flags are sensitive.

### FILE: `channel-spicevmc.x86_64-latest.xml`
- **Purpose:** Canonical XML for spicevmc channel.
- **Key config:** `<channel type='spicevmc'>` on virtio-serial; `<graphics type='spice' port/tlsPort/...><channel name='main' mode='secure'/>`; `<audio type='spice'/>`.
- **Dependencies/role:** Expected normalized output for SPICE agent + secure graphics transport.
- **Risks/study:** Coupled graphics/channel/audio configuration means partial edits can invalidate runtime topology.

