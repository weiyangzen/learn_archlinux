# Research: sources/gaming/mangohud/src/app/mangoapp_proto.h

Source group: `group-017903-65c04e8a95ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/mangohud/src/app/control.c](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/src/app/control.c)
- **Purpose:** CLI control client (`mangohudctl`) that sends runtime commands to MangoHud over a SysV message queue.
- **Important symbols/config:** `help_and_quit()`, `str_to_bool()`, `main()`, `ftok("mangoapp", 65)`, `msgget(..., IPC_CREAT)`, `mangoapp_ctrl_msgid1_v1`; command model is `set|toggle <attribute> [value]`.
- **Dependencies:** SysV IPC (`sys/ipc.h`, `sys/msg.h`), protocol contract in `mangoapp_proto.h`, C string parsing utilities.
- **Integration role:** Producer for control messages (`msg_type=2`, `ctrl_msg_type=1`, `version=1`) consumed by app-side control thread.
- **Risks:** No error handling for `ftok/msgget/msgsnd`; creates queue if missing (can hide setup issues); accepted attributes hardcoded, so protocol/CLI drift is possible.
- **Study notes:** Boolean encoding is semantic (`1=true`, `2=false`, `3=toggle`, `0=ignore`), not literal boolean; behavior depends on matching queue key/path and protocol version.

## [sources/gaming/mangohud/src/app/main.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/src/app/main.cpp)
- **Purpose:** Gamescope-targeted external overlay process using GLFW + OpenGL + ImGui/ImPlot; ingests telemetry and control messages, renders HUD, and manages visibility/pause state.
- **Important symbols/config:** `msg_read_thread()`, `ctrl_thread()`, `render()`, `init()/shutdown()`, `get_prop()` X11 atom reads, `GamescopeOverlayProperty`, globals like `sw_stats`, `params`, `msgid`, `new_frame`, `g_x_dead`.
- **Dependencies:** GLFW/X11/OpenGL/ImGui/ImPlot, SysV IPC queue, overlay/logger/config subsystems (`overlay.h`, `notify.h`, `parse_overlay_config`, `update_hud_info_with_frametime`, `Logger`).
- **Integration role:** Central runtime bridge between Gamescope/producer telemetry (`msg_type=1`) and user/runtime controls (`msg_type=2`), plus overlay rendering lifecycle and GPU thread pause/resume.
- **Risks:** `raw_msg` buffer is shared by both detached threads (data race/corruption risk); `msgid` is initialized in one thread but used in another (startup race); control-thread receives without header/version/size validation; several IPC/X11 calls ignore failures; `new_frame` is written under lock but read unlocked; vendor-ID query condition appears effectively bypassed (`vendorID` starts 0).
- **Study notes:** Protocol compatibility is partially guarded only on telemetry path (`hdr->version==1`); X11/gamecope atom usage is critical for overlay focus/visibility/HDR/refresh feedback behavior.

## [sources/gaming/mangohud/src/app/mangoapp.h](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/src/app/mangoapp.h)
- **Purpose:** Minimal shared declarations for MangoApp synchronization primitives.
- **Important symbols/config:** `extern std::mutex mangoapp_m;`, `extern std::condition_variable mangoapp_cv;`.
- **Dependencies:** C++ threading headers (`<mutex>`, `<condition_variable>`).
- **Integration role:** Cross-translation-unit coordination between message/control threads and render loop.
- **Risks:** Very narrow interface encourages direct global-state coupling elsewhere.
- **Study notes:** Header intentionally small; synchronization semantics are defined by usage patterns in `main.cpp`, not by this interface.

## [sources/gaming/mangohud/src/app/mangoapp_proto.h](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/src/app/mangoapp_proto.h)
- **Purpose:** Wire-format definitions for SysV message queue payloads between telemetry producer, overlay app, and control client.
- **Important symbols/config:** `mangoapp_msg_header`, `mangoapp_msg_v1`, `mangoapp_ctrl_header`, `mangoapp_ctrl_msgid1_v1`; all structs are `__attribute__((packed))`; explicit versioning fields and “append-only” compatibility warnings.
- **Dependencies:** Fixed-width integer types, SysV message queue requirement that first field is `long msg_type`.
- **Integration role:** ABI contract used by both `control.c` and `main.cpp`; governs message typing (`msg_type`), compatibility (`version`/`ctrl_msg_type`), and command semantics (`0 ignore`, `1/2/3 actions`).
- **Risks:** Packed structs can create alignment/portability pitfalls; ABI break risk if fields are reordered/repurposed; queue peers must stay in lockstep on versions.
- **Study notes:** Control struct includes `log_session_name[64]` but current app control path does not visibly consume it in this snippet, suggesting either future use or unimplemented path.

