# Research: sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp3x-alc5682-max98357/HiFi.conf

Source group: `group-022920-f5438f2b5c0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp3x-alc5682-max98357/HiFi.conf`

**Purpose**
Defines the `HiFi` UCM verb for this AMD ACP3x + ALC5682 + MAX98357 topology: baseline mixer initialization plus playback/capture device profiles (speaker, headphones, internal mics, headset mic).

**Important symbols / configuration**
- `If.jelboz`: DMI `product_name` regex gate for `Jelboz|Jelboz360|Shuboz`; sets `volume` to `3` for matched models, otherwise `2`.
- `SectionVerb.EnableSequence`: core codec routing/init, including:
  - disabling headphone and DAC path defaults,
  - enabling ADC/capture path (`STO1 ADC Capture Switch`, RECMIX/ADC muxing),
  - setting `CBJ Boost Volume` from `${var:volume}`.
- `SectionDevice."Speaker"`:
  - `PlaybackPCM "hw:${CardId},1"`, priority `200`, toggles `Spk Switch`.
- `SectionDevice."Headphones"`:
  - `PlaybackPCM "hw:${CardId},0"`, higher priority `300`,
  - jack-aware (`JackControl "Headphone Jack"`), uses `PlaybackMixerElem "DAC1"`,
  - toggles headphone-related switches.
- `If.1mic` conditional device layout:
  - If `${var:1mic}` is set (non-empty): exposes `Mic1` (front DMIC), `Mic2` (rear DMIC), `Mic3` (headset mic jack path), with `Mic1`/`Mic2` conflict handling.
  - Else: exposes `Mic1` (internal DMIC) and `Mic2` (headset mic jack path).

**Dependencies**
- Consumes `${var:1mic}` (from top-level profile file).
- Reads runtime DMI data via `${sys:devices/virtual/dmi/id/...}`.
- Depends on ALSA controls existing with exact names (`cset` targets).
- Uses `${CardId}` supplied by UCM runtime.

**Integration role**
This is the concrete per-usecase behavior loaded by the parent card config when the machine is recognized; it maps logical endpoints (Speaker/Headphones/Mic*) onto actual mixer switches and PCM device nodes.

**Risks**
- Very fragile to control-name drift in kernel/driver/topology; any renamed/missing control breaks enable sequences.
- Hardcoded PCM indices (`0/1/2`) assume stable card PCM layout.
- DMI regex/sku-based branching can miss new variants, yielding wrong mic topology or gain.
- `CBJ Boost Volume` model split (`2` vs `3`) can under/over-gain if DMI classification is wrong.

**Study notes**
- This file is primarily policy/routing; hardware detection is delegated to the parent `.conf`.
- Capture topology distinction is mostly “dual internal mic vs single internal mic + headset jack presentation.”
- Priorities drive default endpoint choice (`Headphones` over `Speaker`, headset mic path often highest capture priority).

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/AMD/acp3x-alc5682-max98357/acp3x-alc5682-max98357.conf`

**Purpose**
Top-level UCM card selector for this platform. Detects supported ChromeOS Zork-family devices via DMI and conditionally enables `HiFi.conf`, also setting mic-topology variable `1mic`.

**Important symbols / configuration**
- `Syntax 4`: UCM syntax version.
- `Define { Found="" 1mic="" }`: sentinel vars; empty means “not set”.
- `If.zork`: requires `product_family == "Google_Zork"` before any model matching.
- `If.1mic`: matches product names (`Berknip|Dirinboz|Gumboz|Jelboz|Trembyle|Woomax`) and sets `Found=y`, `1mic=y`.
- `If.2mic`: matches (`Dalboz|Ezkinil|Jelboz360|Morphius`) and sets `Found=y`.
- `If.shuboz`: special handling by `product_sku`:
  - one SKU regex set maps to `Found=y 1mic=y`,
  - another maps to `Found=y` (implicitly 2-mic branch in `HiFi.conf`).
- `If.found`: if `Found` is non-empty, loads `SectionUseCase."HiFi"` from `HiFi.conf`.

**Dependencies**
- Linux DMI sysfs keys:
  - `product_family`, `product_name`, `product_sku`.
- `HiFi.conf` in same directory.
- UCM variable propagation into included file (`1mic` consumed there).

**Integration role**
Acts as device-identity gate and variant classifier. It prevents applying this UCM profile on non-target hardware and passes a compact variant signal (`1mic`) into the usecase implementation.

**Risks**
- Maintenance-heavy SKU regex lists; easy to become stale as new boards/SKUs ship.
- If detection misses a valid device, no `HiFi` usecase is exposed at all (`Found` stays empty).
- DMI reliability/vendor formatting changes can break string/regex matching.
- Behavior depends on implicit contract with `HiFi.conf` (`1mic` semantics).

**Study notes**
- `Found` is the hard gate for profile activation; `1mic` is a secondary topology flag.
- The split between name-based and SKU-based matching suggests ambiguous model naming for `Shuboz` requiring finer SKU disambiguation.
- Commented ChromiumOS links indicate origin/upstream lineage; good first place for diffing newer board additions.

