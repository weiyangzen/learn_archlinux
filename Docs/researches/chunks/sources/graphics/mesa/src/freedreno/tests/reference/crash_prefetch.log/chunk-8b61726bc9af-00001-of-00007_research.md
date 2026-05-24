### Chunk Notes: `sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log` (bytes `0-262144`)

#### Purpose
This chunk is a **reference GPU crash/hang snapshot** for freedreno (A6xx) captured during a Vulkan CTS run (`deqp-vk`, test case `dEQP-VK.renderpass2...roll.46`). It records kernel/driver state, ringbuffer and BO mappings, GMU HFI exchanges, full register dumps, CP indexed state, and shader block memory.

#### Important symbols / configuration seen
- Environment:
  - `kernel: 5.19.0-rc6+`, `module: msm`, `comm: deqp-vk`
  - `chip_id=0x6010800`, `revision: 618 (6.1.8.0)` (A6xx family)
- Queue progress:
  - Ring `id 0`: `last-fence 252991`, `retired-fence 252990` (one in-flight fence)
  - CP RB pointers eventually equal (`CP_RB_RPTR == CP_RB_WPTR == 0x53`) despite many busy bits
- GMU/HFI protocol traces:
  - `H2F_MSG_INIT`, `FW_VERSION`, `PERF_TABLE`, `BW_TABLE`, `TEST`
  - Matching `F2H_MSG_ACK` messages
- Crash-state registers:
  - `RBBM_STATUS` shows many busy units (`CP_BUSY`, `RB_BUSY`, `UCHE_BUSY`, etc.)
  - `CP_SQE_STAT`: `PC=0x0deb`, packet `CP_DRAW_INDX_OFFSET`
  - `CP_IB1_BASE` nonzero and `CP_IB1_REM_SIZE` substantial; `IB2_REM_SIZE=0`
- Sentinel/poison patterns:
  - Many `deadbeef`, `deafbead`, and `babeface` values in GMU/SP/HLSQ/shader areas
  - Indicates intentionally marked invalid/unknown/unreadable regions in crash capture
- State machine/event traces:
  - `CP_MEMPOOL` cluster logs show repeated `CP_EVENT_START/END` and flush/invalidate transitions (state IDs `0x20`..`0x26`)
  - RB MRT setup for multiple color formats and CCU flush event commands

#### Dependencies
- Depends on:
  - Linux `msm`/KGSL-style crash-dump support
  - Freedreno A6xx register decode tables and packet decoders
  - GMU firmware/HFI message format knowledge
- Practical consumers:
  - Mesa freedreno test/reference comparison tooling
  - Driver debugging scripts and manual triage workflows

#### Integration role
This file is a **golden/reference artifact** in `tests/reference`, used to:
- preserve a known crash signature,
- validate dump format stability,
- support regressions in prefetch/crash handling and decode tooling.

#### Risks / caveats
- Highly hardware + firmware + kernel specific; values are not portable.
- Large portions are volatile (addresses, counters, perf counters), so strict byte-equality is brittle unless masked.
- This is only chunk 1/7; root-cause context may be in later sections (fault decode, additional blocks).
- Sentinel-filled regions can be misread as real state if not treated as invalid placeholders.

#### Study notes
- Start triage from `CP_SQE_STAT PC=0x0deb` and correlate with `CP_UCODE_DBG_DATA` instruction stream.
- Use event/state IDs (`0x20`..`0x26`) to reconstruct the last flush/invalidate sequence.
- Separate deterministic config (formats, control bits, HFI table structure) from nondeterministic telemetry (addresses/counters).
- Track all `deadbeef/deafbead/babeface` fields as “unknown/poisoned” during automated analysis.
