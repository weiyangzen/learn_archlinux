# Research: `sources/base-system/bluez/monitor/jlink.c`

## Purpose
Implements optional SEGGER J-Link RTT input support for `btmon` by dynamically loading `libjlinkarm`, connecting to a target, selecting an RTT up-buffer, and reading bytes from it.

## Important symbols/config
- `jlink_so_name[]`: hardcoded shared-library search paths.
- `struct jlink`: function-pointer table populated via `dlsym`.
- `jlink_init()`: loads library and resolves required symbols.
- `jlink_connect(char *cfg)`: parses `<device>,[serial],[interface],[speed]` and opens target.
- `jlink_start_rtt(char *cfg)`: optional RTT CB search range/name setup and up-buffer selection.
- `jlink_rtt_read(void *buf, size_t size)`: pulls bytes from selected RTT channel.
- `struct rtt_desc rtt_desc`: selected RTT buffer descriptor.

## Dependencies
- System: `dlopen/dlsym/dlclose`, `errno`, libc string/stdio utilities.
- External runtime library: SEGGER `libjlinkarm`.
- Local header: [`jlink.h`](/Users/wangweiyang/GitHub/learn_archlinux/sources/base-system/bluez/monitor/jlink.h).

## Integration role
Used by monitor control path (through `control_rtt(...)` from other monitor modules) to treat RTT output as a packet source alternative to kernel/tty readers.

## Risks
- Runtime-only linking: missing/ABI-incompatible `libjlinkarm` fails at startup.
- `jlink_connect` and `jlink_start_rtt` mutate input strings via `strtok`, so callers must pass writable buffers.
- Hardcoded interface parsing currently accepts only `swd`; configuration flexibility is limited.
- Error recovery is partial (e.g., failed command after open can leave session state in probe/target).

## Study notes
- RTT buffer discovery loops until `GET_NUM_BUF` stops returning negative; this is a polling wait.
- For user troubleshooting, key checkpoints are: symbol resolution, `device=` command, `TIF` selection, RTT `GET_DESC` name match.

