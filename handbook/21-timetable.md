# Signal timetables and frequency lists

**Start here.** For a programme you can try now, [look up AM broadcasts for your region and UTC time](#section-1). To identify a time station by ear, [look up its announcement window](#section-2). For a scheduled numbers station, [look up its UTC slot and mode](#section-3).

Use the **UTC date** as well as the time. The fixed examples were checked on **12 December 2026**. The seasonal finder gives its own source date. A scheduled slot tells you when to listen. Use the [operator log](operator-log.html) to record whether the signal reached you.

## Daily international broadcasts

**Section summary.** Choose a current UTC slot before entering its frequency into the receiver.

**Find a broadcast by UTC.** In the web finder, select the broadcast target that includes your location and enter your UTC date and time. It lists a broadcast scheduled now or the next one due. On paper, use the “Daily AM picks by target” table. Read across your region’s row for a time window and dial in kHz. Try the alternative dial if the first is quiet. The finder covers selected international AM broadcasters with daily schedules and no individual date restrictions. The CSV includes all the finder’s entries for offline use. Check the season dates before tuning. [EiBi’s current schedules](http://www.eibispace.de/) · [Schedule directory](#section-4).

BROADCAST-PLANNER

**Radio Romania International, French service.** The broadcaster lists these slots for **25 October 2026 to 27 March 2027**. In the web edition, selecting a primary frequency starts a log entry with the station, mode and frequency filled in. **Tune the primary first**. The reserve is for transmitter faults and may be quiet during normal service. [Original schedule and reserve frequencies](https://www.rri.ro/fr/info-utiles/frequences/horaires-et-frequences-de-rri-pour-lhiver-2026-2027-id1073365.html) · [Seasonal updates and transmitter notices](https://www.rri.ro/en/useful-information-en/how-to-listen)

| Daily UTC | Target | Primary kHz | Reserve kHz | Primary mode |
| --- | --- | ---: | ---: | --- |
| 02:00–03:00 | Canada | [7410 kHz](operator-log.html?frequency=7410&mode=AM&station=RRI) | 7220 | AM |
| 06:00–06:30 | Central Africa | [13750 kHz](operator-log.html?frequency=13750&mode=AM&station=RRI) | 15200 | AM |
| 06:00–06:30 | Western Europe | [9520 kHz](operator-log.html?frequency=9520&mode=AM&station=RRI) | 7220 | AM |
| 11:00–12:00 | Western Europe | [17800 kHz](operator-log.html?frequency=17800&mode=AM&station=RRI) | 15300 | AM |
| 11:00–12:00 | Maghreb | [17640 kHz](operator-log.html?frequency=17640&mode=AM&station=RRI) | 15200 | AM |
| 17:00–18:00 | Western Europe | [9720 kHz](operator-log.html?frequency=9720&mode=DRM&station=RRI) | 7220 | DRM digital |
| 21:00–21:30 | Western Europe | [7375 kHz](operator-log.html?frequency=7375&mode=AM&station=RRI) | 6030 | AM |

IRRS also publishes analogue services for this season. These rows give alternatives within the planner’s common window of 25 October 2026 to 27 March 2027. Most programmes have an internet parallel on Nexus. On a shared channel, listen through a programme boundary or compare the same item on that stream. [NEXUS-IBA winter schedule and parallel audio](https://www.nexus.org/member-services/radio-and-tv/schedules/b26-schedule/)

| IRRS UTC | Days UTC | Listening regions within the beam | Primary kHz | Language |
| --- | --- | --- | ---: | --- |
| 19:00–20:00 | Daily | Western Europe, Maghreb, Middle East | 7290 | English |
| 10:30–13:00 | Sun | Western Europe, Maghreb, Middle East | 9510 | English |
| 16:00–16:30 | Thu | India | 15425 | English |
| 16:00–16:30 | Mon Tue Wed Fri Sat | East Africa | 15425 | Oromo |
| 16:00–16:30 | Sun | East Africa | 15425 | Tigrinya |

For the evening European service, enter **7.375 MHz**, select AM and listen across the start of the programme. If the primary is quiet, check the reserve, then look up a second broadcaster on a different band. For the 17:00 slot use a DRM-capable decoder to recover audio. An AM detector can make a digital transmission sound like noise.

**Check the row you intend to use.** For western Europe, the winter French schedule lists 9720 kHz at 17:00 UTC in DRM and 7375 kHz at 21:00 UTC in analogue AM. A working AM receiver may produce noise-like audio on the first and intelligible speech on the second. That contrast tests your choice of detector only when both slots actually reach your station. The reserved frequencies are alternatives for transmitter failures. [RRI winter 2026–27 operating table](https://www.rri.ro/fr/info-utiles/frequences/horaires-et-frequences-de-rri-pour-lhiver-2026-2027-id1073365.html)

> [!NOTE]
> **Seasonal schedules and programme dates** <!-- note-why-a-daily-listing-can-miss-today-s-programme -->
>
> A frequency row can be valid for the season while the particular language or transmission has a narrower date or weekday range. Read the dates and day mask together before converting to local time. A frequency active every day in the combined table may carry several different programme rows over the course of the week.

**Key points · Daily international broadcasts**

- Check the region, season and modulation column as well as the time.
- Tune the published primary frequency first. If you try the listed reserve, record its dial and what you heard there.

## Time stations and identification windows

**Section summary.** Use shared frequency standards as an identification exercise across an entire minute.

| Service and source | Scheduled UTC availability | Frequencies to try in kHz | What to listen for |
| --- | --- | --- | --- |
| [WWV, Colorado](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv) | Daily, around the clock | 2500, 5000, 10000, 15000, 20000, 25000 | AM. Male UTC voice just before the minute, ticks and minute marker. |
| [WWVH, Hawaii](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/nist-radio-broadcasts-frequently) | Daily, around the clock | 2500, 5000, 10000, 15000 | AM. Female UTC voice precedes the WWV voice when both paths are open. |

| Within each UTC hour | Service | Recognition opportunity |
| --- | --- | --- |
| Minute 01 on WWVH, minute 02 on WWV | WWVH or WWV | Listen for the 440 Hz reference tone. Both stations omit it during the 00 UTC hour. |
| Minute 08 | WWV | Listen for the propagation research test signal. |
| Minute 48 | WWVH | Listen for the corresponding test on the Hawaii path. |
| Approaching a minute boundary | Both | Listen through the voice announcement into the long marker. Note which voice you heard on shared channels. |

NIST’s station record, updated 3 December 2026, includes WWV on 25 MHz at 2.5 kW. This is a Colorado channel. A check of the shared 10 MHz channel exercises a different path and may reveal both stations. Check the [NIST broadcast format](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/wwv-and-wwvh-digital-time-code) and [NIST scientific modulation schedule](https://www.nist.gov/pml/time-and-frequency-division/time-services/wwvwwvh-scientific-modulation-working-group). Compare two frequencies within a few minutes with the same antenna setting. Log “ticks only” if you cannot distinguish the two services.

> [!NOTE]
> **Distinguishing WWV from WWVB** <!-- note-one-letter-separates-two-very-different-time-services -->
>
> WWV carries audible time announcements on shortwave. WWVB sends a time code on 60 kHz that is used by many radio-controlled clocks in North America. Looking for a spoken minute announcement on WWVB would make a working receiver seem faulty. Match the complete callsign, frequency unit and expected identification cue before taking a blank audio check as evidence of poor propagation. [NIST guide to WWVB clocks](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwvb/help-wwvb-radio-controlled)

**Key points · Time stations and identification windows**

- A voice and its timing give more evidence than a steady carrier.
- Use station notices when a listed service is unexpectedly absent.

## Numbers-station monitoring timetable

**Section summary.** Read the month column and the status legend before using a community prediction.

Open the [updated UTC calendar](26-frequency.md#section-3) for a particular date, the [frequency appendix](26-frequency.md#section-4) for a dial reading, or the [cross-border broadcast timetable](26-frequency.md#section-5) for public programmes.

These are selected December E11 predictions from the community timetable. Use its **current month column** and check the legend for retired or uncertain slots before planning a session. Compare any identification with the [profile and recordings](https://priyom.org/number-stations/english/e11) and the [dated observations](05-signals.md#section-5).

| UTC days in December | Start UTC | Frequency and mode | Monitoring reference |
| --- | --- | --- | --- |
| Saturday and Sunday | 07:00 | 5371 kHz USB | [E11 timetable](https://priyom.org/number-stations/english/e11/schedule) |
| Monday and Thursday | 13:00 | 4909 kHz USB | [E11 timetable](https://priyom.org/number-stations/english/e11/schedule) |

> [!NOTE]
> **Using historical schedules to date recordings** <!-- note-an-old-schedule-can-still-be-good-evidence -->
>
> Priyom preserves the format and timetable of the inactive Lincolnshire Poacher service. Those records can help date a historical logging or recognise an old recording, while the profile’s status gives the period essential to interpretation. Include the observation date whenever you copy a frequency from an archive into research notes. [Priyom’s E03 archive](https://priyom.org/number-stations/english/e03)

**Key points · Numbers-station monitoring timetable**

- Record the expected mode and the actual observation separately.
- A missed predicted slot is weak evidence about whether the whole family is active.

## Where to find updated lists

**Section summary.** Select the listing according to who produced it and what it records.

| When you need… | Open this list | Read these fields first |
| --- | --- | --- |
| A broadcaster’s B26 transmission schedule | [HFCC winter 2026/27 public data](https://new.hfcc.org/data/b26/) | Select the broadcaster’s TX table. Match UTC, days, frequency and target area. A registered transmission may be off air. |
| Pacific broadcasts and transmitter maintenance | [RNZ Pacific shortwave service](https://www.rnz.co.nz/international/listen) | Check the UTC interval, target islands, analogue or DRM mode and maintenance notices. |
| Seasonal frequency registrations | [HFCC public data](https://new.hfcc.org/data/guidepost.phtml) | Select the applicable season. Cross-check a registration with a broadcaster notice. |
| Numbers-station predictions across families | [Priyom station calendar](https://priyom.org/number-stations/station-schedule/) | Check the displayed time zone, weekday, station code and month. |
| Evidence of recent activity | [Numbers & Oddities monitoring logs](https://www.numbersoddities.nl/files.html) | Compare dated frequency, UTC, mode and reporter. Check when the file was updated. |
| Political and cross-border programme leads | [Handbook guide to services and direct sources](05-signals.md#section-6) | Follow the service notice, language and intended audience. Preserve uncertainty about relay sites. |

When a frequency disappears, save the date, band and duration you checked. A log entry marked “not heard” can later help distinguish a schedule change from a poor path, especially if another station was audible on the same band.

> [!NOTE]
> **Retrieval date and period of validity** <!-- note-a-timetable-has-two-different-dates -->
>
> Record when you retrieved the schedule and the dates it covers. Around a season change, a newly downloaded timetable may list transmissions that start the following week. Check the effective dates before choosing a frequency for the current session.

**Key points · Where to find updated lists**

- A broadcaster publishes a plan; observers publish reception reports.
- Keep the retrieval date so you can revisit a changed entry.

**Chapter key points**

- Save the validity dates and source alongside any frequency you bookmark.
- A frequency match becomes more persuasive when you can document a programme or station cue.
