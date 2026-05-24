# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/acp-dmic/init.conf

Source group: `group-023063-ec574966c4bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/acp-dmic/init.conf`

### Purpose
Defines an ALSA UCM2 initialization macro for the `acp-dmic` codec profile that creates and wires a microphone LED control at startup.

### Important symbols / configuration
- `Macro [ ... ]`: UCM macro block executed as part of profile init.
- `CtlNew`:
  - `name='Mic ACP LED Capture Switch'`
  - `type=bool,count=1`
  - `off` default state
  - Creates a boolean mixer/control element representing mic LED capture state.
- `SetLED`:
  - `LED="mic"`
  - `Action="attach"`
  - `CtlId="Mic ACP LED Capture Switch"`
  - Attaches the created control to the system mic LED trigger mapping.

### Dependencies
- ALSA UCM2 parser/support for `CtlNew` and `SetLED` directives.
- Kernel/userspace LED integration exposing a `mic` LED endpoint.
- Control namespace must allow creating `Mic ACP LED Capture Switch` without collision.

### Integration role
This file is a small, hardware-profile-specific init hook enabling privacy LED behavior for ACP digital microphone paths. It bridges ALSA control state and LED state so mic activity/switch semantics can drive the microphone indicator consistently.

### Risks / edge cases
- If `LED="mic"` is unavailable, LED attach may no-op or error depending on runtime handling.
- Control name conflicts could break attach or create duplicate semantics across profiles.
- Default `off` may leave LED detached/inactive until higher-level policy toggles the control.

### Study notes
- Validate where this macro is invoked in the parent UCM profile sequence (`Init`/`BootSequence` context).
- Compare with other codec `init.conf` files to confirm naming conventions for LED controls.
- Check runtime behavior with `amixer`/`alsactl` to verify control creation and LED linkage.

