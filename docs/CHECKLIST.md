# Checklist for a person

Everything the firmware does has been built, host-tested and, mostly, run on
the board through serial commands and injected touches. What no instrument
can say is whether it **sounds right and reads well**. This list is for a
person with the device, a Bluetooth headset and a card with a few sound
files. Each item says what to do and what to listen or look for. Note
anything that is not as described, with the screen and what you did; a
photo of the screen helps.

About an hour for the whole list. Firmware 0.14.0 or later.

## Before you start

- [ ] Headset connected (HOME shows its name), volume on HOME at about 30 %.
- [ ] A card with at least two MP3 or WAV files in one folder.

## Tone (HOME, FREQ)

- [ ] **ON**: the tone fades in, no click. Left and right ear differ a
      little in pitch; the beat is heard as a slow pulse.
- [ ] **OFF**: fades out, no click.
- [ ] FREQ: change the primary by +10 and -10 while it plays. The pitch
      glides; no click, no jump.
- [ ] FREQ: change the beat by +1 and -1. The pulse speeds up / slows down
      smoothly.
- [ ] Tap the frequency value to step through the presets: each one a
      smooth change.
- [ ] HOME: the rings pulse at the beat; the line at the bottom says
      "On: tone".

## Noise (FREQ, bottom row)

- [ ] White, pink and brown: each sounds as expected (white hiss, pink
      softer, brown a low rumble); switching is not abrupt.
- [ ] - and + change its level; HOME says "On: tone noise".

## Sound files (SND)

- [ ] Open a folder, tap a file: it plays; the status line counts up.
- [ ] PAUSE / PLAY: pauses and resumes where it was, no click.
- [ ] Let a file play to its end: the next one in the folder follows.
- [ ] |< and >| go to the file before and after; at the ends they go round.
- [ ] Tone and file together: both audible, no distortion at the highest
      volume you would use.

## Bluetooth

- [ ] HOME → BT: FORGET THIS DEVICE disconnects. Switch the device off and
      on: the headset is not reconnected by itself. Pair it again from the
      list.

## Sessions (SESS)

- [ ] Choose a program, START: the frequencies move over the minutes; the
      end fades out.
- [ ] Timer: stops by itself after its length.

## Studio (ADV → ADVANCED)

- [ ] **Layer mixer**: each layer on/off and level does what it says;
      fades are smooth.
- [ ] **Golden partials** (mixer): two extra tones; pleasant or not, but no
      rough or buzzing sound.
- [ ] **Breathing**: the screen shows inhale, hold, exhale on time; with
      modulation the sound swells and falls with it.
- [ ] **Session builder**: build two stages, store in a slot, load it, run
      it.
- [ ] **Sequence**: run the Solfeggio sequence; each step changes smoothly.
- [ ] **Resonance Lab**: phase, inversion, width, delay, alternation each
      change the sound audibly; A/B switches between two settings; MATCH
      makes them equally loud.

## Mindfield (ADV → MINDFIELD)

- [ ] Source: ESP32 hardware RNG chosen, "Physical entropy: yes".
- [ ] A one-minute Open / Baseline run with the Orb: the orb wanders about
      the middle; no score is shown while it runs; the result appears by
      itself at the end.
- [ ] Look at each of the twelve pictures for a few seconds (Picture in
      the set-up): each draws cleanly, nothing flickers or leaves marks.
- [ ] Result: both pages readable; MORE turns the page; nothing cut off.
- [ ] REPLAY plays the run again through its picture.
- [ ] Set-up, Target: More ones, More zeros, Category 1 ... 8.
- [ ] Set-up, Condition past Sham: Random M/C. START reads DRAW CONDITION;
      the draw is shown; START MEDITATION (or CONTROL) begins the run, and
      the result says "(drawn)".
- [ ] Set-up, Session: choose one; START starts the session with the run.
- [ ] Result, page 2: TEXT FILE saves `EXPORTS/Ennnnn.CSV`; open it on a
      computer: one line a sample.
- [ ] Result, page 2: DELETE asks "SURE? TAP"; tapping DONE instead keeps
      the experiment; a second DELETE removes it and HISTORY no longer
      lists it.
- [ ] HISTORY: paging, opening an old experiment, EXPORT.
- [ ] DONE on a result stops all sound.

## Screens and help

- [ ] On every screen the title is readable and clear of the "?" button.
- [ ] "?" opens help for that screen; ALL TOPICS lists 17 topics; every
      page is readable and nothing runs off the edge.
- [ ] Buttons are large enough to hit without hitting the neighbour.
- [ ] The screen dims after the set time and wakes on a touch.

## Restart

- [ ] Switch off while the tone plays and on again: it comes back silent,
      with the frequencies, volume and studio settings as they were.
- [ ] Switch off during a Mindfield run; after the restart, HISTORY →
      RECOVER makes a result for it.
