# Research: sources/multimedia/alsa-utils/seq/aseqnet/README.aseqnet

Source group: `group-023242-375a5519d919`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/seq/aseqnet/Makefile.am`

- **Purpose**: Build and install the `aseqnet` utility and its man page within `alsa-utils`.
- **Important symbols/config**
  - `AM_CPPFLAGS = -I$(top_srcdir)/include`: pulls shared project headers.
  - `bin_PROGRAMS = aseqnet`, `aseqnet_SOURCES = aseqnet.c`: single-binary target.
  - `aseqnet_LDADD = $(INTLLIBS)`: links gettext/i18n support.
  - `man_MANS = aseqnet.1`, `EXTRA_DIST = README.aseqnet aseqnet.1`: docs distributed and installed.
- **Dependencies**: Automake toolchain, project-wide `INTLLIBS`, ALSA deps resolved elsewhere.
- **Integration role**: Minimal packaging glue; exposes `aseqnet` as a shipped CLI + documentation artifact.
- **Risks**
  - No explicit ALSA/system libs listed here; relies on higher-level build system correctness.
- **Study notes**: Good entry point for confirming install footprint and whether docs are kept in sync with code flags.

## `sources/multimedia/alsa-utils/seq/aseqnet/README.aseqnet`

- **Purpose**: User-oriented behavior guide for `aseqnet` server/client bridging ALSA sequencer events over TCP.
- **Important symbols/config**
  - Default TCP port `40002`.
  - Core modes: server (`aseqnet`) and client (`aseqnet hostA`).
  - Key options documented: `-p`, `-s`, `-d`, `-n`, `-v`.
  - Operational constraint: one connection from a given client to server; server can have multiple clients.
- **Dependencies**: ALSA sequencer running on both hosts; companion tools `aconnect` and `pmidi`.
- **Integration role**: Explains workflow across ALSA clients/ports and demonstrates end-to-end remote MIDI routing.
- **Risks**
  - Describes plain network transport with no authentication/encryption.
  - Mentions shutdown ordering (clients before server), indicating fragile lifecycle handling.
- **Study notes**: Compare with code for drift: README lacks newer flags like `-6`/`-i` present in source.

## `sources/multimedia/alsa-utils/seq/aseqnet/aseqnet.1`

- **Purpose**: Installed man page for CLI usage and network sequencing behavior.
- **Important symbols/config**
  - Synopsis: `aseqnet [remotehost]`.
  - Options: `-p`, `-s`, `-d`, `-n`, `-v`.
  - Example topology and `aconnect`/`pmidi` integration documented.
- **Dependencies**: ALSA sequencer subsystem and related tools via `SEE ALSO`.
- **Integration role**: Primary packaged runtime reference for users and distro docs.
- **Risks**
  - Option list appears behind source: no `-6` (IPv6) or `-i` (event info logging), creating documentation mismatch.
- **Study notes**: Manpage maintenance gap is a likely recurring source-quality issue in legacy utils.

## `sources/multimedia/alsa-utils/seq/aseqnet/aseqnet.c`

- **Purpose**: Implements bidirectional ALSA sequencer event forwarding across TCP in server or client mode.
- **Important symbols/config**
  - Constants: `DEFAULT_PORT "40002"`, `MAX_BUF_EVENTS 200`, `MAX_CONNECTION 10`, `EVENT_PACKET_SIZE 32`.
  - Global state: sequencer handle/pollfd arrays, socket descriptors (`sockfd`, `netfd[]`), mode flags (`server_mode`, `ipv6`, `verbose`, `info`).
  - CLI options (`getopt_long`): `-6`, `-p`, `-s`, `-d`, `-n`, `-v`, `-i`.
  - Core functions:
    - Init: `init_buf`, `init_seq`, `init_server`, `init_client`, `init_pollfds`
    - Loop: `do_loop` with `poll()`
    - Data path: `copy_local_to_remote`, `copy_remote_to_local`, `flush_writebuf`
- **Dependencies**
  - ALSA sequencer API (`alsa/asoundlib.h`).
  - POSIX networking (`socket`, `bind`, `listen`, `accept`, `connect`, `getaddrinfo`).
  - i18n (`gettext`, `ENABLE_NLS`, `INTLLIBS` linkage).
- **Integration role**
  - Acts as network bridge endpoint between ALSA ports; integrates with sequencer subscriptions (`-s`/`-d`) and standard ALSA routing (`aconnect`).
- **Risks**
  - **Framing/stream risk**: TCP is stream-based, but receiver assumes full event packet boundaries per `read()`. No robust reassembly/checks for partial or coalesced frames.
  - **Potential OOB indexing bug**: `do_loop` compacts active `netfd`s into `pollfds`, but later indexes `pollfds[netfd_ptr + i]` by raw slot index; gaps in `netfd[]` can misalign `revents`.
  - **Binary ABI/protocol fragility**: sends raw `snd_seq_event_t` memory over network; layout/endian/ABI differences across systems can break interoperability.
  - **Error handling**: many fatal `exit(1)` paths (accept failure, too many connections); limited resilience/retry.
  - **Security**: no auth/TLS; event stream is plaintext and trust-based.
  - **Doc drift**: source supports `-6`/`-i` but man/README partially omit.
- **Study notes**
  - `server_mode` is used in `init_seq()` before being set in `main`, so default client/server naming can be wrong during init.
  - Variable-length ALSA events are handled by appending payload after a fixed 32-byte header (`EVENT_PACKET_SIZE`), a custom protocol that should be validated against modern ALSA event semantics.
  - Useful follow-up: audit protocol correctness under packet fragmentation and mixed event sizes.

