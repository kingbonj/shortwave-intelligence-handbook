# Write a reception report someone can check

**Chapter route.** Bring one line from the [operator log](06-logging.md). Expand it into a report whose station identity, reception quality and observation time can each be checked.

A good report lets a broadcaster, another listener or your future self answer three questions. What was expected? What was actually heard? How strong is the evidence that the two were the same service? A polished paragraph with a guessed transmitter site can be less useful than a three-line note with a UTC timestamp and a clear identification.

## 16.1 Establish the identity in layers

**Section summary.** Identify programme, service and transmitter in layers rather than assigning a single confidence score.

Start with raw observations. “Speech in French followed by music, 21:07 UTC” is an observation. “Consistent with the listed French broadcast” is an inference. “Announcer named the service at 21:15 UTC” supplies stronger identification. Repeating the first inference in several databases does not turn it into an independent observation.

| Evidence | What it can support | What remains open |
| --- | --- | --- |
| Frequency and published time coincide | Candidate service in a planned slot | Co-channel use, schedule changes and relay substitutions |
| Language and programme subject match | Stronger candidate | Several services may share language and topic |
| A distinctive interval signal matches a documented public recording | Format or service association | An archived replay can contain the same interval signal |
| Clear station announcement during the logged interval | Programme identity | Transmitter site, power and antenna bearing |
| Independent site record for that time | Attributed transmitting site | Exact propagation path and cause of local interference |

A single cold-start reception is often enough to confirm the *programme*. It rarely proves everything printed on a schedule row. Record each field at the confidence level the evidence supports.

**Key points · 16.1 Establish the identity in layers**

- Quote an announcement at an exact UTC time.
- A programme ID can establish the producer while leaving the relay site uncertain.

## 16.2 Score readability without discarding the sound

**Section summary.** Break readability into observable impairments before assigning a score.

SINPO has five positions. Signal strength, interference, noise, propagation disturbance and overall merit are graded from 1 to 5, with 5 favourable. A high interference digit means little interference. That direction is easy to reverse when the adjacent voice is particularly annoying. Read the published definitions before comparing reports from different listeners. [ITU-R Recommendation SM.1135](https://www.itu.int/rec/R-REC-SM.1135-0-199510-I/en)

Imagine a steady broadcast with adequate signal, intrusive adjacent speech, little background noise, little fading and only fair overall intelligibility. An illustrative report might be **42543**: good strength, severe interference, negligible noise, slight propagation disturbance and fair overall merit. Another operator might reasonably grade a boundary differently. Add the audible explanation, which survives the difference in judgement.

Do not compute overall merit by averaging the first four digits. A very strong co-channel programme can make the wanted voice unreadable even when the wanted carrier looks strong and the background is quiet. If the broadcaster asks for a simpler readability description, give the requested format and preserve detailed settings in the private notebook.

### Read a SINPO report one digit at a time

**Section summary.** Assign each digit to a specific impairment or overall judgement.

![A worked SINPO score of 43233 records strength 4, interference 3, noise 2, propagation disturbance 3 and overall merit 3.](../docs/assets/16-reports.svg)

**Figure reading.** Read 43233 by column. The 4 under S describes a strong signal, while the 2 under N records substantial noise. In the log, add what the noise obscured alongside the overall listening score of 3.

Read the third digit aloud as “noise, two”. In the [ITU SINPO system](https://www.itu.int/rec/R-REC-SM.1135-0-199510-I/en), the low number describes poor conditions in that category. It is easy to reverse that sense if you think of the value as an amount of noise. Write a sentence beside it, such as “bursts of noise covered the ends of words, although the carrier remained strong”. The final digit is your overall listening judgement. Averaging the first four would hide which impairment actually cost words. Link a difficult identification to [the evidence behind the station name](16-reports.md#section-1).

**Key points · Read a SINPO report one digit at a time**

- Keep interference separate from fading.
- Explain the most limiting digit in words.

**Write the observation behind a digit.** Two listeners may both report an overall rating of 3. One followed every sentence through steady noise; the other heard excellent audio interrupted by deep fades. Include one short sentence describing which words or phrases were lost and when. The broadcaster can then interpret the score, and your later self can compare a different band without assuming all “3” reports sounded alike.

**Key points · 16.2 Score readability without discarding the sound**

- Record interference, noise and fading separately.
- A short description makes a SINPO string much easier to interpret.

## 16.3 Log what happened when a programme disappeared

**Section summary.** A disappearing programme gives information only when the rest of the receiver state is known.

Write the last intelligible phrase or programme type, the approximate UTC of loss and what the spectrum did next. Did the carrier vanish abruptly? Did it remain with very little sideband energy? Did the entire waterfall freeze? Did other channels remain audible? These observations lead to different checks.

A carrier ending exactly at a published transmission boundary is consistent with scheduled sign-off. A frozen waterfall and silent desktop suggest a local acquisition fault. A carrier with no modulation can survive a programme-feed interruption. Deep fading can make both carrier and audio vanish. The word “off air” is a conclusion that needs evidence beyond the quiet headphones.

Return to a known reference channel and then back to the original frequency. Record the time taken. A one-minute excursion during rapid fading can hide a recovery. If possible, preserve a short authorised IQ interval spanning the event. A screenshot captures the display scale and a moment of activity; IQ can preserve the changing sidebands for later inspection.

**Key points · 16.3 Log what happened when a programme disappeared**

- Note whether the carrier remained when the audio stopped.
- Check another channel to distinguish receiver silence from a single transmission ending.

## 16.4 Make a report compact enough to read

**Section summary.** A useful report contains just enough detail for the recipient to recognise the event.

A useful opening sentence gives UTC date and interval, frequency in kHz, language, receiver region and mode. The second gives programme details supporting identification. The third explains reception quality and any change during the interval. Add equipment details only as far as they explain the observation. Avoid publishing exact home coordinates or private recordings.

**Illustrative report, no reception claimed.** “On 11 December, 21:06–21:12 UTC, I monitored 7375 kHz AM in western Europe. French discussion gave way to music at about 21:10; I did not hear a station announcement. Speech was generally readable with two deep fades, and an adjacent voice became less intrusive when I narrowed the upper filter edge. The winter schedule makes the French service a candidate.”

Notice what was left out: a transmitter power guessed from the strength, a country inferred solely from language and an invented announcement. If the station identifies itself on a later visit, record the later visit separately. It cannot retrospectively turn an earlier tentative ID into a direct announcement.

**Key points · 16.4 Make a report compact enough to read**

- Give UTC date, frequency, reception location at an appropriate precision and programme detail.
- Separate observed facts from suggested explanations.

## 16.5 Compare public logs fairly

**Section summary.** Before comparing logs, align their dates, locations and definitions of success.

Line up UTC date, frequency, mode, observation location and the source’s time convention. Check whether an online receiver displays its own time zone or the observer’s. Where two reports reproduce the same contributor credit and identical detail, count them as one provenance chain. Independently timestamped observations from different receivers are stronger evidence of on-air activity.

Different receivers disagree for good reasons: local noise, target beam, distance, ionospheric conditions and operator technique. “Another listener heard it, so my receiver must be faulty” ignores these variables. First establish that your station can receive some public programme in the relevant region of spectrum. Then ask whether a nearby listener with a comparable antenna heard the same target at the same time.

**Key points · 16.5 Compare public logs fairly**

- Two reports quoting one monitor count as one underlying observation.
- Keep differences in antenna and local interference in mind.

## 16.6 Turn observations into an annual listening notebook

**Section summary.** An annual notebook makes seasonal changes visible only if the observations are comparable.

Use one row per listening interval, including unsuccessful attempts. At the end of a month group by band, UTC hour and target region. Record how often you tried each combination. Ten successes on a band you visited fifty times and three successes on a band you visited three times tell a different story from raw counts alone.

Keep conclusions conditional. A month of clear evening reception in one room supports a practical listening habit for that operator. It is weak evidence for a universal best band. Pick one unanswered question for the next month and change the schedule of your observations to address it. [Station log template](06-logging.md) · [Public monitoring directories](05-signals.md)

**Key points · 16.6 Turn observations into an annual listening notebook**

- Preserve failed attempts alongside successes.
- Use the same reference channel and fields across sessions.

**Chapter key points**

- Anchor a quality grade to what happened to the words or programme.
- Record service identity separately from the transmitter site attributed by a source.
