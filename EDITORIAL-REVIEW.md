# Editorial review · Edition 0.5

Reviewed 11 December 2026. The field test for the writing was whether a reader could choose a next action from an observation. The reference test was whether a reader could recover a value with its units, scope and source. The reading test was whether the text gave the reader a question worth investigating and evidence with which to answer it.

| Section | Effectiveness before revision | Improvement made |
| --- | --- | --- |
| Overview | The contents served readers who knew the chapter titles. A reader with a silent receiver had to infer which chapter to open. | Added direct routes into the silence checklist, dial conversions and historical archives. |
| 00 · First reception | The scheduled example and recovery table worked. The physical attachment sequence differed between the workbook and walkthrough, and “enter the frequency” assumed knowledge of the dial. | Aligned the bias-T check before attaching the RF lead, gave the digit-wheel action and Hz readout, and added a stopping point for a partially successful first session. |
| 01 · Hardware | The wiring diagram identified both power paths. It offered little help for the common observation that a station changes when someone touches the controller. | Clarified the initial connection order and added a three-way diagnostic for coupling, cable routing and an intermittent connection. |
| 02 · Debian | Installation and dependency checks were already actionable. After an upgrade, readers were asked for a baseline without a compact way to collect it. | Added an inspection command for the installer, a repeatable host and clock inventory, and examples of how a changed audio sink and unstable USB enumeration lead to different tests. |
| 03 · Operating controls | The control table covered routine use. The mode lookup omitted synchronous AM despite later procedures relying on it. Adjacent-channel interference was described without showing how a neighbouring carrier outside the filter could still be audible. | Added SAM to the mode reference and worked through a 5 kHz channel separation, filter edges, one-sided rejection and a co-channel alternative. |
| 04 · Reception | Placement and propagation were explained, but the reader had to infer what a persuasive A/B/A result would look like. | Added an explicitly illustrative three-reading comparison. The weaker carrier wins on readability because noise falls further, followed by a contrasting fixed-antenna fade. |
| 05 · Signal identification and history | The calendar, dated reports and archive sources were well differentiated. The historical section needed a way to interrogate provenance when a familiar clip resurfaces. | Added a comparison of a recording, a superseded schedule and a programme catalogue, with a method for documenting an uncertain recording date. Kept contemporary reports dated. |
| 06 · Logging and recording | The blank form was useful. The automation section was largely a future promise, and storage guidance offered no quick planning figures. | Replaced the placeholder with a timed capture and observable failure states. Added three storage calculations, an illustrative tentative ID, replay and integrity checks. |
| 07 · Fault tracing | The symptom matrix was broad and the USB diagnostics were detailed. Readers still needed a way to choose between several plausible causes and decide when a repair was proven. | Added worked cases for output routing, recording-only gaps and silence after moving the station. Each ends with a repeat test of the original failure. |
| 08 · Reference register | The register linked to maintainers and correctly identified the gap in GA800 manual availability. It was slower to use for calculations at the receiver. | Added a seven-row conversion card covering dial units, passband edges, wavelength, bins, ppm, storage and the UTC date boundary, plus a level-unit lookup. |
| 09 · Measurement bench | The two-carrier code made a good reproducible experiment. Its decimal output invited a stronger precision claim than the FFT grid supports. | Compared the true 40 Hz separation with the 35.16 Hz grid estimate, added a one-variable repeat and connected the exercise to the history of broadcast frequency standards. |
| 10 · Workbook | The twenty procedures already specified equipment actions and checks. Finding exercise 18 on a phone required scrolling past unrelated work. Some readers also needed a useful path when no broadcast was audible. | Added individual exercise links, routes for live and offline sessions, an explicit file-size command, an identification clue for time broadcasts and a worked median/range check. |

## Decisions within the section review

- In chapters 00–02, retain the dated broadcast example and vendor support distinction. A successful software build cannot establish Debian hardware compatibility. Keep USB detection, sample acquisition and audible demodulation as separate checkpoints.
- In chapters 03–04, retain the sequence of display, controls, placement and propagation. Supply numerical cases at the point where a reader must choose between turning gain up, narrowing a passband or moving the loop.
- In chapter 05, preserve the distinctions among predicted schedules, contributor observations, recordings and historical evidence. A more comprehensive catalogue would still require continuing dated observations. Readers have links to the maintainers for that purpose.
- In chapters 06–08, keep the field form, symptom tables and maintainer register accessible independently. Add worked interpretations where a blank form or a list of links leaves the operator to guess what success looks like.
- In chapter 09, keep the mathematical file experiment separate from live reference measurements. The definitive evidence for a synthetic tone is its generator. For an on-air signal the record must include identification, settings and uncertainty.
- In workbook exercises 01–05, audit the transition from unplugged equipment to repeatable recall. In 06–10, check for a useful outcome with weak reception and a way to separate identity from frequency. In 11–15, check that an operator can reverse each intentional change. In 16–20, check that each result states what was measured and the limits on the conclusion. Preserve the twenty numbered procedures and their checkpoints.

## Remaining evidence gaps

A physical GA800/RSP1B session on Debian is still required to document hardware-revision markings, exact controls for a tested software build, real room noise and receiver performance. The examples added in this edition are illustrative calculations or interpretations of generated data. A full-resolution screenshot set and a verified manufacturer-issued standalone GA800 manual remain unavailable in this edition.

## Edition 0.7 illustrated reading pass

Reviewed each chapter for a question that readers had to answer from prose alone. The overview now points directly to all 24 drawings. Search indexes each illustrated explanation and offers example queries. The figures use local assets with alternative text and links to full-size views.

| Chapter | Question addressed in the revision | Main illustration |
| --- | --- | --- |
| [00-first](handbook/00-first.md) | Trace RF, USB and recovered sound separately at first power-up. | From loop to loudspeaker |
| [01-hardware](handbook/01-hardware.md) | Find the DC source on each side before mating the SMA connector. | Two power paths at the desk |
| [02-linux](handbook/02-linux.md) | Distinguish USB enumeration from an active stream and desktop playback. | What each Debian check proves |
| [03-operation](handbook/03-operation.md) | Read time and frequency along different axes on a waterfall. | One AM station on a waterfall |
| [04-reception](handbook/04-reception.md) | Connect the two nulls in an ideal response to an indoor rotation test. | Turn the loop through a noise null |
| [05-signals](handbook/05-signals.md) | Use the published E03 recording to test a format identification. | Hear the sequence in the E03 archive |
| [06-logging](handbook/06-logging.md) | Locate the recorder relative to demodulation before choosing a file type. | Where audio and IQ recordings branch |
| [07-troubleshooting](handbook/07-troubleshooting.md) | Use fresh rows and hiss as independent fault observations. | Locate silence with two observations |
| [08-reference](handbook/08-reference.md) | Translate a schedule entry into the digits and step size on the dial. | One dial reading in three units |
| [09-lab](handbook/09-lab.md) | Relate FFT length to observation time and I/Q coordinates to sample magnitude. | How FFT bin spacing changes |
| [10-workbook](handbook/10-workbook.md) | Give all twenty exercises a diagram to consult at the desk. | The A–B–A test at the listening desk |
| [11-portable](handbook/11-portable.md) | Separate laptop charger state from the receiving location. | Separate site and power changes |
| [12-paths](handbook/12-paths.md) | Explain why the listener halfway along a path may miss a station. | A one-hop HF path through the ionosphere |
| [13-passband](handbook/13-passband.md) | Connect the AM envelope in time to the filter boundaries in frequency. | Read a 6 kHz AM passband |
| [14-recordings](handbook/14-recordings.md) | Count both components of a complex sample when budgeting space. | Byte budget for a complex sample |
| [15-time](handbook/15-time.md) | Follow a time marker through the RF path, buffer and speaker. | Where a received time tick can be delayed |
| [16-reports](handbook/16-reports.md) | Interpret a low SINPO digit using a listening observation. | Read a SINPO report one digit at a time |
| [17-debian](handbook/17-debian.md) | Distinguish a temporary write backlog from an exhausted disk. | What a recording buffer does during a stall |
| [18-cases](handbook/18-cases.md) | Work out the different displacements of a centre spur and a mirror. | Compare a fixed carrier and a centre spur |
| [19-waveform](handbook/19-waveform.md) | Account for the extra zero-crossing sample at the gap boundary. | Locate the silent interval in the test file |
| [20-archives](handbook/20-archives.md) | Distinguish two copies of an aircheck from independent reception evidence. | How two copies can share a single witness |
