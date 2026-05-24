# Research: sources/multimedia/alsa-utils/amidi/Makefile.am

Source group: `group-023223-45e4d2653760`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-utils/amidi/Makefile.am`
- **Purpose:** Automake metadata for building and installing the `amidi` utility and its man page.
- **Important symbols/config:**
- `AM_CPPFLAGS = -I$(top_srcdir)/include` ensures project-wide headers (for example `version.h`, `aconfig.h`) are found.
- `bin_PROGRAMS = amidi` declares the CLI binary target.
- `man_MANS = amidi.1` installs the manual page.
- `EXTRA_DIST = amidi.1` guarantees the man page is included in release tarballs.
- **Dependencies:** GNU Autotools build flow; relies on parent build rules to compile `amidi.c` and link ALSA libs.
- **Integration role:** Connects this subdirectory into distro/package build/install outputs (`bin` + man section 1).
- **Risks:** Minimal; primary risk is doc/build drift if command options change but `amidi.1` is not updated.
- **Study notes:** This file is declarative only; behavior lives in `amidi.c`.

### `sources/multimedia/alsa-utils/amidi/amidi.1`
- **Purpose:** User-facing command reference for `amidi` (RawMIDI send/receive/dump workflows).
- **Important symbols/config:**
- Documents core modes: `--send`, `--send-hex`, `--receive`, `--dump`.
- Documents filtering controls: `--active-sensing`, `--clock`.
- Documents receive timeout and SysEx pacing (`--timeout`, `--sysex-interval`).
- Includes examples for hardware ports, virtual port dump, and SysEx use cases.
- **Dependencies:** ALSA RawMIDI naming/config ecosystem (`/usr/share/alsa/alsa.conf`, `/etc/asound.conf`, `~/.asoundrc`); related tools `aplaymidi` and `arecordmidi`.
- **Integration role:** Operational contract for users and packagers; explains raw MIDI vs `.mid` boundary.
- **Risks:**
- Appears out of sync with code: `amidi.c` supports `-T/--timestamp` and `raw` clock source (conditionally), but this man page text does not document timestamp option.
- **Study notes:** Good source for expected CLI semantics and filtering defaults (FE/F8 ignored unless opted in).

### `sources/multimedia/alsa-utils/amidi/amidi.c`
- **Purpose:** Implements `amidi` CLI for ALSA RawMIDI device discovery, config inspection, MIDI send/receive, and hex dump formatting.
- **Important symbols/config:**
- Global mode flags/options: `do_device_list`, `do_rawmidi_list`, `port_name`, `send_file_name`, `receive_file_name`, `send_hex`, `dump`, `timeout`, `sysex_interval`, `list_all`.
- Option parsing via `getopt_long` with short string `hVlxLp:s:r:S::dt:aci:T:` (`-S` optional arg, `-T` timestamp clock type).
- Device/config listing: `device_list()`, `rawmidi_list()`, `list_device()`.
- Data ingest: `load_file()` (rejects SMF by `MThd` magic), `parse_data()` (hex parsing).
- Send path: `snd_rawmidi_write()` or `send_midi_interleaved()` for SysEx pacing.
- Receive path: `poll()` + ALSA descriptors + optional `timerfd` inactivity timeout; filtering of clock/sensing bytes; optional file write and formatted dump via `print_byte()`.
- **Dependencies:**
- ALSA userspace API (`alsa/asoundlib.h`, rawmidi/control/config/output interfaces).
- Linux-specific timing/event APIs (`timerfd`, `poll`, `clock_gettime`, `signal`).
- Build-provided headers/macros (`aconfig.h`, `version.h`, MIDI command macros).
- **Integration role:** Standalone CLI in alsa-utils suite; interoperates with ALSA configuration and physical/virtual RawMIDI endpoints.
- **Risks:**
- Docs drift: timestamp option exists in code but not in provided man page.
- `load_file()` compares `read()` result to `off_t length` directly; very large files and short reads are not robustly handled.
- `parse_data()` allocates by `strlen(send_hex)` and packs bytes into `char`; functional here but type-signedness could be surprising on some platforms.
- Some error reporting uses `snd_strerror(errno)` where ALSA error code variable would be clearer (`snd_rawmidi_poll_descriptors_revents` path).
- **Study notes:**
- Filtering logic defaults to dropping MIDI `F8` and `FE`; `-a/-c` re-enable capture/dump.
- `--sysex-interval` implementation waits for output buffer availability then delays between SysEx chunks split on `0xF7`.
- Receive loop resets inactivity timer after successful reads, enabling “stop after quiet period” behavior.

