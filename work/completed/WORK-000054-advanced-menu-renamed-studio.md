# WORK-000054: ADVANCED menu renamed STUDIO

**Status:** completed
**Type:** feature
**Request:** requests/processing/2026-11-23-resonance-master-development-d-req-chat-20261123-001.md
**Requirements:** RES-GUI-006
**Evidence:** VER-000055

## Scope

ADVANCED menu renamed STUDIO

## Implementation

- `gui/ui.cpp`, `ui_advanced.cpp`: the ADV tab entry and the menu title read STUDIO (directive section 33). `rc_help.cpp`: help names it. The settings file keeps its name `ADVANCED.TXT`. `version.h` 0.14.2.

## Tests

- Host tests pass (help text rules); firmware builds. Not run on the board (no device access). The README screenshot of this menu still shows the old title until it is captured again.

**Test-Run:** 20261202T115800-3917483

## Regression impact and documentation

- Labels only. Requirements wording (STUDIO entry), ARCHITECTURE, firmware/README, CHECKLIST, CHANGELOG 0.14.2, README version.

## Traceability

REQ-CHAT-20261123-001 -> RES-GUI-006 -> WORK-000054 -> evidence (pending)

## Transitions

- 2026-12-02T16:57:19.711852+00:00 created in active by agent-dev-20261117205050-9ef7a9
- 2026-12-02T16:58:33.778962+00:00 active -> completed by agent-dev-20261117205050-9ef7a9
