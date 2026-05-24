# Research: sources/multimedia/sof/tools/topology/topology1/platform/amd/acp.m4

Source group: `group-026187-c9add17b1613`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/topology/topology1/platform/amd/acp.m4`

### Purpose
Platform-specific SOF topology macro definitions for AMD ACP, mainly setting scheduler MIPS budgets for different pipeline classes (LL PCM, DAI IRQ-driven, media, DMIC media, tone generator).

### Important symbols / configuration
- `include(\`memory.m4')`
  - Pulls shared macro/config context used by topology generation.
- `W_VENDORTUPLES(..., sof_sched_tokens, LIST(... SOF_TKN_SCHED_MIPS "..."))`
  - Defines vendor tuple token payloads for scheduler configuration.
- `W_DATA(name, tokens)`
  - Emits data objects from the tuple sets for later topology use.
- Defined schedule data objects:
  - `pipe_ll_schedule_plat` with `SOF_TKN_SCHED_MIPS "50000"`
  - `pipe_dai_schedule_plat` with `SOF_TKN_SCHED_MIPS "5000"` (defined twice in file)
  - `pipe_media_schedule_plat` with `SOF_TKN_SCHED_MIPS "5000"`
  - `pipe_media_schedule_plat_dmic` with `SOF_TKN_SCHED_MIPS "5000"`
  - `pipe_tone_schedule_plat` with `SOF_TKN_SCHED_MIPS "200000"`

### Dependencies
- Macro framework from SOF topology M4 system (`W_VENDORTUPLES`, `W_DATA`, `LIST`, token namespaces like `sof_sched_tokens`).
- `memory.m4` include, likely for shared platform/topology memory-related macros or constants.
- Downstream topology templates that reference these `pipe_*_schedule_plat` objects.

### Integration role
Acts as AMD ACP platform tuning layer in topology build flow: pipeline/component definitions elsewhere can bind to these schedule data blocks to set execution budget expectations per workload type.

### Risks / notable issues
- `pipe_dai_schedule_plat_tokens` and `pipe_dai_schedule_plat` are defined twice with same value (`5000`), creating duplication and potential maintenance confusion.
- Hardcoded MIPS values may become stale across ACP generations or firmware changes if not centrally validated.
- Comments include repeated/ambiguous labels (“Media PCM Configuration”, “DAI schedule Configuration”) that may reduce clarity when editing.

### Study notes
- Track where each `pipe_*_schedule_plat` symbol is consumed to understand real runtime impact.
- Compare with other platform `.m4` files to see whether these MIPS numbers are conservative, typical, or outliers.
- Confirm whether duplicate DAI block is intentional override pattern or accidental copy-paste.

