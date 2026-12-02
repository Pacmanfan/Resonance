# WORK-000053: Previous and next track on SND, forget a Bluetooth device

**Status:** completed
**Type:** feature
**Request:** requests/processing/2026-11-17-resonance-complete-project-dev-req-chat-20261117-001.md
**Requirements:** RES-PLAY-002, RES-BT-002
**Evidence:** VER-000054

## Scope

Previous and next track on SND, forget a Bluetooth device

## Implementation

- `storage/sdcard.*`: `previousFile()`, the counterpart of `nextFile()`, round at the ends.
- `gui/ui.cpp`, `ui.h`: SND transport row |< - PLAY + >|; Bluetooth screen FORGET THIS DEVICE with an explanation.
- `audio/bt_audio.*`: `forget()` - removes the bond of the last peer (`esp_bt_gap_remove_bond_device`), clears the library's record of the last connection, disconnects.
- `main.cpp`: events SoundTrackPrev/Next and BluetoothForget; serial `next`, `prev`, `bt forget`.
- `rc_help.cpp`: help lines. `version.h` 0.14.1.

## Tests

- Device code only (card and Bluetooth stack); no host-testable logic changed. Host tests pass (help text rules). Firmware builds. **Not run on the board**: the owner asked for no device access.

**Test-Run:** 20261202T115609-3900036

## Regression impact and documentation

- SND layout (play button narrower), Bluetooth screen. firmware/README commands, CHANGELOG 0.14.1, ROADMAP, CHECKLIST, README version.

## Traceability

REQ-CHAT-20261117-001 -> RES-PLAY-002, RES-BT-002 -> WORK-000053 -> evidence (pending)

## Transitions

- 2026-12-02T16:46:31.497522+00:00 created in active by agent-dev-20261117205050-9ef7a9
- 2026-12-02T16:56:41.580269+00:00 active -> completed by agent-dev-20261117205050-9ef7a9
