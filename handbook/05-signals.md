# Numbers stations and clandestine radio

**Start here.** If you have a scheduled time and a station code, [follow one calendar entry from dial setting to log entry](#section-2). If the signal carries news, music or political speech, [check the cross-border broadcast listings](#section-6).

[Open the UTC timetables and current frequency-list directory](21-timetable.md).

Use the [searchable numbers-station frequency appendix](26-frequency.md) for individual dials, dated predictions, recent reports and cross-border programme schedules.

A voice reading groups, a political programme broadcast from exile, and a transmitter sending a repeating tone raise three different identification questions. For a numbers station, compare the transmission format with a documented recording. For a public programme, look for an announcement and a broadcaster’s schedule. For a repeating tone, begin with its bandwidth and timing and leave its purpose open.

## 5.1 Where to look, and what each source can tell you

**Section summary.** Choose the source according to the question: expected transmission, reported reception or recorded example.

| Question | Source to open | What to do there |
| --- | --- | --- |
| What numbers stations are predicted this week? | [Priyom station calendar](https://priyom.org/number-stations/station-schedule/) | Check the displayed time zone, then follow the station identifier to its profile. Record the applicable day and month. |
| Has anyone actually reported that signal? | [Numbers & Oddities log databases](https://www.numbersoddities.nl/files.html) | Open the annual CSV, select the station code and compare several dates. The columns distinguish frequency, UTC, mode and contributor. |
| What changed recently? | [Numbers & Oddities update index](https://www.numbersoddities.nl/whatsnew.html) | Look for a dated log release, newsletter or new recording. On 5 December 2026 the editor listed issue 350, refreshed the 2026 log and added November F06a material. |
| Where are longer monitoring accounts? | [ENIGMA 2000 newsletter archive](https://numbersoddities.nl/enigma-newsletters.html) | Choose an issue covering the month in question. Look for the individual report and its qualifications. |
| What does a digital or Morse example sound like? | [Priyom digital index](https://priyom.org/number-stations/digital) · [Morse index](https://priyom.org/number-stations/morse) | Compare a published sample with a second sample in the same family. Use the active and inactive sections separately. |
| Which public broadcast could share this frequency? | [EiBi seasonal lists and station codes](http://www.eibispace.de/) | Check the season at the top of the list. Compare the entry with the broadcaster’s own timetable. Note if two websites reproduce the same underlying list. |
| Was this station genuinely clandestine? | [University of Texas Radio Venceremos collection](https://archives.lib.utexas.edu/repositories/5/resources/263) · [Hoover broadcast archives](https://www.hoover.org/library-archives/collections/radio-free-europeradio-liberty-records) | Look for production records, institutional provenance and surviving programmes. An unfamiliar language or a foreign transmitter site establishes little by itself. |

> [!NOTE]
> **Broadcast schedules and reception reports** <!-- note-the-listener-who-never-heard-the-transmitter -->
>
> A schedule records what a broadcaster plans to transmit. A reception log records what a listener heard at a particular place and time. Keep the published listing and the on-air identification in separate fields so you can compare them later.

**Key points · 5.1 Where to look, and what each source can tell you**

- A calendar predicts a window; a dated log reports one listener’s observation.
- Use a labelled recording to learn a format before searching for it live.

## 5.2 Follow one entry from calendar to evidence

**Section summary.** Carry the timetable’s month, weekday, time zone and mode through to your log.

1. Open the Priyom calendar and note the time zone it displays. Use UTC in your notebook. On Debian, `date -u` gives the current UTC date as well as the hour. Around midnight the weekday can differ from the one on your wall calendar.
2. Open the station profile and its full schedule. Check the **month column**, weekday, frequency unit and the page’s legend. On the E11 schedule, italic entries are old slots awaiting an update. Convert kHz to MHz by dividing by 1000. [E11 schedule and legend](https://priyom.org/number-stations/english/e11/schedule)
3. Check the profile’s emission mode. For example, USB means *upper sideband* here. Use a published recording to learn the cadence of the opening, pauses between groups and closing pattern. Silence between groups should remain audible when comparing examples. [E11 profile and audio](https://priyom.org/number-stations/english/e11)
4. Open the annual log as a semicolon-delimited table. Search the exact code and compare dates, UTC and frequency. Check whether several websites cite the same contributor. An entry in two databases may represent one observation.
5. Save your conclusion with its evidence. “Listed for this month”, “reported on this date” and “recognisable in this archive recording” answer different questions. For live reception, check the rules in your jurisdiction first. Published recordings provide a way to do the whole identification exercise offline.

**Worked cross-check.** Priyom’s November/December E11 table lists Monday at 07:45 UTC on 10213 kHz. The Numbers & Oddities log contains an E11 entry at 07:45 UTC on Monday 30 November 2026 on that same frequency in USB. This establishes agreement for one historical slot. To look up next month, return to the relevant month column. [Schedule](https://priyom.org/number-stations/english/e11/schedule) · [Annual observation data](https://www.numbersoddities.nl/Numbers-database-2026.csv)

### Practice reading a seasonal schedule

**Section summary.** Treat the frequency as just one field in a dated schedule row.

These examples are taken from non-italic rows in Priyom’s E11 timetable, edited 14 November 2026. All times are UTC. Read across the row again when the month changes. [Full schedule and update date](https://priyom.org/number-stations/english/e11/schedule)

| Days | UTC | November–December example | March–April comparison |
| --- | --- | ---: | ---: |
| Saturday and Sunday | 07:00 | 5371 kHz | 9079 kHz |
| Monday and Thursday | 13:00 | 4909 kHz | 5371 kHz |

Notice how 5371 kHz appears in both examples but belongs to **different time slots in different months**. Keeping season, UTC and weekday together prevents a plausible but mistaken match.

**Key points · Practice reading a seasonal schedule**

- Check the season, weekday and UTC interval together.
- A reserve channel need not transmit simultaneously.

### Hear the sequence in the E03 archive

**Section summary.** Listen for a sequence of identifiable events in the released E03 recording.

![The archived E03 transmission progresses from a repeated tune and identifier through chimes and paired groups to its close.](../docs/assets/05-signals.svg)

**Figure reading.** Follow opening, groups and close in the archived Lincolnshire Poacher recording. Use the change from tune to spoken identifier as the first landmark. In a complete transmission, six chimes introduce the paired groups and six more mark their end. An excerpt may start halfway through the sequence.

Try this with the recording on the [Priyom E03 archive page](https://priyom.org/number-stations/english/e03). Listen once for transitions and write rough elapsed times before looking at the format table. On a second pass ask which features survive poor audio. Repetition and the transition from music to voice may still be recognisable after individual digits become indistinct. A short excerpt might begin in the middle, so missing the tune proves little. E03 is listed as inactive. Its archived format is a listening exercise. For a contemporary claim, keep the [dated monitoring report and its provenance](20-archives.md#section-3) alongside your own notes.

> [!NOTE]
> **Recognition cues in a partial E03 recording** <!-- note-a-signature-that-survives-a-damaged-recording -->
>
> Priyom’s E03 format gives the opening tune a substantial role before any paired groups are heard. A short archive excerpt can omit that opening entirely. In that case the chimes and repeated groups provide other landmarks. The profile records the last report in July 2008, which gives the clip historical context when it turns up in a modern playlist. [Priyom’s E03 archive](https://priyom.org/number-stations/english/e03)

**Key points · Hear the sequence in the E03 archive**

- Write down the interval signal and voice sequence separately.
- An archived recording establishes past activity.

**Key points · 5.2 Follow one entry from calendar to evidence**

- The same station family can change frequency with the month.
- Write down a non-reception with its listening interval.

## 5.3 Active voice families

**Section summary.** Voice-family labels describe observed transmission formats. Learn the call-up before attempting an identification.

The following profiles carried active status when checked on **11 December 2026**. Identifiers are monitoring-community labels. Operator groupings below follow Priyom’s catalogue. A code can designate a mode within a family, so counting codes will overstate the number of independent operators.

| Code | Recognition clue | Published reference |
| --- | --- | --- |
| E11 | English voice. The spoken separator gave rise to the nickname *Oblique*. Compare the opening with S11a. | [E11 profile, samples and schedule](https://priyom.org/number-stations/english/e11) |
| S11a | Russian-language voice in the same Polish 11 family. The language of a voice alone cannot establish the transmitter country. | [S11a profile and audio](https://priyom.org/number-stations/slavic/s11a) |
| E06 | English voice in Priyom’s Russian 6 family. Its catalogue nickname overlaps with E07, so preserve the code when searching logs. | [E06 profile](https://priyom.org/number-stations/english/e06) |
| E07 | A different English voice format. The profile describes repeated transmissions spaced 20 minutes apart and documents an unusual 2021 voice test. | [E07 profile and recordings](https://priyom.org/number-stations/english/e07) |

> [!NOTE]
> **Comparing recorded voices** <!-- note-what-a-voice-can-and-cannot-identify -->
>
> A recorded voice can be reused in many messages. Compare cadence, the spacing of repeated groups and the arrangement of opening and closing sounds on released recordings. An accent heard through fading is a much less stable clue. Keep the monitoring family label separate from any proposed identity of the person speaking.

**Key points · 5.3 Active voice families**

- Compare the voice, cadence and grouping with released examples.
- Similarity of language alone is weak evidence of a family.

## 5.4 Morse and digital families

**Section summary.** Begin with carrier behaviour before assigning a Morse or digital identifier.

| Code | Form to compare | What the reference contributes |
| --- | --- | --- |
| M01 | Keyed Morse | A narrow keyed carrier can be rendered as a tone in CW mode. Compare the opening rhythm with the [M01 profile](https://priyom.org/number-stations/morse/m01). |
| M14 | Keyed Morse | Compare a second Morse family and its relationship to voice and digital formats. [M14 profile](https://priyom.org/number-stations/morse/m14) |
| F01 | Frequency-shift keying (FSK) | Energy moves between tone positions. Use the profile to distinguish a named format from the broad modulation class. [F01 profile](https://priyom.org/number-stations/digital/f01) |
| F03 | Two-tone and multitone frequency-shift variants | Several recordings are available with their symbol rates and tone spacing. Compare two variants at the same playback speed. [Polish 11 digital reference](https://priyom.org/number-stations/operators/polish-11/digital-modes) |
| P03 | Phase-shift keying (PSK) | The reference includes both binary and quadrature variants. Their information is carried in phase changes, so counting visible tones is a poor identifier. [P03 reference recordings](https://priyom.org/number-stations/operators/polish-11/digital-modes) |
| F06a | Digital format appearing in monthly collections | The November 2026 collection provides a dated comparison set. [Monthly files](https://www.numbersoddities.nl/files.html) |

> [!NOTE]
> **Morse timing and receiver tuning** <!-- note-rhythm-survives-a-change-of-pitch -->
>
> In a recording of keyed Morse, modest tuning error shifts the audible tone while leaving the timing of marks and spaces largely intact. Timing can therefore be a better first comparison between two archived clips than exact pitch. Also check playback speed, since replay at the wrong rate changes both pitch and timing.

### Quick signal-identification table

**Section summary.** Classify modulation before assigning a station label.

| Visible or audible clue | Candidate | What to compare next |
| --- | --- | --- |
| Central line with varying energy on both sides | Conventional AM broadcast | Centre an AM passband and listen for intelligible programme audio and an announcement. |
| Speech energy concentrated on one side | Single-sideband voice | Compare the listed USB or LSB mode and dial frequency. An incorrect sideband makes speech hard to recognise. |
| A single narrow carrier keyed on and off | Morse or another keyed signal | Compare the rhythm and pauses with a labelled public recording. A steady repeating pulse alone gives little identification evidence. |
| Two or more alternating narrow tones | Frequency-shift keying | Compare tone spacing and timing with a known sample at the same waterfall scale. |
| Noise-like occupied channel | Digital broadcast, other data or interference | Check the broadcast schedule for DRM and compare bandwidth and duration before assigning a station name. |

**Key points · Quick signal-identification table**

- Multiple families can share a transmission mode.
- Use timing and a documented recording as additional evidence.

**Key points · 5.4 Morse and digital families**

- Choose a suitable listening bandwidth for a keyed carrier.
- A matching spectrum shape by itself cannot establish a digital protocol.

## 5.5 Reported activity with date, frequency and mode

**Section summary.** A monitoring database is a dated collection of reports with varying evidence.

These are selected **contributor reports** from the 2026 Numbers & Oddities CSV, reviewed 11 December. Use them to practise looking up a record or comparing modes. For a future listening window, use the current calendar. [Annual CSV](https://www.numbersoddities.nl/Numbers-database-2026.csv) · [Database index for later years](https://www.numbersoddities.nl/files.html)

| UTC date (2026) | UTC | kHz | Code | Reported mode |
| --- | --- | ---: | --- | --- |
| 27 October | 10:48 | 10755 | E06 | USB |
| 28 November | 10:20 | 16132 | E07 | USB |
| 29 November | 06:59 | 5465 | M01 | CW |
| 30 November | 05:10 | 21906 | S11a | USB |
| 30 November | 05:20 | 10243 | M14 | CW |
| 30 November | 07:00 | 12177 | F06a | FSK |
| 30 November | 07:45 | 10213 | E11 | USB |
| 30 November | 10:15 | 12177 | F01 | FSK |
| 30 November | 12:25 | 21906 | P03 | PSK |

On 30 November the same 12177 kHz channel carried reports of two different FSK codes three hours and fifteen minutes apart. On 21906 kHz the reports describe voice early in the day and phase-shift keying later. Saving just the frequency in a bookmark would lose the evidence that distinguishes both pairs.

> [!NOTE]
> **Two reports with one origin**
>
> Keep the contributor code when copying an observation. A monthly newsletter and an annual database can describe the same reception. Match date, UTC, frequency, mode and reporter before counting them as independent. If the calendar also matches, you have one observation consistent with one prediction. A second receiver in another location with a separately documented recording adds different evidence. [Numbers & Oddities collections](https://www.numbersoddities.nl/files.html)

**Key points · 5.5 Reported activity with date, frequency and mode**

- Read frequency units and the reporter’s mode field together.
- Preserve the original date when reusing a report as a future listening lead.

## 5.6 Finding political, exile and cross-border broadcasts

**Section summary.** Compare a service’s stated audience with independent listings of transmitter and frequency.

A *clandestine broadcaster* can conceal its location or sponsor while speaking openly to a large audience. An *exile news service* can openly identify its editors and lease transmitter time in a third country. Record the programme name, claimed origin, documented producer, relay site and target audience as separate fields. An empty field is preferable to guessing a location from the language.

| Public service to look up | Dated lead | Where to verify or update it |
| --- | --- | --- |
| Shiokaze (Sea Breeze) | The December 2026 EiBi-derived B26 listing includes a Wednesday English programme at 13:00 UTC on 6145 kHz aimed at North Korea. Regional lists can differ after a frequency change. | [Seasonal schedule](https://skywavedx.com/shortwave/shiokaze) · [Nagoya DXers Circle, Japanese schedules](https://ndxc.info/japanese/) |
| Furusato no Kaze | The Nagoya list dated 1 December 2026 includes a daily 01:00–01:30 **JST** slot on 6045 kHz. Subtract nine hours for 16:00–16:30 UTC on the previous UTC date. | [Japanese government programme information](https://www.rachi.go.jp/jp/shisei/radio/index.html) · [Nagoya timetable](https://ndxc.info/japanese/) |
| Radio Dabanga | The Sudan service publishes an Arabic-language timetable with separate UTC and local-time columns. Check the effective date of the particular table and any later announcement before using a frequency. | [Dabanga’s own broadcast timetable](https://www.dabangasudan.org/ar/broadcasts-ar) |

These are public programmes with named organisations. Their inclusion helps distinguish cross-border broadcasting from historic covert sponsorship. A scheduled listing describes the target audience; reception in Britain may be quite different. For an ambiguous signal, first look up other programmes on the same frequency at the same UTC time. A local buzzing sound or a second voice can also spoil reception. Classify the interference as unexplained until evidence supports a more specific cause.

> [!NOTE]
> **Radio Venceremos’s intended audience** <!-- note-the-intended-audience-is-part-of-the-history -->
>
> Radio Venceremos addressed listeners during the Salvadoran civil war. Its surviving programmes can be studied as radio made for an audience, including the choice of language and the subjects presented. The University of Texas finding aid places individual recordings in a collection. Start there when a repost labels a clip simply “clandestine”. [Radio Venceremos collection guide](https://archives.lib.utexas.edu/repositories/5/resources/263)

**Key points · 5.6 Finding political, exile and cross-border broadcasts**

- Programme producer, relay operator and physical site may differ.
- Convert local programme dates to UTC before comparing listings.

## 5.7 An archive tour through shortwave history

**Section summary.** Use contemporary recordings to distinguish what listeners heard from later explanations of a service.

| Period | Case and why it matters | Evidence to explore |
| --- | --- | --- |
| Second World War | British black-propaganda broadcasters such as *Soldatensender Calais* mixed music and familiar service news with material intended to influence German listeners. Entertainment and a convincing station identity were part of the broadcast design. | [University of Cambridge repository, historical study](https://api.repository.cam.ac.uk/server/api/core/bitstreams/6ff3a907-63cd-4677-aea5-40918477dc17/content) |
| From the 1950s | Radio Free Europe and Radio Liberty produced news and cultural programming for audiences across the Soviet bloc. Hoover describes roughly 10.5 million pages and more than 100,000 sound recordings in its collections. Production papers let a researcher compare what editors intended with what actually aired. | [Hoover Institution collection guide and audio](https://www.hoover.org/library-archives/collections/radio-free-europeradio-liberty-records) |
| 1981–1992 | During El Salvador’s civil war, Radio Venceremos broadcast news, interviews and analysis twice daily. A digitisation partnership begun in 2010 made surviving material available to later listeners. This is a documented example of a clandestine station addressing a public audience. | [Museo de la Palabra y la Imagen / University of Texas finding aid](https://archives.lib.utexas.edu/repositories/5/resources/263) |
| 2001–2002 | The FBI account of Ana Montes describes coded instructions received by shortwave. Her arrest in 2001 and guilty plea in 2002 provide evidence for one specific intelligence case. They do not identify the sender of a different recording. | [FBI case history](https://www.fbi.gov/history/cases-and-criminals/ana-montes) |
| July 2008 | E03, nicknamed *Lincolnshire Poacher* after its musical opening, was last reported that month according to Priyom. Its preserved schedule is a good example of how a detailed, authentic timetable can survive long after a station closes. | [E03 historical profile](https://priyom.org/number-stations/english/e03) · [Former schedule](https://priyom.org/number-stations/english/e03/schedule) |
| March 2011 | Priyom dates the last E10 reports to this month. Its account traces individual callsigns disappearing over several years. A network can contract gradually, so the date of the last report for one callsign may differ from the date for the family. | [E10 chronology and audio](https://priyom.org/number-stations/english/e10) |

**Archive listening exercise.** Play the beginning of a published E03 sample, then an E11 sample. Write down the feature that lets you distinguish them before the first full group. Next open a Radio Venceremos collection description. Record the programme title, producer and date as catalogue information. Keep those details separate from the features you heard in the clips.

### Archival evidence after a station ceases transmission

**Section summary.** Separate surviving recordings from surviving claims about their origin.

An E03 recording preserves the opening tune for comparison with another clip. An E03 timetable gives frequencies in use during a particular period. The Radio Venceremos catalogue records programme dates and production details that may be absent from the audio. Record which of these sources supports each part of an identification. [E03 profile and archive](https://priyom.org/number-stations/english/e03) · [Radio Venceremos collection](https://archives.lib.utexas.edu/repositories/5/resources/263)

When documenting a discovery, keep three short lines: **I heard** (audible features and timestamp), **the source reports** (archive label, schedule or catalogue attribution), and **still unknown** (for example the transmitter site). If an upload describes a “new broadcast” but the same clip appears in an older archive, compare the opening, duration and distinctive fades. A matching fade in the same syllable is a reason to investigate reuse of the recording. Leave the transmission date unconfirmed until its provenance is established.

> [!NOTE]
> **Collection dates and station activity** <!-- note-the-dates-of-a-collection-have-edges -->
>
> The University of Texas finding aid lists creation dates of 1981–1986 for its Radio Venceremos material. Those dates describe the holdings in that collection. They cannot by themselves establish the first or last transmission of the station. When a recording falls outside a catalogue’s dates, investigate the collection boundary before dismissing the historical claim. [Radio Venceremos collection guide](https://archives.lib.utexas.edu/repositories/5/resources/263)

**Key points · Archival evidence after a station ceases transmission**

- Look for dates, provenance and independent witnesses.
- Keep the broadcaster and transmitter-site attributions distinct.

**Key points · 5.7 An archive tour through shortwave history**

- An archive label can be revised when provenance improves.
- Preserve the original catalogue identifier beside your notes.

## 5.8 Reception rules in the United Kingdom

**Section summary.** In the UK, technical ability to receive a signal and authority to act on it are separate questions.

Ofcom distinguishes broadcasts intended for general reception from messages intended for other recipients. Section 48 of the Wireless Telegraphy Act 2006 addresses unauthorised use of radio apparatus with the intent to learn the contents, sender or addressee of a message when neither the operator nor the person they act for is an intended recipient. It also addresses disclosure. A public schedule or a clear signal does not by itself grant permission to intercept, record or share a message. Use publicly released examples for study and consult the applicable regulator elsewhere. [Ofcom guidance](https://www.ofcom.org.uk/spectrum/radio-equipment/radio-spectrum-and-the-law) · [Section 48](https://www.legislation.gov.uk/ukpga/2006/36/section/48)

To compare recordings from different collections, use the [archive evidence card](20-archives.md#section-5). For the AIR engineer’s identification of the E22 tests, the conflicting M901 dates and the documentary evidence for G02’s opening tune, see the [Signalshed investigations](20-archives.md#section-8). The [annotated directory](20-archives.md#section-12) gives a starting point for each of Signalshed’s 14 listings.

> [!NOTE]
> **The audience matters in UK reception law**
>
> A published frequency can tell you where somebody reported a signal. It says little about whom a particular transmission was intended for. Ofcom’s guidance distinguishes general reception broadcasts from other messages and addresses unauthorised interception and disclosure. For an exercise where you want to keep and discuss an example, choose a public broadcast or a released archive recording. [Ofcom’s guide to radio equipment](https://www.ofcom.org.uk/spectrum/radio-equipment/radio-spectrum-and-the-law)

**Key points · 5.8 Reception rules in the United Kingdom**

- Check current Ofcom guidance and the wording of section 48.
- For format exercises, use recordings intentionally released for public study.

**Chapter key points**

- Preserve the date and provenance of a monitoring report.
- When a clue falls short of identification, keep the observation and uncertainty together.
