# Research: `sources/base-system/bash/bashhist.c`

## Purpose
Implements Bash’s integration layer with GNU Readline history: initialization, persistence, filtering, history expansion (`!`), multiline handling, and optional syslog export.

## Important symbols/config
- Global controls: `remember_on_history`, `enable_history_list`, `history_lines_this_session`, `history_lines_in_file`, `history_control`, `command_oriented_history`, `literal_history`.
- Expansion path: `pre_process_line`, `history_expansion_p`, `bash_history_inhibit_expansion`.
- Persistence path: `load_history`, `maybe_append_history`, `maybe_save_shell_history`.
- Filtering path: `check_history_control`, `history_should_ignore`, `setup_history_ignore`, `hc_erasedups`.
- Add path: `maybe_add_history`, `check_add_history`, `bash_add_history`, `really_add_history`.

## Dependencies
- Readline history API (`add_history`, `history_expand`, `append_history`, etc.).
- Shell parser state (`dstack`, heredoc flags, command line counters).
- Glob matching for `HISTIGNORE` patterns.

## Integration role
Controls what enters history, how multiline commands are stitched, and when/where history is written. It is the user-visible behavior center for `history`, `HISTCONTROL`, `HISTIGNORE`, and bang expansion.

## Risks
- Many stateful globals; race-like logic bugs can appear during multiline/heredoc/comment interactions.
- Conditional compilation (`BANG_HISTORY`, `READLINE`, `SYSLOG_HISTORY`) creates behavior variance between builds.
- Header/implementation naming drift risk: implementation defines `current_command_line_comment`, while header exports `current_command_first_line_comment`.

## Study notes
- Reproduce issues with small scenarios covering multiline, comments, heredocs, `histverify`, and `HISTCONTROL=erasedups`.
