# WORK-000052: Mindfield: category target, random and balanced conditions, session in set-up, delete and text export

**Status:** completed
**Type:** feature
**Request:** requests/processing/2026-11-23-resonance-master-development-d-req-chat-20261123-001.md
**Requirements:** RES-MIND-002, RES-MIND-003, RES-MIND-004, RES-MIND-006
**Evidence:** VER-000053

## Scope

Mindfield: category target, random and balanced conditions, session in set-up, delete and text export

## Implementation

- `rc_mindstats.h/.cpp`: `MindTarget::Category`, `mindCategory()` (three lowest bits, same order as the River channel), category hits and the directed score against p = 1/8.
- `rc_mindfile.h/.cpp`: header bytes 84 (category) and 85 (assignment, `MindAssignment`), validity rules, summary lines `target_category=` and `assignment=`, parser, CSV column `assignment` and "Category n" target text; `mindDrawCondition`, `MindBlock` / `mindBlockNext` for balanced blocks of four.
- `mind/mindfield.h/.cpp`: setup category and assignment; `exportText()` (EXPORTS/Ennnnn.CSV, `n,value_hex,event`), `remove()`.
- `storage/settings_store.*`: balanced block kept in NVS.
- `gui/ui.h`, `ui_mind.cpp`, `ui_advanced.cpp`: set-up rows for target categories, condition plans and a session; DRAW CONDITION / START MEDITATION|CONTROL; result page 2 TEXT FILE and DELETE (second press confirms).
- `main.cpp`: MindDraw (esp_random), MindDelete, MindText events; session started with the run; serial `mind text`, `mind delete`, targets `cat1..cat8`.
- `rc_help.cpp`: help for the new options. `version.h` 0.14.0.
- `firmware/tools/host_tests.py`: the core is compiled once and linked into each test program, compilations in parallel. The full run went from about 7 minutes (machine under load from other projects) to 26 s and fits the gate's 300 s limit again; same programs, same cases.
- `docs/CHECKLIST.md`: what a person checks by ear and eye; linked from docs/README.md.

## Tests

- test_mindstats: `a_category_target_counts_its_share_of_one_in_eight`, `categories_are_equally_likely`.
- test_mindfile: `a_category_target_and_a_drawn_condition_are_kept`, `a_balanced_block_has_two_runs_of_each`; summary line count, CSV prefix and refusal cases updated.
- test_mindviz: category equals the River channel for 1024 samples.
- Firmware builds. **Not run on the board** (the owner asked for no device access while this was done).

**Test-Run:** 20261202T114411-3765659

## Regression impact and documentation

- Raw files: two reserved header bytes now used; older files have zeros there and read as before (no category, chosen). SUMMARY.CSV gains a column.
- Documentation: RES-MIND-002/003/004/006, requirements.txt, docs/MINDFIELD.md, CHANGELOG 0.14.0, README version.

## Traceability

REQ-CHAT-20261123-001 -> RES-MIND-002, RES-MIND-003, RES-MIND-004, RES-MIND-006 -> WORK-000052 -> evidence (pending)

## Transitions

- 2026-12-02T16:15:01.319044+00:00 created in active by agent-dev-20261117205050-9ef7a9
- 2026-12-02T16:45:02.570258+00:00 active -> completed by agent-dev-20261117205050-9ef7a9
