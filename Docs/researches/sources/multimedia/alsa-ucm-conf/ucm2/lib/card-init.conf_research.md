# Research: sources/multimedia/alsa-ucm-conf/ucm2/lib/card-init.conf

Source group: `group-023207-5206e04e66b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/lib/card-init.conf`
- **Purpose:** Initializes a per-card state directory under `/var/lib/alsa` for later generated config fragments.
- **Important symbols/configuration:**  
  `Define.LibDir "/var/lib/alsa/card${CardNumber}.conf.d"` defines card-scoped path; `FixedBootSequence` runs two `exec` commands: remove existing dir, then recreate with mode `0755`.
- **Dependencies:** Relies on `CardNumber` variable expansion and UCM `FixedBootSequence` execution support; depends on `/bin/rm` and `/bin/mkdir`.
- **Integration role:** Acts as bootstrap/cleanup step so later library fragments can safely write deterministic per-card files into `${var:LibDir}`.
- **Risks:** Uses `rm -rf`; correctness depends on safe variable expansion. If expansion is wrong/unset, cleanup target could be unintended. Also requires filesystem write permission to `/var/lib/alsa`.
- **Study notes:** Verify who sets `CardNumber`, and confirm `FixedBootSequence` ordering relative to other `lib/*.conf` files that write into `${var:LibDir}`.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/lib/ctl-remap.conf`
- **Purpose:** Defines a generic remapped control interface (`ctl.default`) that routes to hardware control for a selected card.
- **Important symbols/configuration:**  
  `LibraryConfig.generic.Config.ctl.default` with `type remap`; `child` is `type hw`, `card $CARD`; `@args [ CARD ]` declares required card argument.  
  `FixedBootSequence` runs `cfg-save "${var:LibDir}/ctl-remap.conf:+ctl.default"` to persist this control node.
- **Dependencies:** Depends on ALSA config plugin types (`remap`, `hw`), argument passing (`$CARD`), and `${var:LibDir}` from earlier init logic.
- **Integration role:** Provides a normalized/default control endpoint while still binding to concrete hardware card controls; persisted output suggests runtime-generated include/state for the card.
- **Risks:** If `${var:LibDir}` is missing or unwritable, `cfg-save` can fail. Misbound `CARD` would redirect controls to wrong device. Persistence may retain stale mapping if card numbering changes.
- **Study notes:** Inspect how `cfg-save` output is loaded later, and whether card identity is stabilized beyond volatile card index.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/lib/generic.conf`
- **Purpose:** Exposes only raw hardware control/PCM endpoints (`ctl.hw`, `pcm.hw`) to UCM consumers.
- **Important symbols/configuration:**  
  `ctl.hw` takes `CARD` string and maps directly to `type hw`.  
  `pcm.hw` takes `CARD`, `DEV` (integer), `SUBDEV` (integer), then maps to `type hw` with explicit device/subdevice.
- **Dependencies:** Depends on ALSA `hw` plugin and correct argument typing/expansion from callers.
- **Integration role:** Serves as minimal, non-remapped hardware access layer used by UCM flows that need direct device addressing.
- **Risks:** Strictly hardware-level exposure can bypass higher-level safety/translation; incorrect device/subdevice args lead to open failures or wrong endpoint selection.
- **Study notes:** Compare call sites that use `pcm.hw` vs remapped/default paths to understand when the stack prefers direct hardware access.

