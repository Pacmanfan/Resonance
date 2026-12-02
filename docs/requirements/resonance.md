# Resonance Product Requirements

**Status:** ACTIVE
**Owner:** Resonance firmware (`firmware/`, created in Stage 2) and its documentation under `docs/architecture/`
**Source request:** REQ-CHAT-20261117-001 (the complete project specification; section numbers below, "§n", refer to it)
**Depends On:** `development_operations.md` (lifecycle, evidence and completion rules)

Resonance is a standalone binaural meditation and ambient audio device built on
the Jingcai / Sunton ESP32-2432S032C-I board, with firmware in C++ on the
Arduino framework. This document owns the product's normative behaviour. The
request is the human input it was derived from; where the two differ, this
document is corrected explicitly, never silently.

Requirements are grouped by domain. A requirement marked *(optional)* may be
omitted only with a documented reason (RES-PROC-005).

## Process

### RES-PROC-001 — Audit before implementation

No firmware SHALL be written before the Stage 1 audit exists: `HARDWARE.md`,
`GPIO_MAP.md`, `ARCHITECTURE.md`, `LIBRARY_EVALUATION.md` and
`IMPLEMENTATION_PLAN.md` under `docs/architecture/`. The audit SHALL identify
the exact board, the display and touch controllers, the SD connections, a GPIO
ownership map, the I2S pin options, the battery-monitoring options, the onboard
amplifier routing, the library evaluation (including Bluetooth A2DP and MP3/WAV
decoding) and the memory budget (§18 Stage 1).

### RES-PROC-002 — No invented hardware facts

Pin assignments, controller types and electrical properties SHALL be taken
from a named source (schematic, manufacturer example, board-definition file or
a measurement on the board). A fact without such a source SHALL be recorded as
an assumption together with the measurement that would confirm it, and SHALL
NOT be presented as verified (§2, §2.1, §18).

### RES-PROC-003 — Staged delivery

The firmware SHALL be delivered in the stages of §18 (board foundation, stereo
audio prototype, playback and mixing, Bluetooth, session engine, web interface,
product refinement). Each stage SHALL be tested on its own before the next
begins.

### RES-PROC-004 — Recorded acceptance results

The acceptance tests of §19 SHALL be repeatable and their actual results
recorded in `evidence/`. A test that needs the physical device and was not run
on it SHALL be recorded as not run, never as passed. Compilation alone is not
completion.

### RES-PROC-005 — No silent omission

A specified feature that proves infeasible on the original ESP32 (4 MB flash,
no PSRAM) SHALL be reported with the limitation and a practical alternative;
it SHALL NOT be dropped silently (§20).

### RES-PROC-006 — No health claims

Firmware, web interface and documentation SHALL NOT claim that a frequency
guarantees a medical or neurological outcome (§4.2, §21).

## Hardware

### RES-HW-001 — Exact board

The firmware SHALL target the ESP32-2432S032C-I (3.2-inch 240 × 320 display,
capacitive touch) and SHALL NOT assume compatibility with the 2.8-inch
resistive CYD or other variants (§2).

### RES-HW-002 — Existing peripherals preserved

Display, touchscreen, SD card, Wi-Fi and Bluetooth SHALL keep working. No GPIO
change for audio output SHALL disable one of them (§2.1).

### RES-HW-003 — Wired stereo output *(on hold, ADR-000204)*

The wired output is on hold by the operator's decision of 2026-11-17: audio
is delivered over Bluetooth (RES-BT-001) and no DAC is connected. When it is
taken up again, wired output SHALL use an external PCM5102A I2S DAC followed by a stereo
headphone amplifier (not a speaker amplifier such as the PAM8403) and a 3.5 mm
stereo jack, with the wiring, GPIO assignment and bill of materials documented.
The onboard mono speaker amplifier SHALL NOT interfere with the stereo output
(§11).

### RES-HW-004 — Speaker connector

The speaker connector is a bridge-tied-load output. Documentation and wiring
SHALL NOT connect either terminal to ground or treat it as a GPIO (§2.1).

### RES-HW-005 — Power

The device SHALL run from USB and from a single-cell Li-ion/LiPo battery and
charge over USB. Documentation SHALL require a protected cell or external
protection. The board has no battery measurement circuit and none is added
(ADR-000204): the firmware SHALL NOT display a battery level (§2.2).

### RES-HW-006 — Low battery and power loss

The device SHALL recover safely after power loss: files are written
atomically and configuration is validated on load. Detecting a low battery
before it happens is not possible without a measurement circuit (RES-HW-005,
ADR-000204) (§2.2, §17).

### RES-HW-007 — Enclosure

The device SHALL have a printable enclosure that holds the board and the
battery, with a rigid divider between the cell and the board's components.
It SHALL give access to the USB-C port, the microSD card and the board's
power button (through a separate printed push-button with a lip seated in
the case wall), SHALL expose the RGB LED and the light sensor, and SHALL
leave the expansion connectors, the speaker connector and the reset and
boot buttons covered.
Its source SHALL be parametric, and every dimension that was not taken from
the manufacturer's drawing or measured on the board SHALL be marked as to be
measured (RES-PROC-002) (operator, 2026-11-17).

## Software architecture

### RES-ARCH-001 — Modular firmware

The firmware SHALL be modular C++ on the Arduino framework, with
hardware-specific code separated from application logic behind interfaces and
with one defined owner per shared resource (§3).

### RES-ARCH-002 — Layer independence

The audio engine SHALL NOT depend on the GUI. The GUI SHALL NOT manipulate
audio buffers. The web server SHALL NOT manipulate hardware registers or block
audio (§3).

### RES-ARCH-003 — Tasks and priority

Audio processing, SD buffering, GUI, network and session automation SHALL run
as separate FreeRTOS tasks where appropriate, with audio scheduled above
network and GUI work (§3).

### RES-ARCH-004 — Memory discipline

Buffer sizes, task stack sizes and heap use SHALL be explicit and budgeted for
an ESP32 without PSRAM. Dynamic allocation on the audio path SHALL be avoided
(§3).

### RES-ARCH-005 — Space first, one operating mode

Where a requirement can be met by a smaller means, the smaller means SHALL be
used. The firmware SHALL have one operating mode: Bluetooth audio, playback
from the card and sessions, configured on the touchscreen. No setting SHALL
need a restart, and Wi-Fi SHALL NOT be started (ADR-000205, which replaces
the Play and Setup modes of ADR-000204).

## Audio engine

### RES-AUDIO-001 — Continuous stereo engine

The engine SHALL produce continuous stereo audio at 44.1 kHz, the rate
Bluetooth A2DP fixes, mixing several sources at once, with at least 32-bit
internal processing. With the wired output on hold (RES-HW-003) no I2S driver
is used (§4, ADR-000204).

### RES-AUDIO-002 — Binaural generator

The left channel SHALL carry the primary frequency f0 and the right channel
f0 + fb, each from its own oscillator, with f0 and fb independently adjustable.
Initial ranges: f0 20–1000 Hz, fb 0.5–40 Hz, both in 0.1 Hz steps; the ranges
SHALL be configurable (§4.1).

### RES-AUDIO-003 — Phase continuity and smooth change

Frequency changes SHALL be phase-continuous. Level changes, start and stop
SHALL be faded so that no click or pop is produced; an immediate mute SHALL
also be available (§4.1, §17).

### RES-AUDIO-004 — Waveforms

Sine SHALL be provided. Triangle and experimental waveforms are *(optional)*
(§4.1).

### RES-AUDIO-005 — Parameter validity

The engine SHALL reject or clamp invalid and unstable parameter values (§4.1,
§17).

### RES-AUDIO-006 — Brainwave presets

Delta, Theta, Alpha, Beta and Gamma presets SHALL set an initial beat
frequency without restricting later adjustment; custom presets SHALL be
possible (§4.2).

### RES-AUDIO-007 — Mixer

A real-time stereo mixer SHALL combine three layers — binaural generator,
background audio, noise — each with its own on/off, volume, mute and fade,
under a master volume, with left/right balance (§5).

### RES-AUDIO-008 — Output limiting

Mixing SHALL prevent uncontrolled clipping: all layers at maximum SHALL still
give bounded, limited output. Maximum headphone level SHALL be reasonable and
limitable (§5, §17).

### RES-AUDIO-009 — Equaliser *(optional)*

Bass / mid / treble EQ MAY be provided if it does not compromise audio
performance (§5).

### RES-AUDIO-010 — Noise generator

White, pink and brown noise SHALL be provided with independent volume (§7).

### RES-AUDIO-011 — Output abstraction

Engine and mixer SHALL write to a common output interface and SHALL be
independent of the implementation behind it. The Bluetooth A2DP
implementation SHALL be provided; the wired I2S implementation and the
output selection return with RES-HW-003 (§10.1, ADR-000204).

### RES-AUDIO-012 — Audio task never blocks

The audio task SHALL NOT block on SD, network, GUI or logging (§6, §17).

## SD playback

### RES-AUDIO-013 — Channel phase and inversion

The tone engine SHALL allow a phase offset for each channel separately, in
degrees, and SHALL allow each channel to be inverted separately. A change of
either SHALL be spread over time so that the output has no step, and SHALL
not disturb the phase continuity of RES-AUDIO-003. With no offset and no
inversion the output SHALL be identical to the engine without this feature
(operator brief "Mindforge feature integration", 2026-11-22, §3.A.1).

### RES-AUDIO-014 — Golden partials

The tone engine SHALL be able to add two partials to each channel, at φ and
φ² times the primary frequency (φ = 1.618…), each with its own level and
each off unless switched on. In the right ear a partial SHALL lie above the
left ear's partial by the beat frequency itself, not by a multiple of it, so
that every pair beats at the selected beat frequency. The fundamental SHALL
not be altered by them (brief §3.A.2).

### RES-AUDIO-015 — Phase sweep

A channel's phase offset SHALL be able to move to a new value over a chosen
time, from a fraction of a second to an hour, without loss of precision over
that time. This is separate from the frequency sweeps of RES-SESS-001
(brief §3.A.4).

### RES-AUDIO-016 — Layer mixer

The mixer SHALL treat the tone (fundamental), the golden partials, the noise
and the played recording as four layers. Each layer SHALL have an enable
switch, a level and a fade time; switching a layer on or off SHALL take the
layer's fade time and SHALL not produce a step, and a layer switched on again
SHALL return to the level it had. A level SHALL be independent of the other
layers' levels. The master volume, the session level and the limiter SHALL
apply to the sum as before. With every layer enabled at its default level the
output SHALL be the same as without the mixer (brief §3.F).

### RES-AUDIO-017 — Resonance Lab

For experiments the device SHALL offer, on the generated sound (tone,
partials and noise; never a recording):

* stereo width from 0 % (both ears hear the same) to 100 % (as generated);
* an interaural delay of up to 2000 microseconds for either ear, in steps of
  50, changed by a glide;
* a bilateral alternation of level between the ears with a period of 0.5 to
  60 s and a depth of 0 to 100 %, the time on the two sides being equal or in
  the golden ratio, with smooth crossings;
* the channel phase, inversion and phase sweep of RES-AUDIO-013 and -015.

Two settings, A and B - frequencies, partial levels, phase, inversion and the
controls above - SHALL be kept and switched between without a step in the
output. With loudness matching on, the louder of the two SHALL be turned down
so that both have the same A-weighted level; neither SHALL ever be turned up.
With every control at rest the output SHALL be sample for sample that without
the Lab. The Lab SHALL be one screen behind the ADVANCED entry. Nothing SHALL
be claimed for any of its settings (brief §3.H, RES-PROC-006).

### RES-PLAY-007 — Fades of the recording layer

A recording SHALL start with a fade-in and stop with a fade-out of
configurable lengths (0 to 30 s). Starting a recording while another plays
SHALL fade the first out, while it keeps playing, before the second fades in
(one decoder: a fade-through, not an overlap). Pause and resume SHALL stay
quick. A recording SHALL play together with tone, partials and noise, each at
its own level (brief §3.E).

### RES-PLAY-001 — Formats

MP3 (common bitrates and sample rates) and standard PCM WAV files SHALL play
from the microSD card (§6).

### RES-PLAY-002 — Transport

Play/pause, stop, previous/next, track selection, repeat, shuffle, playback
position, duration where available, folder browsing and playlists SHALL be
provided (§6).

### RES-PLAY-003 — Buffered reads

SD reads SHALL be buffered in a task other than the audio task (§6).

### RES-PLAY-004 — Directory layout

The card SHALL use `/RESONANCE` with `AUDIO` (`OCEAN`, `NATURE`, `RAIN`,
`WIND`, `AMBIENT`, `MUSIC`, `CUSTOM`), `PLAYLISTS`, `PRESETS`, `SESSIONS` and
`CONFIG` (§6.1).

### RES-PLAY-005 — Card removal

Removal, replacement and read errors of the card SHALL NOT crash the device;
any library index SHALL be rebuilt or discarded safely (§6.1, §17).

### RES-PLAY-006 — Crossfade *(optional)*

Crossfade between background tracks MAY be provided (§7).

## Sessions and automation

### RES-SESS-001 — Sweep engine

An automation engine separate from the oscillator SHALL provide linear sweeps,
stepped changes and multi-stage progressions with start, end, duration and
optional hold, applicable separately to beat frequency, primary frequency,
background volume and binaural volume (§8).

### RES-SESS-002 — Staged sessions

A session SHALL consist of stages, each configuring duration, frequencies,
background track and volume, binaural volume, noise state and volume, sweep
and fade behaviour. User sessions SHALL persist (§8.1).

### RES-SESS-003 — Session control

Durations of 10, 15, 20, 30, 45 and 60 minutes and continuous SHALL be
offered, with start, pause, resume, stop, restart and cancel (§9).

### RES-SESS-004 — End-of-session fade

The end of a session SHALL offer immediate stop, 30 s, 1 min, 5 min or a
custom fade. A sleep session SHALL reduce volume gradually (§9).

### RES-SESS-005 — Independence from the GUI

A running session SHALL continue regardless of the screen shown, of screen
dimming and of GUI updates (§8, §9).

## Presets and configuration

### RES-SESS-006 — Sweep shapes and custom sweeps

A stage SHALL be able to move to its frequencies in a straight line or
exponentially (equal ratios in equal times), and SHALL be able to name the
frequencies it starts from instead of continuing from the previous stage, so
that a sweep with a chosen start, end and duration can be described. A stage
that names no start and sweeps in a straight line SHALL behave as before
(brief §3.A.3).

### RES-SESS-007 — Transition and hold, stage layers, session fade

A sweeping stage SHALL be able to reach its values in a part of its time and
hold them for the rest. A stage SHALL be able to set the levels of the
golden partials and the type and level of the noise; levels SHALL move with
the stage's transition, and a stage that names no layer SHALL leave the
layers as the user has them. A session SHALL be able to carry the length of
its own end fade. A session SHALL have at most ten stages (brief §3.C, §4).

### RES-SESS-008 — Progressive descent

A descent SHALL be describable by a starting pair of frequencies, up to five
target pairs, a transition time, a hold time and a linear or exponential
shape, and SHALL run on the session runner with pause, resume and stop like
any session (brief §3.B).

### RES-SESS-009 — User sessions on the card

User sessions SHALL be stored as text files under `/RESONANCE/SESSIONS` on
the card, at most twelve, and not in the non-volatile settings store. A file
SHALL be validated when it is read: a damaged, out-of-range or oversized
file SHALL be refused with a reason and SHALL never start. A file with
entries of a later version SHALL still load. Writing SHALL not leave a
half-written file under the session's name (brief §3.C, RES-CFG-002).

### RES-SESS-010 — A stage that names a recording

A stage MAY name a recording under the sound library and a level for it. On
entering such a stage the recording SHALL start (through the fades of
RES-PLAY-007); a stage that names none and carries the recording flag SHALL
stop what is playing; a stage without the flag SHALL leave playback alone. A
name that could leave the sound library SHALL be refused when the session is
validated. A missing file SHALL not stop the session (brief §3.E).

### RES-SESS-011 — Breathing pacer

The device SHALL offer a breathing pacer: inhale and exhale times of 1 to
25 s and optional holds after each of 0 to 25 s, in steps of 0.1 s. It SHALL
report the current part of the breath, the time left in it and a level
between 0 (breathed out) and 1 (breathed in) that moves smoothly, for a
visual indicator. It SHALL run by itself or be set, changed or switched off
by a session stage; a stage that says nothing about it SHALL leave it alone.
As an option the pacer SHALL modulate the level of tone and noise - not of a
recording - by a depth of 0 to 80 %, without steps; with the option off or
the pacer stopped the audio SHALL be exactly as without the pacer. A pacer
that is given no time for a long while SHALL not jump or hang (brief §3.D).

### RES-SESS-012 — Frequency sequences

A frequency sequence SHALL be a named list of up to ten primary frequencies,
each with its own duration, with an optional glide between steps and an
optional beat frequency. The Solfeggio set SHALL be offered as a default that
the user can change, not as a fixed program. Sequences SHALL be stored as
validated text files under `/RESONANCE/SEQUENCE` on the card (at most eight),
under the rules of RES-SESS-009, and SHALL be turned into a session that the
session builder can run, change and store like any other (brief §3.G). No
effect SHALL be claimed for any frequency (RES-PROC-006).

### RES-GUI-006 — Advanced screens

The layer mixer, the breathing pacer, the session builder and the frequency
sequences SHALL each have a touchscreen screen, reached from one ADVANCED
entry on the ADV tab (named SET before 0.13.0; the session builder also from
the SESS tab). The five
tabs SHALL stay as they are and Home SHALL gain no button. The header of an
advanced screen SHALL lead back one level, and a tab SHALL leave them
altogether. The session builder SHALL create a session, add, remove, select,
change and reorder its stages, store it in and load it from a slot on the
card and start it; no screen SHALL need text to be typed. A stage SHALL take
its layers, breathing pattern and recording from what is set on the device at
that moment. An edit SHALL never produce a session or sequence that
validation refuses. While the pacer runs, Home SHALL show its level as a thin
bar that does not move or cover anything else (brief §3.C, §3.D, §4).

### RES-GUI-007 — Help, and text that stays on the screen

Every screen SHALL show a "?" at the top right, drawn as a button and clear
of the title, that opens a help topic for
that screen, in pages, from which a list of all topics can be reached; the
first topic SHALL say what can sound, on which screen each sound is
controlled, and how each is stopped. Help texts SHALL be wrapped to the
width of the screen, SHALL be plain in wording and SHALL state no effect on
a listener (RES-PROC-006). Home SHALL name on one line what is sounding now
(tone, gold, noise, file, breath) or say that nothing is. No text SHALL be
drawn beyond the left or right edge of the screen: a text too wide is cut,
and the layout listing of the development aids reports it. A result too long
for one screen SHALL be shown in pages. Closing the result of a Mindfield
experiment with DONE SHALL stop everything that is sounding: a session, the
tone, the noise and a sound file.

### RES-CFG-001 — Presets

A preset SHALL hold name, frequencies, waveform, layer volumes, background
selection, noise selection, session duration, sweep and fade settings. Factory
and user presets SHALL be provided (§15).

### RES-CFG-002 — Robust storage

Configuration SHALL be stored in a structured format, validated on load, and
SHALL fall back to safe defaults when a file is corrupt or incomplete (§15).

### RES-CFG-003 — Safe start

Audio SHALL NOT start by itself after boot, and loud audio SHALL NOT resume
after an unexpected restart (§2.2, §17).

### RES-CFG-004 — Advanced settings on the card

The settings of the layer mixer (the four switches, the tone and partials
levels, the two golden levels, the fade time), of the breathing pacer
(pattern, depth, whether it runs) and of the Resonance Lab (both sides, the
side being heard, loudness matching) SHALL be kept in one validated text file
on the card, `/RESONANCE/ADVANCED.TXT`, written under the rules of
RES-SESS-009 a few seconds after the last change, and SHALL be brought back
at the next start. A pacer started by a session is not a setting and SHALL
NOT be kept. Without a card, without a file, or with a file that validation
refuses, the device SHALL start with all of these at rest, exactly as it does
without this requirement, and SHALL not treat a missing card as an error.
RES-CFG-003 stands: the audio itself stays off at start.

## Bluetooth

### RES-BT-001 — A2DP source

The device SHALL stream its mixed output to Bluetooth headphones and speakers
as an A2DP source (§10).

### RES-BT-002 — Device management

Enable/disable, scan, list, pair, connect, disconnect, remembered devices,
automatic reconnection to the last device, selection among remembered devices,
forgetting one device, connection status and manual reconnect SHALL be
provided (§10).

### RES-BT-003 — Bonding owned by the stack

Pairing keys SHALL remain in the Bluetooth stack's own storage; the firmware
SHALL store only what it needs to identify remembered devices (§10).

### RES-BT-004 — Coexistence

Wi-Fi and Bluetooth operation together, including an upload during Bluetooth
playback, SHALL be tested. If playback is audibly interrupted, the limitation
SHALL be reported and an explicit coexistence behaviour implemented; playback
SHALL NOT be degraded silently (§10.1).

### RES-BT-005 — Loss of connection

A lost Bluetooth connection SHALL NOT crash the device (§17).

## Wi-Fi

### RES-NET-001 — Optional connectivity

All core functions SHALL work with Wi-Fi and Bluetooth off (§1).

### RES-NET-002..005 — withdrawn

Station and access point, discovery, credential handling and "network does
not stop audio" were requirements of the Wi-Fi link of the Setup mode. They
are **withdrawn** with that mode (ADR-000205, firmware 0.10.0): the device
has no network function. Their text is in the history of this file.

## Web administration

### RES-WEB-001..008 — withdrawn

The browser interface (panels, state synchronisation, uploads and their
validation, authentication, system functions) is **withdrawn** with the Setup
mode (ADR-000205, firmware 0.10.0). Sound files reach the card in a computer
or over the serial line; firmware is updated over USB. The interface as it
was built is described in `docs/history/web-api-0.9.md`.

## Touchscreen GUI

### RES-GUI-001 — Five areas

The GUI SHALL have Home, Frequency Studio, Sound Library, Sessions and
Settings with the contents of §14.2–§14.6.

### RES-GUI-002 — Visual identity

The GUI SHALL use the RESONANCE identity: dark charcoal / midnight blue
background, cyan and teal highlights, violet accents, large touch targets and
clear typography, designed for 240 × 320, portrait by default (§14).

### RES-GUI-003 — Audio control is explicit

Home SHALL have a prominent audio on/off control (§14.2); see RES-CFG-003.

### RES-GUI-004 — Lightweight visualisation

Visualisations SHALL NOT affect audio timing, and a dimmed or
reduced-animation mode SHALL be available (§16).

On Home, while the audio is on, the rings SHALL pulse at the beat frequency;
a beat faster than 5 Hz is shown at that frequency halved until it is 5 Hz
or slower, because the screen cannot draw a faster motion truthfully. The
rings rest while the audio is off, and nothing is animated while the screen
is dimmed, on another screen, or in Setup mode. A reduced-animation setting
is not built yet.

### RES-GUI-005 — Responsiveness

Touch response SHALL remain acceptable during playback (§17).

## Mindfield

Mindfield is an instrument for recording the output of random-number sources
under stated conditions. Nothing in the firmware, the interface or the
documents SHALL state or imply that meditation or intention influences a
random-number generator (RES-PROC-006).

### RES-MIND-001 — Random-number sources

Every source SHALL be reached through one interface that gives its name, its
class (hardware entropy, experimental noise, experimental timing, external
hardware, software control), whether it is available now, whether its output
is established physical entropy now, whether it is suitable for an
experiment, its highest validated rate and a status line. The sources SHALL
be: the ESP32 hardware generator, offered as physical entropy only while the
Bluetooth controller is enabled (the condition Espressif documents); the
internal ADC and a timing-jitter source, both experimental and never called
entropy; a dedicated noise input and an external generator, shown as not
available while no such hardware is fitted; and a deterministic software
generator, labelled as a control and never as random. A source that cannot
deliver SHALL report it; no source SHALL be replaced by another silently. An
unavailable source SHALL NOT be selectable.

### RES-MIND-002 — Raw data

Samples SHALL be taken on a fixed schedule of 100, 250, 500 or 1000 32-bit
samples a second that does not depend on the display or on the user, and
every sample SHALL be written unchanged to a binary file on the card, with a
header that records the experiment number, source, its class and entropy
state, rate, window length, planned length, condition, mode, target,
visualization, the category of a category target, how the condition was
assigned, seed of the software source, firmware version and the audio
that was running. Samples that could not be taken or stored SHALL be
recorded as a gap with their number, and pauses as such. The file SHALL end
with the totals and a checksum; a file without that end SHALL be recognised
as interrupted, read up to its last complete record and summarised as
interrupted. Collecting SHALL allocate its memory only while an experiment
runs, SHALL NOT run in or be waited for by the audio path, and SHALL refuse
to start when the card has not the room. Experiment files SHALL be deleted
only by an explicit action of the user, confirmed by a second press. The
samples of an experiment SHALL be exportable as text, one sample a line, with
gaps and pauses in their place.

### RES-MIND-003 — Statistics

One engine, independent of every picture, SHALL compute from the raw
samples: bit balance with the proportion of ones, its standard score, a 95 %
interval and a two-sided probability; for a directed experiment the score
towards the target and its one-sided probability - for a direction the bit
balance with its sign, for a category (one of eight outcomes of a sample,
from its three lowest bits) the count of that category against its share of
one in eight; the runs of identical bits
against expectation and their lengths; the distribution of byte values
against a uniform one; the agreement of bits at lags of 1, 2, 8 and 32; and,
over fixed windows, the scores, their mean, variance and largest value, the
number beyond 1.96 with the number expected by chance, a threshold corrected
for the number of windows, and the correlation of successive windows. Two
conditions SHALL be compared by the difference of their proportions with its
interval. Replaying a raw file SHALL give exactly the statistics of the run.
The summary SHALL say that scores are against ideal fair bits and that a
small probability is not evidence of a cause.

### RES-MIND-004 — Experiments

An experiment SHALL have a condition (baseline, meditation, control or sham)
and a mode: directed, with a target chosen before collection starts (more
ones, more zeros, or one of eight categories), or open, with none. The
condition SHALL be chosen by the user, or drawn by the device between
meditation and control: at random for each run, or from balanced blocks of
four runs with two of each in an order drawn at random, kept across
restarts. A drawn condition SHALL be shown before its run starts and SHALL
NOT be drawn again until a run has used it; the way it was assigned SHALL be
recorded. A factory session MAY be chosen to start with the run. The target, the source and every other setting SHALL be
fixed when the experiment starts and SHALL NOT be changeable until it has
ended. Every experiment SHALL be kept and listed, whatever it shows; none
SHALL be hidden or dropped. Summaries SHALL be exportable as one table.

### RES-MIND-005 — Pictures

A picture SHALL be a reading of the statistics or of recorded samples and
SHALL NOT be able to change either. Score pictures (Orb, Balance, Star,
Flame, Pendulum, Vortex) SHALL show one number, the standard score of the
bit balance - towards the target in a directed experiment, towards "more
ones" in an open one - linearly, with a score of zero as a marked neutral
state, no side favoured, and a limit at a score of 3; because the number is a
score and not a running sum, nothing SHALL drift outwards by itself. Motion
MAY be smoothed without changing the measured value. Pattern pictures (Tree,
Mandala, Lotus, River, Waterfall, Labyrinth) SHALL be built from recorded
samples, one step a window, SHALL say on the screen that they are a pattern
and not a score, and SHALL be the same whenever the same samples are played
again. Drawing SHALL be direct and partial, allocate nothing per frame, and
SHALL NOT affect the sampling schedule.

### RES-MIND-006 — Mindfield screens

Mindfield SHALL be reached from one MINDFIELD entry on the ADV tab and SHALL
have: a home screen; a source screen that shows each source's class, entropy
state, rate and limitation and lets only an available source be chosen; a
set-up screen for mode, target, condition (or its draw), rate, length,
picture and meditation session, closed while an experiment runs; an active screen with the picture, the time, the
number of samples, whether it is being recorded, pause, resume and stop, and
no score in figures; a result screen with the samples, the observed and the
expected proportion, its interval, the scores and probabilities, the window
figures with the corrected threshold, the comparison with the newest
baseline of the same source, and how the experiment ended, from which the
experiment's samples can be written as text and the experiment deleted; and a history of
the experiments on the card, newest first, from which any can be opened,
played again through its picture, summarised if it was interrupted, and
exported. No screen SHALL need text entry.

## Deliverables

### RES-DOC-001 — Project documentation

The project SHALL include build instructions, a dependency list with versions,
hardware wiring and GPIO documentation, DAC and amplifier wiring, battery
documentation, the SD layout, the configuration format, the API, firmware
update instructions, a troubleshooting guide, test results and a bill of
materials (§20).
