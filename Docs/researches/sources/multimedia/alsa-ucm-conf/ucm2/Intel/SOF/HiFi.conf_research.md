# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/SOF/HiFi.conf

Source group: `group-022932-e494f59c2e95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/SOF/HiFi.conf`

- **Purpose**: Dispatches Intel SOF HiFi configuration to board/codec-specific UCM profiles by matching `${CardName}` strings.
- **Important symbols/configuration**:
  - Repeated `If.<name>` blocks with `Condition { Type String; Haystack "${CardName}"; Needle "<platform codec>" }`.
  - On match, `True` pulls in:
    - `Include.main.File` to a platform profile (for example `/Intel/bytcr-rt5640/HiFi.conf`).
    - Optional `Include.init.File` for codec init sequences (`/codecs/rt5640/init.conf`, `/codecs/rt5651/init.conf`, `/codecs/rt5645/init.conf`).
  - Covered families here: Baytrail/Cherrytrail (`bytcht_*`) and Broadwell (`bdw_*`) variants.
- **Dependencies**:
  - Relies on ALSA UCM `${CardName}` runtime value.
  - Hard dependency on included target files under `/Intel/...` and `/codecs/...`.
- **Integration role**:
  - Acts as an indirection/router layer between generic SOF use case selection and hardware-specific mixer/path setup.
  - Keeps `SOF.conf` generic while moving board complexity to per-codec files.
- **Risks**:
  - String matching is brittle: card-name variation/casing/renaming can break profile selection.
  - No explicit fallback/default block if none of the needles match.
  - Missing include files or path drift will fail profile load.
- **Study notes**:
  - Map each `Needle` value to expected kernel machine-driver card names.
  - Verify each referenced include file exists and matches current tree layout.
  - Check whether any target profile requires codec `init.conf` but currently omits it.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/SOF/SOF.conf`

- **Purpose**: Defines the top-level SOF UCM card profile and exposes a single `HiFi` use case.
- **Important symbols/configuration**:
  - `Syntax 4`: declares UCM syntax version.
  - `SectionUseCase."HiFi"` points to `/Intel/SOF/HiFi.conf` with comment `"Play HiFi quality Music"`.
  - Global includes:
    - `Include.card-init.File "/lib/card-init.conf"`
    - `Include.ctl-remap.File "/lib/ctl-remap.conf"`
- **Dependencies**:
  - Depends directly on `/Intel/SOF/HiFi.conf`.
  - Depends on shared library includes under `/lib/` for card initialization and control remapping behavior.
- **Integration role**:
  - Entry-point card manifest for SOF in UCM2.
  - Delegates hardware routing to `HiFi.conf`, and shared bootstrapping/remap logic to lib includes.
- **Risks**:
  - If only `HiFi` is defined, no alternate use cases (voice/low-power/etc.) are available from this card definition.
  - Breakage in shared `/lib/*.conf` propagates to all cards importing them.
- **Study notes**:
  - Confirm effective include order (`card-init`/`ctl-remap` vs use-case load) in UCM parser behavior.
  - Compare with non-SOF Intel card top-level configs to identify missing use cases or shared conventions.

