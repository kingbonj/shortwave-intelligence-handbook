# Signal timetables and frequency lists

Use the UTC date as well as the time. The tables below were checked on **11 December 2026**. They show published transmission plans and monitoring references. To record what actually reached your antenna, open the [operator log](operator-log.html).

## Daily international broadcasts

Radio Romania International publishes these French-service slots for **25 October 2026 to 27 March 2027**. Select a primary frequency to start a log entry with the station, mode and frequency filled in. Tune the primary first. The reserve is for transmitter faults and may be quiet during normal service. [Original schedule and reserve frequencies](https://www.rri.ro/fr/info-utiles/frequences/horaires-et-frequences-de-rri-pour-lhiver-2026-2027-id1073365.html) · [Seasonal updates and transmitter notices](https://www.rri.ro/en/useful-information-en/how-to-listen)

| Daily UTC | Target | Primary kHz | Reserve kHz | Primary mode |
| --- | --- | ---: | ---: | --- |
| 02:00–03:00 | Canada | [7410 kHz](operator-log.html?frequency=7410&mode=AM&station=RRI) | 7220 | AM |
| 06:00–06:30 | Central Africa | [13750 kHz](operator-log.html?frequency=13750&mode=AM&station=RRI) | 15200 | AM |
| 06:00–06:30 | Western Europe | [9520 kHz](operator-log.html?frequency=9520&mode=AM&station=RRI) | 7220 | AM |
| 11:00–12:00 | Western Europe | [17800 kHz](operator-log.html?frequency=17800&mode=AM&station=RRI) | 15300 | AM |
| 11:00–12:00 | Maghreb | [17640 kHz](operator-log.html?frequency=17640&mode=AM&station=RRI) | 15200 | AM |
| 17:00–18:00 | Western Europe | [9720 kHz](operator-log.html?frequency=9720&mode=DRM&station=RRI) | 7220 | DRM digital |
| 21:00–21:30 | Western Europe | [7375 kHz](operator-log.html?frequency=7375&mode=AM&station=RRI) | 6030 | AM |

For the evening European service, enter **7.375 MHz**, select AM and listen across the start of the programme. If the primary is quiet, check the reserve, then look up a second broadcaster on a different band. For the 17:00 slot use a DRM-capable decoder to recover audio. An AM detector can make a digital transmission sound like noise.

## Time stations and identification windows

| Service and source | Scheduled UTC availability | Frequencies to try in kHz | What to listen for |
| --- | --- | --- | --- |
| [WWV, Colorado](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv) | Daily, around the clock | 2500, 5000, 10000, 15000, 20000 | AM. Male UTC voice just before the minute, ticks and minute marker. |
| [WWVH, Hawaii](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/nist-radio-broadcasts-frequently) | Daily, around the clock | 2500, 5000, 10000, 15000 | AM. Female UTC voice precedes the WWV voice when both paths are open. |

| Within each UTC hour | Service | Recognition opportunity |
| --- | --- | --- |
| Minute 08 | WWV | Listen for the propagation research test signal. |
| Minute 48 | WWVH | Listen for the corresponding test on the Hawaii path. |
| Approaching a minute boundary | Both | Listen through the voice announcement into the long marker. Note which voice you heard on shared channels. |

Check the [NIST broadcast format](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/wwv-and-wwvh-digital-time-code) and [station test-signal notes](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv). Compare two frequencies within a few minutes with the same antenna setting. Log “ticks only” if you cannot distinguish the two services.

## Numbers-station monitoring timetable

These are selected December E11 predictions from the community timetable. Use its current month column and check the legend for retired or uncertain slots before planning a session. Compare any identification with the [profile and recordings](https://priyom.org/number-stations/english/e11) and the [dated observations](05-signals.md#section-5).

| UTC days in December | Start UTC | Frequency and mode | Monitoring reference |
| --- | --- | --- | --- |
| Saturday and Sunday | 07:00 | 5371 kHz USB | [E11 timetable](https://priyom.org/number-stations/english/e11/schedule) |
| Monday and Thursday | 13:00 | 4909 kHz USB | [E11 timetable](https://priyom.org/number-stations/english/e11/schedule) |

## Where to find updated lists

| When you need… | Open this list | Read these fields first |
| --- | --- | --- |
| Broadcasts listed for the next hour | [Shortwave DB](https://shortwavedb.org/) | Compare UTC, language, target region and underlying EiBi, Aoki or HFCC dataset. |
| Pacific broadcasts and transmitter maintenance | [RNZ Pacific shortwave service](https://www.rnz.co.nz/international/listen) | Check the UTC interval, target islands, analogue or DRM mode and maintenance notices. |
| Seasonal frequency registrations | [HFCC public data](https://new.hfcc.org/data/guidepost.phtml) | Select the applicable season. Cross-check a registration with a broadcaster notice. |
| Numbers-station predictions across families | [Priyom station calendar](https://priyom.org/number-stations/station-schedule/) | Check the displayed time zone, weekday, station code and month. |
| Evidence of recent activity | [Numbers & Oddities monitoring logs](https://www.numbersoddities.nl/files.html) | Compare dated frequency, UTC, mode and reporter. Check when the file was updated. |
| Political and cross-border programme leads | [Handbook guide to services and direct sources](05-signals.md#section-6) | Follow the service notice, language and intended audience. Preserve uncertainty about relay sites. |

When a frequency disappears, save the date, band and duration you checked. A log entry marked “not heard” can later help distinguish a schedule change from a poor path, especially if another station was audible on the same band.