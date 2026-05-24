# Research: sources/multimedia/sof/tools/demo-gui/demo-gui/sof_controller_engine.py

Source group: `group-026147-724b0f7d50db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/tools/demo-gui/demo-gui/sof_controller_engine.py`
- **Purpose**: Shared backend for SOF demo UIs; detects ALSA/SOF device, scans media/config files, and executes playback/EQ/volume/record control via shell commands.
- **Important symbols/configuration**: `initialize_device()`, `execute_command()`, `scale_volume()`, `scan_for_files()`, handlers (`handle_play/pause/stop/volume/eq/record/mute`), globals (`device_string`, `volume_control`, `eq_numid`, process handles, `extra_audio_paths`).
- **Dependencies**: External tools `aplay`, `amixer`, `arecord`, `sof-ctl`; Linux signals; filesystem layout (`audios`, `eq_configs` near script).
- **Integration role**: Core control layer used by both GTK GUI and text UI; both frontends call `scan_for_files`, `scale_volume`, and `execute_command`.
- **Risks / weaknesses**:
  - `handle_mute()` mutates `is_muted`/`previous_volume` without `global` declarations, which will raise scope errors and break mute logic.
  - Heavy global mutable state makes behavior cross-coupled between commands and frontends.
  - `shell=True` with interpolated filenames/paths (`play`, `record`, `eq`, `volume`) creates command-injection and quoting risk.
  - Device/control detection relies on strict regex strings (SOF card name, master volume control name, fixed EQ control name), so portability is fragile.
  - `scan_for_files()` returns only basenames; duplicate names across directories are ambiguous.
- **Study notes**:
  - This file is the single source of runtime side effects; stabilize here first (state model, subprocess safety, path resolution).
  - Good candidate to replace globals with a controller class and to pass argv lists to subprocess APIs.

## `sources/multimedia/sof/tools/demo-gui/demo-gui/sof_demo_gui.py`
- **Purpose**: GTK3 desktop UI for playback, volume, EQ selection/application, and recording using the controller engine.
- **Important symbols/configuration**: `MyWindow`, `apply_css()`, `scan_and_populate_dropdowns()`, event handlers (`on_volume_changed`, `on_play_pause_toggled`, `on_mute_clicked`, `on_record_toggled`, `on_apply_eq_clicked`), CLI args `--audio-path` / `--config-path`.
- **Dependencies**: `gi`/GTK3 (`Gtk`, `Gdk`), local `sof_controller_engine`.
- **Integration role**: Primary graphical frontend; translates UI events into `sof_ctl.execute_command(...)`.
- **Risks / weaknesses**:
  - `initialize_device()` runs during window init; missing hardware/tools causes immediate startup failure.
  - If no WAV/EQ files found, `selected_wav_file` / `selected_eq_file` may be unset before use.
  - EQ apply path is rebuilt only under local `eq_configs`; scanned extra config paths are not used at apply time.
  - Mute is implemented in UI (volume slider set to 0) rather than engine mute command; state can diverge from backend mute model.
  - Recording filenames are sequential per session from `recording_1.wav`; restart can overwrite old files.
- **Study notes**:
  - Frontend is thin and event-driven; most correctness issues come from assumptions about engine state and file-path provenance.

## `sources/multimedia/sof/tools/demo-gui/demo-gui/sof_demo_tui.py`
- **Purpose**: Interactive terminal menu for selecting WAV/EQ files and controlling volume/playback/recording.
- **Important symbols/configuration**: `TextBasedUI`, `run_ui()` menu loop, `toggle_play_pause()`, `toggle_record()`, `apply_eq_config()`, CLI args `--audio-path` / `--config-path`.
- **Dependencies**: `sof_controller_engine`, stdin/stdout interaction, `os.chdir(...)` to script directory.
- **Integration role**: Alternate non-GUI frontend sharing the same engine command interface.
- **Risks / weaknesses**:
  - `os.chdir(...)` changes process-global cwd; can affect relative-path behavior unexpectedly.
  - Recording path default uses `recordings/` but directory is not ensured before recording.
  - EQ apply path is forced to local `eq_configs`; extra config paths discovered during scan are ignored.
  - `is_playing`/`is_recording` are UI flags, not synced with subprocess lifecycle (e.g., playback ends naturally but UI may still think “playing”).
  - No explicit stop-playback menu action; pause toggling can leave process management awkward.
- **Study notes**:
  - Useful for backend validation without GTK, but currently mirrors many GUI path/state assumptions; consolidating path resolution in engine would reduce duplicate frontend bugs.

