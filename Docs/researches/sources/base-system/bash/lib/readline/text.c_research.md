# Research: sources/base-system/bash/lib/readline/text.c

## Purpose
Implements core line-editing operations for Readline: insert/delete/replace text, cursor movement, word motion, case conversion, transpose, mark/region state, character search, and command-name execution support.

## Important symbols and config
- Data mutation primitives: `rl_insert_text`, `rl_delete_text`, `_rl_replace_text`, `rl_replace_line`.
- Movement/edit commands: `rl_forward_char`, `rl_backward_char`, `rl_forward_word`, `rl_backward_word`, `rl_delete`, `rl_rubout`.
- Insert engine: `_rl_insert_char`, `_rl_overwrite_char`, `rl_insert`, `rl_quoted_insert`.
- Read-string mini-framework: `_rl_readstr_*` context lifecycle (`_rl_readstr_init`, `_rl_readstr_dispatch`, restore/cleanup).
- Mark support: `rl_set_mark`, `rl_exchange_point_and_mark`, `rl_activate_mark`, `rl_deactivate_mark`.
- Multibyte handling paths guarded by `HANDLE_MULTIBYTE`, including pending-byte state.

## Dependencies
- Core Readline globals (`rl_line_buffer`, `rl_point`, `rl_end`, `rl_undo_list`) and undo subsystem.
- History and completion APIs for command-name reading/execution.
- Multibyte helpers from `rlmbutil.h` and internal mbchar traversal routines.

## Integration role
This is the central editing command implementation used by both emacs-style and vi-style keymaps. It provides the canonical mutation APIs that maintain undo and mark consistency.

## Risks
- Complex multibyte paths (`pending_bytes`, mbstate) can create edge-case insertion behavior with invalid or partial sequences.
- Many operations depend on `rl_point/rl_end` invariants; incorrect caller assumptions can corrupt cursor or text boundaries.
- Undo grouping correctness is critical; nested operations without proper begin/end pairing can create surprising undo granularity.

## Study notes
- Read in three conceptual blocks: buffer mutation, interactive command handlers, and read-string/execute-named-command utilities.
- `_rl_insert_char` and `rl_insert` are high-value functions for understanding input throughput and typeahead optimization.
