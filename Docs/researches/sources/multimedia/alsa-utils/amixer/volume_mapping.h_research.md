# Research: sources/multimedia/alsa-utils/amixer/volume_mapping.h

Source group: `group-023224-115f96e9d957`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-utils/amixer/Makefile.am`
- **Purpose:** Automake build recipe for the `amixer` binary and its man page packaging.
- **Important symbols/configuration:**  
  - `AM_CFLAGS = -D_GNU_SOURCE` enables GNU extensions.  
  - `AM_CPPFLAGS = -I$(top_srcdir)/include` pulls project-wide headers.  
  - `LDADD = -lm` links math library (`rint`, `pow`, `log10`, etc.).  
  - `bin_PROGRAMS = amixer`; sources are `amixer.c` + `volume_mapping.c`.
- **Dependencies:** ALSA headers/libraries are indirect via source files; `libm` explicitly required.
- **Integration role:** Defines deliverables (`amixer`, `amixer.1`) for the alsa-utils build/install flow.
- **Risks:** If `LDADD=-lm` is removed, volume mapping/math conversions will fail at link time.
- **Study notes:** `volume_mapping.c` is built into `amixer` directly (not a shared helper lib).

## FILE: `sources/multimedia/alsa-utils/amixer/amixer.1`
- **Purpose:** User-facing CLI contract for `amixer` commands/options.
- **Important symbols/configuration:** Documents command groups (`sset/sget`, `cset/cget`, `events/sevents`), control ID syntax, and volume formats (`%`, `dB`, raw, `+/-` deltas).
- **Dependencies:** Man-page reflects ALSA control/mixer model (simple controls vs card controls).
- **Integration role:** Canonical usage reference; aligns with parser behavior in `amixer.c` (including `--stdin`, `-R`, `-M`).
- **Risks:** Potential doc/code drift over time (supported modifiers/channels/options must stay synchronized with `sset_channels()` and getopt table).
- **Study notes:** Examples reveal intended semantics: stream/channel modifiers precede values; single-command `--stdin` batch mode is write-oriented.

## FILE: `sources/multimedia/alsa-utils/amixer/amixer.c`
- **Purpose:** Full implementation of the `amixer` CLI: query, set, inspect, and monitor ALSA mixer/control state.
- **Important symbols/configuration:**  
  - Global runtime flags: `quiet`, `debugflag`, `no_check`, `ignore_error`, `smixer_level`, `std_vol_type`, `card`.  
  - Command entry points: `info`, `controls`, `selems`, `cset`, `sset`, `events`, `sevents`, `exec_stdin`.  
  - Volume abstraction: `vol_ops` (`VOL_RAW`, `VOL_DB`, `VOL_MAP`) with per-direction ops (playback/capture).  
  - Parsing helpers: `parse_simple_id`, `split_line`, `set_volume_simple`, channel/direction masks.
- **Dependencies:** Heavy ALSA API usage (`snd_ctl_*`, `snd_hctl_*`, `snd_mixer_*`), plus mapped-volume helpers from `volume_mapping.h`; math/string/ctype/poll/assert libc features.
- **Integration role:** Main executable logic wired to CLI options and subcommands; bridges user syntax to ALSA control transactions.
- **Risks:**  
  - Fixed buffers (`buf[256]` in stdin parser, `buf[128]` for simple IDs) can truncate long input semantics.  
  - `events`/`sevents` are intentional infinite loops; no graceful termination path beyond external signal.  
  - Error policy differs by mode (`ignore_error` in stdin mode silently skips failures).  
  - Unknown command path returns success (`retval = 0`), which may hide misuse in scripts.  
  - TLV read uses fixed 4096-byte buffer; large TLVs may be truncated/fail.
- **Study notes:** Start from `main()` dispatch, then `sset()/cset()` write paths, then `vol_ops` + mapped-volume conversion for `%` behavior differences under `-R/-M`.

## FILE: `sources/multimedia/alsa-utils/amixer/amixer.h`
- **Purpose:** Minimal local header for `amixer`; currently only imports version definitions.
- **Important symbols/configuration:** Includes `../include/version.h` for `SND_UTIL_VERSION_STR` used by `-v`.
- **Dependencies:** Build-time project include tree.
- **Integration role:** Central place for shared amixer-specific declarations (currently tiny).
- **Risks:** Very thin abstraction; most interfaces remain file-local in `amixer.c`.
- **Study notes:** Good indicator that `amixer.c` is largely self-contained.

## FILE: `sources/multimedia/alsa-utils/amixer/go`
- **Purpose:** Developer convenience launcher for running local `amixer` against a custom alsa-lib build.
- **Important symbols/configuration:** Sets `ALSA_MIXER_SIMPLE_MODULES`, `ALSA_MIXER_SIMPLE`, `ALSA_MIXER_SIMPLE_MPYTHON`, `LD_PRELOAD`, optional `gdb --args`.
- **Dependencies:** Assumes specific `$HOME/hg/alsa-lib/...` layout and locally built `libasound.so`.
- **Integration role:** Not production/runtime code; used for local debugging and integration testing.
- **Risks:** Hardcoded paths are environment-specific and likely stale outside original developer setup.
- **Study notes:** Useful for reproducing mixer-abstraction behavior changes without system-wide ALSA replacement.

## FILE: `sources/multimedia/alsa-utils/amixer/volume_mapping.c`
- **Purpose:** Implements psychoacoustically oriented mapping between ALSA control values and normalized `[0..1]` volume space.
- **Important symbols/configuration:**  
  - `MAX_LINEAR_DB_SCALE = 24` dB threshold for linear-in-dB mapping.  
  - Core APIs: `get_normalized_*_volume`, `set_normalized_*_volume`.  
  - Direction-dispatch tables (`get_dB_range`, `get_raw_range`, `get_dB`, `set_dB`, etc.) unify playback/capture logic.
- **Dependencies:** ALSA simple mixer APIs and `libm` (`pow`, `log10`, `ceil`, `floor`, `lrint`).
- **Integration role:** Backing implementation for `amixer -M` mapped-volume behavior (called via `amixer.c` `VOL_MAP` handlers).
- **Risks:**  
  - Getter failures collapse to `0` normalized value, potentially indistinguishable from valid mute/min states.  
  - Setter does not explicitly clamp `volume` to `[0,1]`; relies on downstream behavior/range handling.  
  - Mapping behavior varies by dB metadata availability, so cross-device consistency is limited by driver quality.
- **Study notes:** Algorithm choice: linear raw fallback (no dB info), linear dB for small ranges, logarithmic curve for wider ranges to approximate human loudness perception.

## FILE: `sources/multimedia/alsa-utils/amixer/volume_mapping.h`
- **Purpose:** Public interface for normalized volume conversion helpers used by `amixer`.
- **Important symbols/configuration:** Declares four functions for playback/capture get/set normalized volume.
- **Dependencies:** ALSA type definitions via `<alsa/asoundlib.h>`.
- **Integration role:** Contract boundary between `amixer.c` command logic and mapping math implementation.
- **Risks:** Interface does not encode valid input range (`double volume` expected near `[0,1]`) or error semantics in docs.
- **Study notes:** Small API surface makes it easy to reuse in other mixer UIs/tools if semantics are documented externally.

