# Numbers-station frequency appendix

**Start here.** If you already hear a signal, [look up the dial in kHz](#section-4) and compare the candidates. To plan a session, [choose a predicted UTC slot](#section-3). For a public programme, [look up its broadcast time, language and target area](#section-5).

Before reusing a listening plan, [look up changes since the previous edition](26-frequency.md#edition-changes) and compare the UTC time and dial with the current listing.

MONITORING-SNAPSHOT

## From a listing to a listening session

**Section summary.** Choose a dated transmission, set the RSP1B to its published dial frequency and detector, and collect enough audible evidence to describe what arrived.

1. Find today's **UTC date** and time. On Debian run `date -u '+%F %R UTC'`. Open the calendar below, filter by that date, and choose a start a few minutes ahead with a numerical dial and an explicit mode. Keep the station code, time and frequency together. A row marked **Search** has no predicted dial.
2. Start the RSP1B stream in SDRconnect and check that new lines appear on the waterfall. With the GA800 controller powered and receiver bias-T off, check a familiar broadcast first. Return to the scheduled frequency. If the application displays MHz, divide the table value in kHz by 1,000. For example **7,842 kHz = 7.842 MHz**. [First reception and receiver controls](03-operation.md)
3. For USB speech, select USB and begin with a roughly 2.4–3 kHz speech passband. For AM speech, centre the filter on the carrier and try a total width of about 6 kHz. For CW, select the CW detector and adjust the pitch until the keying is clear. For digital modes, consult the station profile for tone spacing, occupied width and reference convention before changing the dial. [Read the passband](13-passband.md)
4. Tune to the channel two minutes before the listed UTC start. Listen through the beginning for repeated calls, syllable cadence, Morse spacing or a change from voice to data. Compare the *sequence* with a recording in the linked station profile. If you missed the opening, record which part you actually heard and compare the ending. If you hear only a tone or see only a carrier, record the UTC, frequency and mode and mark the station unidentified.
5. In the [operator log](operator-log.html), enter the UTC date, time, dial, detector, filter width and recognition cues. “Scheduled, carrier only” and “heard spoken ID” are different results. If the channel is quiet, **check the UTC date, sideband and another known station** on a nearby band before changing antenna settings.

> [!NOTE]
> **USB dial frequency and audio pitch** <!-- note-the-pitch-in-your-headphones-is-a-second-frequency -->
>
> In USB, a component 1 kHz above the dial frequency can produce a 1 kHz audio tone. If you centre the receiver on the strongest line of a digital signal, the resulting audio frequencies may differ from those obtained at the published dial setting. Record the dial frequency and detector before moving the tuning cursor. Measure the spacing between tones separately.

**Key points · First session**

- Choose a UTC date with a numerical dial and a detector you can set.
- Record the strongest identifiable cue and any disagreement with the prediction.

## Station directory and recognition guide

**Section summary.** Look up a designation for its characteristic sound, receiver mode, status and original profile. The index and individual profile can carry different activity labels. Dated log and calendar evidence appears in the following tables.

MONITORING-STATIONS

> [!NOTE]
> **Distinguishing ENIGMA station designations** <!-- note-the-same-voice-can-have-several-names -->
>
> ENIGMA designations describe sounds and transmission families that listeners can distinguish. Two entries can share a voice or a format. A nickname such as “English Man” alone cannot distinguish E06 from E07. Compare the language, the length and repetition of the opening call, the ending and the UTC slot. Preserve a suffix such as the “a” in M01a when the evidence supports it. [Priyom guide to the designations](https://priyom.org/number-stations)

**Key points · Recognition**

- Follow a station's profile for its format, examples and published activity pages.
- Treat a catalogue status, a prediction and a dated report as three separate pieces of evidence.

## Predicted transmissions by UTC date and time

**Section summary.** Each row gives a station, a UTC start, the dial or search status, and every date on which that particular entry appears in the refresh window. Dates with the same time and source description share one row.

MONITORING-CALENDAR

> [!NOTE]
> **Last-used frequencies in Priyom search entries** <!-- note-why-yesterday-s-channel-can-lead-you-astray -->
>
> Priyom marks some calendar entries “Search” and sometimes adds a last-used frequency. The start time is predicted, but the dial frequency for this transmission is unknown. It is possible to hear a real signal on the old channel and still have the wrong station. The calendar keeps that number in the note. The frequency index marks it as a historical lead. Recheck the original calendar if the window printed in your edition has ended.

**Key points · Calendar**

- Read the full date, conditional wording and mode. UTC midnight starts a new day.
- Use the calendar CSV for one record per occurrence, including the full source description.

## Frequency index in ascending kHz

**Section summary.** Find an exact dial, including fractional kHz. Each row distinguishes dated predictions, monitor log entries, profile frequencies, published timetable channels and last-used hints. Use the directory above for listening cues.

MONITORING-FREQUENCIES

> [!NOTE]
> **Reported precision of dial frequencies** <!-- note-what-a-decimal-point-in-a-log-can-tell-you -->
>
> A station heard at 2,974.6 kHz and one reported at 2,975 kHz will occupy separate rows. Averaging or rounding the two would destroy the original observations. The difference can reflect tuning convention, receiver calibration or a transmitter change. Compare detector, time, cadence and the original reports before you treat nearby rows as a match.

**Key points · Frequency lookup**

- A dated log belongs to that session. Its count is the number of source entries for that dial and designation.
- A continuous tuning range stays in the directory. Its endpoints do not become two scheduled channels.

## Clandestine and cross-border broadcast timetable

**Section summary.** Find programmes by name, UTC interval, language, target and frequency. EiBi labels clandestine broadcasters with the country code CLA. Other named cross-border services retain their own country code.

Begin with AM and tune to the listed carrier. For a crowded channel narrow the filter until adjacent audio falls away, then **listen through a programme boundary** for a spoken name, interval music, a website address or an announcement repeated in another language. Use the language and target to narrow candidates. Parallel audio on two listed frequencies can corroborate a programme, although relays may be delayed. [How to document a programme identification](16-reports.md)

| Programme to compare | What to listen for | Independent check |
| --- | --- | --- |
| Voice of Tibet | Look for a Tibetan-language bulletin across the short intervals in the timetable. Stay through the end of a slot, then try the dial in the following interval. | Compare the day's topic and voice with the [broadcaster's audio and shortwave listings](https://vot.org/). |
| Radio Tamazuj | Listen for news of Sudan or South Sudan in local Arabic. Note one story, a name or the opening announcement. | Match it against the [programme archive described by Tamazuj](https://www.radiotamazuj.org/about-us). |
| Radio Dabanga | Listen through the transition into the news for the station's name. Write down a distinctive phrase or item before comparing the programme. | Check the date and UTC column of [Dabanga's own frequency table](https://www.dabangasudan.org/en/broadcasts). Its publication date may differ from EiBi's. |

MONITORING-PROGRAMMES

> [!NOTE]
> **End dates and reception dates in EiBi listings** <!-- note-an-end-date-and-a-last-heard-date-can-share-one-cell -->
>
> EiBi writes a seasonal start or end as day and month. Thus 0911 means 9 November. A bracketed value gives the month and year of a monitoring report instead. For example [1126] means November 2026. An end field containing both carries two facts. Carry-forward entries may retain reports several years old. A recent download date tells you when the list was retrieved. The bracketed date tells you how recent the evidence in that row may be. [EiBi field definitions and code tables](http://www.eibispace.de/dx/README.TXT)

**Key points · Broadcast timetable**

- Apply the UTC interval, day mask, season and validity fields together.
- Verify a programme with on-air material. CLA is a publisher classification and the target is the intended audience.

## Sources, coverage and updates

**Section summary.** Use the source dates to decide whether a printed slot still applies. To see which listings changed, compare the previous and current entries below.

For designations or activity reported since this edition, open the [current ENIGMA 2000 newsletter](http://www.signalshed.com/newsletters/CEN.pdf), the [ENIGMA issue archive](https://priyom.org/enigma-2000) or [Numbers & Oddities reports and recordings](https://www.numbersoddities.nl/).

MONITORING-SOURCES

### Changes to published listings

**Section summary.** Compare the source dates and the added, removed or amended rows before updating a saved listening plan.

MONITORING-CHANGES

Compare the **station and UTC** with your bookmark, then read the old and new source wording. A last-used dial and a predicted dial carry different meanings. If a time moves, the old slot can appear as removed and the new slot as added. A removed listing describes the publisher’s records. It cannot establish that a transmitter closed. The comparison covers Priyom calendar slots, timetable and profile frequencies, and the selected EiBi broadcast rows. Recent reception counts remain in the frequency index.

> [!NOTE]
> **Coverage of the frequency appendix** <!-- note-why-a-complete-extraction-still-has-a-boundary -->
>
> An irregular transmitter can change channels before anyone files a report. A seasonal table can retain a channel after a station goes quiet. A new designation can appear in a newsletter before it reaches a catalogue. Each download therefore states its source and time window. If you find an unfamiliar signal, keep the recording or notes under a provisional description until independent evidence supports a name.

**Key points · Sources**

- Use the published register, calendar and log archive for their distinct purposes.
- Each successful refresh replaces the complete edition of the tables. An offline copy retains its displayed date.

**Chapter key points**

- Start with the directory for recognition, the calendar for a session and the ascending frequency index for an unknown dial.
- Preserve UTC dates, exact frequency, detector and uncertainty in your own log.
- For public programmes use EiBi's language, target, day and validity codes alongside an audible identification.
