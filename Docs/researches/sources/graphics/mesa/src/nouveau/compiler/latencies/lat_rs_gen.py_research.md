# Research: sources/graphics/mesa/src/nouveau/compiler/latencies/lat_rs_gen.py

Source group: `group-021654-a4850b7bb222`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/nouveau/compiler/latencies/lat_rs_gen.py](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/compiler/latencies/lat_rs_gen.py)
- **Purpose**: Generates Rust latency lookup code from CSV latency tables (`raw/war/waw`) for register classes (`reg`, `ureg`, `pred`, `upred`), parameterized by SM version.
- **Important symbols/configuration**:
  - `TEMPLATE_RS`: Mako template emitting enums + per-latency-category functions.
  - `to_camel()`: snake_case -> CamelCase helper, prefixes `_` when first char would be numeric.
  - Data model classes: `Fld`, `Header`, `Fields`, `Category`.
  - `Header.latcat` maps operand roles (`raw`: writer/reader, `war`: reader/writer, `waw`: writer1/writer2).
  - CLI: `-p/--import-path`, `--out-rs`, `--sm`, positional CSV files.
  - Uses `util.write_template_rs(...)` from injected import path.
- **Dependencies**: `mako`, `csv`, `argparse`, Mesa-local `util` module, CSV naming convention `<regfile>_<latcat>.csv`.
- **Integration role**: Build-time codegen stage in Mesa nouveau compiler; transforms latency tables into Rust code consumed by the Rust static library for latency logic.
- **Risks**:
  - Template variable typo: `has_non` initialized but `has_none` checked/assigned, likely brittle or render-failure-prone.
  - `Fld` sets `scoreboard` only in some branches; possible missing attribute if later consumed.
  - `args.csv_files[0]` assumes append/nargs shape and at least one group; fragile CLI contract.
  - `to_camel` can fail on empty strings (`result[0]` access).
  - `emit_cats`/`emit_sm` appear unused in current `main`, suggesting stale paths.
- **Study notes**: Verify expected generated Rust for one SM target and inspect whether `"none"`, `"+"`, and `" & sb"` CSV encodings match runtime behavior expectations.

## [sources/graphics/mesa/src/nouveau/compiler/latencies/lib_rs_gen.py](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/compiler/latencies/lib_rs_gen.py)
- **Purpose**: Generates `lib.rs` that declares `pub mod <sm>;` entries for generated SM-specific Rust modules.
- **Important symbols/configuration**:
  - `TEMPLATE_RS`: simple module declaration template.
  - CLI: `-p/--import-path`, `--out-rs`, positional `mods`.
  - Calls `util.write_template_rs(args.out_rs, TEMPLATE_RS, dict(mods=args.mods[0]))`.
- **Dependencies**: `mako.template.Template`, `argparse`, Mesa-local `util`.
- **Integration role**: Aggregates per-SM generated Rust files into a single crate root for the latency static library.
- **Risks**:
  - Same `nargs='*'` + `action='append'` pattern means `args.mods[0]` assumption; brittle if invocation shape changes.
  - No validation/sanitization of module names (assumes Meson passes valid identifiers).
- **Study notes**: Minimal script; correctness mostly depends on Meson invocation and stable module key ordering.

## [sources/graphics/mesa/src/nouveau/compiler/latencies/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/compiler/latencies/meson.build)
- **Purpose**: Declares latency CSV inputs, codegen targets, and Rust static library build wiring.
- **Important symbols/configuration**:
  - `_nak_lat_sm100_files`: explicit CSV manifest for `pred/reg/upred/ureg` × `raw/war/waw`.
  - `_nak_lat_sms`: map of SM name to CSV list (currently only `sm100`).
  - `_lat_rs_generated`: `custom_target` loop invoking `lat_rs_gen.py` per SM.
  - `_nak_latencies_lib_rs`: `custom_target` invoking `lib_rs_gen.py` with `_nak_lat_sms.keys()`.
  - Final artifact: `static_library('nak_latencies', ..., rust_abi: 'rust')`.
- **Dependencies**: Meson `prog_python`, `nouveau_util_py_path`, `nouveau_util_py`, Rust toolchain integration (`rust_global_args`).
- **Integration role**: Central orchestrator connecting CSV data -> generated Rust (`sm*.rs`, `lib.rs`) -> compiled static Rust library used by nouveau compiler stack.
- **Risks**:
  - Coverage limited to `sm100`; adding new SMs requires manifest updates or generation strategy changes.
  - Build correctness depends on CSV naming/layout conventions matching Python parser assumptions.
  - Passing `_nak_lat_sms.keys()` relies on Meson object behavior/order for module list emission.
- **Study notes**: When extending to new architectures, this file is the first integration point; validate both target creation and Rust module exposure path.

