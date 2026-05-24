# Research: sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/cc_sys_includes.sh

Source group: `group-026315-18d4cec581cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/bitmap.h`
- **Purpose:** Tiny bitmap utility header for eBPF-side matching logic (used by `raw.c`).
- **Important symbols/config:** `BITS_PER_LONG=64`, `BITS_TO_LONG`, `DECLARE_BITMAP`, `bitmap_zero`, `bitmap_fill`, `bitmap_set/clear/test`.
- **Dependencies:** Pure C macros/inlines; no external headers required.
- **Integration role:** Lets decoder state track per-pattern match status compactly (`nomatch` bitset for up to 1024 patterns).
- **Risks:** `1 << (...)` uses `int` literal; shifting near 63 on 64-bit intent is fragile (should be `1UL`). Assumes `unsigned long` width matches `BITS_PER_LONG`.
- **Study notes:** Good example of verifier-friendly, loop-bounded helpers for BPF programs.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/bpf_helpers.h`
- **Purpose:** Local BPF helper shim: section macro, helper function pointers, map metadata struct, arch-specific register access macros.
- **Important symbols/config:** `SEC(NAME)`, many `bpf_*` helper bindings, `struct bpf_map_def`, `BPF_ANNOTATE_KV_PAIR`, `PT_REGS_*`, `BPF_KPROBE_READ_RET_IP`.
- **Dependencies:** Linux BPF UAPI types/constants (`BPF_FUNC_*`, `__u32`, `struct bpf_fib_lookup`, etc.), compiler target macros.
- **Integration role:** Shared foundation for all protocol decoder `.c` programs; enables map declarations and kernel helper calls from C.
- **Risks:** Header mirrors kernel/libbpf-era helper sets; drift against newer kernels/libbpf conventions is possible. Arch macro typo-like naming (`s930x`) appears intentional in-file but easy to misuse.
- **Study notes:** This is a vendored compatibility header pattern common in standalone BPF projects.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/cc_sys_includes.sh`
- **Purpose:** Extract compiler default system include paths and convert them to `-idirafter ...` flags.
- **Important symbols/config:** `LC_ALL=C "$@" -v -E -`, `sed` range from “search starts here” to “End of search list.”
- **Dependencies:** POSIX shell, compiler that prints include search list with `-v`, `sed`.
- **Integration role:** Build-time portability fix so BPF compile can find distro/arch-specific headers.
- **Risks:** Output format is compiler-dependent; non-GCC/Clang variants may break parsing.
- **Study notes:** `-idirafter` intentionally avoids overriding normal include precedence.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/grundig.c`
- **Purpose:** eBPF decoder for Grundig IR timing protocol.
- **Important symbols/config:** FSM states (`STATE_*`), tunables (`header_pulse`, `header_space`, `leader_pulse`) via relocation trick `BPF_PARAM`.
- **Dependencies:** `linux/lirc.h`, `linux/bpf.h`, `bpf_helpers.h`; map `decoder_state_map`.
- **Integration role:** Attached as `SEC("lirc_mode2/grundig")`; consumes LIRC mode2 pulse/space events and emits `bpf_rc_keydown(..., protocol 0x40, ...)`.
- **Risks:** Strict timing windows and fixed 16-bit expectation; noisy remotes may reset frequently. Quartile mapping (`t` to bits) is non-obvious and protocol-specific.
- **Study notes:** Good reference for 2-bit symbol decoding from pulse+space duration pairs.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/imon_rsc.c`
- **Purpose:** Decoder for iMON RSC pointer-like IR events.
- **Important symbols/config:** FSM with pulse/space phases; single tunable `margin`; nibble-to-(x,y) motion lookup.
- **Dependencies:** Same LIRC/BPF helper stack; uses `bpf_rc_pointer_rel`.
- **Integration role:** `SEC("lirc_mode2/imon_rsc")`; interprets short bitstream then emits relative pointer movement instead of key code.
- **Risks:** Accepts only 4 or 5 collected bits before terminator; malformed frames drop silently. Motion mapping table is magic-number heavy.
- **Study notes:** Distinct from key decoders: output path is pointer motion helper, not `keydown`.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/manchester.c`
- **Purpose:** Generic Manchester decoder (e.g., RC5-like families) with configurable timing and frame layout.
- **Important symbols/config:** Many tunables (`zero_*`, `one_*`, `toggle_bit`, `bits`, `scancode_mask`, `rc_protocol`), `emitBit()` helper, FSM (`STATE_HEADER/START/MID*`).
- **Dependencies:** Standard LIRC/BPF includes and map state.
- **Integration role:** `SEC("lirc_mode2/manchester")`; generic reusable decoder driven by relocated parameters from keymap config.
- **Risks:** End-of-function rule `if (newState == s->state) s->state = STATE_INACTIVE` is aggressive; any non-transition aborts frame. Bit-width and mask config errors can corrupt toggle/scancode extraction.
- **Study notes:** Most configurable decoder here; useful template for protocol families sharing encoding but differing constants.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/meson.build`
- **Purpose:** Build script to compile protocol `.c` files into installable BPF objects.
- **Important symbols/config:** `bpf_protocols_files` list, `run_command('cc_sys_includes.sh', cc.cmd_array())`, `custom_target(... prog_bpf ... -D__linux__ -fno-stack-protector -O2 -c ...)`.
- **Dependencies:** Meson, configured `prog_bpf`, compiler toolchain, shell helper script.
- **Integration role:** Produces per-protocol `.o` artifacts installed under `.../rc_keymaps/protocols`.
- **Risks:** Protocol list is static; new decoder files require manual list update. Build flags are minimal and may hide warnings.
- **Study notes:** Central manifest for which protocol decoders are shipped.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/pulse_distance.c`
- **Purpose:** Configurable pulse-distance decoder (bit value from **space** length).
- **Important symbols/config:** Tunables for header/repeat/bit/trailer timing, bit count, `reverse`, `header_optional`, `rc_protocol`.
- **Dependencies:** LIRC/BPF helpers; per-decoder map state.
- **Integration role:** `SEC("lirc_mode2/pulse_distance")`; emits `bpf_rc_keydown` or `bpf_rc_repeat`.
- **Risks:** Optional header mode can increase false positives in noisy streams. Repeat handling depends on distinct repeat pulse/space config.
- **Study notes:** Compare with `pulse_length.c`: same skeleton, opposite bit-encoding dimension.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/pulse_length.c`
- **Purpose:** Configurable pulse-length decoder (bit value from **pulse** length).
- **Important symbols/config:** Similar tunables to pulse-distance but uses `bit_0_pulse`/`bit_1_pulse` and inter-bit `bit_space`.
- **Dependencies:** Same shared BPF/LIRC infrastructure.
- **Integration role:** `SEC("lirc_mode2/pulse_length")`; decodes and emits keydown/repeat.
- **Risks:** Trailer repeat requires `trailer_pulse` match; default `0` makes repeat behavior config-sensitive. Header optional mode shares same false-positive risk class.
- **Study notes:** Good paired study with pulse-distance to see protocol abstraction via timing parameterization.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/raw.c`
- **Purpose:** Generic raw-pattern matcher against preloaded pulse/space sequences.
- **Important symbols/config:** `MAX_PATTERNS=1024`, `raw_map`, `decoder_state.pos`, `nomatch` bitmap, tunables `margin`, `trail_space`, `max_length`, `rc_protocol`.
- **Dependencies:** `bitmap.h`, BPF maps/helpers, externally loaded pattern data from `ir-keytable`.
- **Integration role:** `SEC("lirc_mode2/raw")`; iterates patterns each event, marks mismatches, emits scancode on end-of-pattern at frame boundary.
- **Risks:** O(`MAX_PATTERNS`) per event, intentionally noted as unoptimized; can be expensive. Matching relies on proper `trail_space` and `max_length` provisioning.
- **Study notes:** Contains explicit future optimization ideas (next-clear-bit, precompiled state machine).

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/rc_mm.c`
- **Purpose:** RC-MM decoder (2 bits per symbol via space duration buckets).
- **Important symbols/config:** Timing tunables for header, bit pulse and 4 space bins, trailer, bit count, protocol; `BPF_PARAM` relocation usage.
- **Dependencies:** Standard BPF/LIRC stack.
- **Integration role:** `SEC("lirc_mode2/rc_mm")`; emits `bpf_rc_keydown(... rc_protocol=65 default ...)`.
- **Risks:** `s->count >= bits` allows non-multiple-of-2 `bits` config but semantics are 2-bit symbols; misconfiguration can truncate/overread conceptual frame.
- **Study notes:** Clear example of quaternary symbol decoding in compact FSM.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/samsung36.c`
- **Purpose:** Decoder for Samsung36 (36-bit with special mid-frame marker behavior).
- **Important symbols/config:** `margin`, `rc_protocol`; hardcoded timings (4500 header, 500/1600 bits, 4450 marker).
- **Dependencies:** Shared LIRC/BPF utilities and state map.
- **Integration role:** `SEC("lirc_mode2/samsung36")`; parses 37 counted spaces (including marker position logic), then emits keydown.
- **Risks:** Hardcoded constants reduce flexibility versus other configurable decoders. Marker check at count 17 is critical; timing jitter here causes frame drop.
- **Study notes:** Protocol-specific exception handling (marker not true payload bit) is the key logic.

## `sources/multimedia/v4l-utils/utils/keytable/bpf_protocols/xbox-dvd.c`
- **Purpose:** Decoder for Xbox DVD remote protocol.
- **Important symbols/config:** Header/bit/trailer tunables, `bits=24`, `rc_protocol=68`; complement check `((bits>>12) ^ (bits&0xfff)) == 0xfff`.
- **Dependencies:** Common LIRC/BPF map/helper setup.
- **Integration role:** `SEC("lirc_mode2/xbox_dvd")`; decodes 24 bits, validates upper/lower 12-bit complement, emits 12-bit scancode.
- **Risks:** Complement validation is strict; marginal timing errors discard whole frame. Protocol id default overlaps `raw.c` default (`68`), so higher-level mapping must rely on decoder section/protocol context.
- **Study notes:** Nice integrity-check pattern: decode then enforce redundancy before keydown.

