# Logging, recording and automation

**Start here.** To keep a reception you just heard, [fill in a listening record](#section-5) while the dial and filter settings are still on screen. To save a file, [choose between audio you can play and IQ you can retune](#section-2).

[Open your operator log](operator-log.html) to save and edit receptions or export them as a CSV file.

## 6.1 Keep a reproducible station log

**Section summary.** Log the UTC interval, dial and a phrase or sound you heard. You can add the station name later.

For lawful public broadcasts and authorised reference signals, keep a UTC-based record of frequency, demodulation mode, receiver software version, antenna orientation, gain settings and reception quality. Note the source of the expected frequency and the date on which it was consulted. Use a neutral identifier rather than asserting a station identity you have not established.

For a first entry, try the [Alder Beacon practice recording](practice.html). Use the UTC time when you played it. Fill in the remaining fields from what you heard.

| Field | What to enter |
| --- | --- |
| Frequency and mode | 7375 kHz, AM, 6 kHz filter |
| Programme | Alder Beacon Radio, identified by the spoken name |
| Source and site | Synthetic IQ replay. No transmitting site. |
| Notes | Three rising notes before the announcement. Reference word “lantern”. |

For an on-air entry, substitute the dial reading and sounds you actually heard. If the programme never identified itself, enter “Unidentified” and keep the name from the schedule in your notes.

> [!NOTE]
> **UTC and elapsed recording time** <!-- note-why-a-notebook-needs-two-clocks -->
>
> An absolute UTC time lets another operator compare your listening with a schedule. Elapsed time lets someone find a syllable inside your file. If recording began at 19:58:30 UTC, an announcement at file time 02:10 began around 20:00:40 UTC, subject to your clock and recording continuity. Keep both readings when an identification rests on that announcement.

**Key points · 6.1 Keep a reproducible station log**

- Pair the UTC interval with the dial frequency and mode.
- Separate what was audible from what the schedule predicted.

## 6.2 Audio and IQ

**Section summary.** Choose the point in the receiver chain that preserves what you may need later.

*Demodulated audio* contains the output of the chosen receive mode and filter. *In-phase and quadrature* (IQ) samples retain information about a captured spectrum segment, permitting later signal analysis within that segment. IQ recordings consume substantially more storage; their size depends on sample rate, sample format, channel count and duration.

Only record material you are authorised to receive and retain. Check disk space, time synchronisation and recording metadata before an extended session.

> [!NOTE]
> **Filter and detector choices in audio and IQ recordings** <!-- note-a-recording-fixes-a-decision-in-time -->
>
> Recorded audio includes the effects of the filter and detector used during reception. An IQ recording preserves the sampled band for later demodulation. If a whistle affects only one side of an AM channel and the recording includes both sidebands, replay the cleaner side and compare the speech.

### Where audio and IQ recordings branch

**Section summary.** Locate the demodulator to identify what is lost in an audio-only capture.

![An IQ recorder branches before demodulation. An audio recorder saves the programme after demodulation.](../docs/assets/06-logging.svg)

**Figure reading.** At the fork, follow the file you need later. The IQ branch retains a band you can retune within on replay. The programme-audio branch keeps the sound of the detector and filter you selected while listening.

Suppose the last word of a station name is buried under a whistle. A programme-audio file preserves what your chosen detector and filter produced. You can replay that word slowly, but the frequencies rejected by the filter are gone. If a suitably wide IQ recording retained both sidebands, you can instead retune or select the cleaner one on replay. Before leaving the desk, open the **saved file**, change a tuning control and check what actually changes. Use [the recording budget](14-recordings.md#field-diagram) to choose a sustainable rate. The [SigMF specification](https://sigmf.org/) explains how a dataset and its description can travel together.

**Key points · Where audio and IQ recordings branch**

- Audio can preserve programme content in a much smaller file.
- IQ can preserve an adjacent channel within the captured bandwidth.

**Budget a trial from the file format.** At 48,000 complex pairs/s with signed 16-bit I and Q, one minute needs 48,000 × 2 components × 2 bytes × 60 = 11,520,000 payload bytes. A real mono 16-bit audio stream at the same numerical rate needs half as much. Both files could have a WAV suffix. Check channel count and meaning before deciding which one can be retuned. [SigMF sample datatype and metadata specification](https://sigmf.org/)

**Key points · 6.2 Audio and IQ**

- Audio preserves the selected demodulation; IQ can support later retuning within its captured band.
- IQ storage grows with sample rate, channel count and duration.

## 6.3 Rehearse a timed capture

**Section summary.** Rehearse a short capture while you can watch the recorder start and stop.

SDRplay offers a low-level hardware API for IQ acquisition and advertises a higher-level WebSocket API for SDRconnect integration. Before giving software control, rehearse a two-minute capture of material you may record. Write the intended UTC start and stop, select the local RSP1B, confirm mode and VFO, and start acquisition. Start the recorder separately. At the end stop the recorder first and reopen the file. Record the actual duration and destination. [SDRconnect WebSocket interface](https://sdrplay.com/websocket-api/)

For an automated session, require observable evidence at each transition: device available, samples flowing, requested frequency read back, file growing, file closed, and a successful replay. If the device is busy, report the missed slot. If the file stops growing, **preserve the partial file** and report the last successful time. A start command alone cannot tell you how much of a programme was captured. The [measurement bench](09-lab.md) describes the corresponding manual trial.

The GA800's tune-free design removes one manual operation, but an unattended station still needs verified power stability, thermal behaviour, USB reliability and adequate storage. Do not leave an unverified charging arrangement unattended.

> [!NOTE]
> **Scheduled start time and first recorded sample** <!-- note-which-second-starts-the-recording -->
>
> A scheduled start can refer to launching a process, opening an output file or receiving its first samples. Those events need not coincide. Rehearse on a known public programme with a margin before a predictable announcement. Play back the beginning and record how much lead-in you actually obtained before relying on a tighter schedule.

**Key points · 6.3 Rehearse a timed capture**

- Check free space and the destination directory before the slot.
- Reopen the result before entrusting a longer session to the same settings.

## Sources

**Section summary.** Use format specifications to interpret files and software manuals to operate recorders.

- [SDRplay hardware API and WebSocket API overview](https://sdrplay.com/hardware-api/)
- [SDRplay software](https://sdrplay.com/sdrconnect/)

> [!NOTE]
> **Interpreting raw samples using SigMF metadata** <!-- note-a-format-specification-can-outlive-the-recorder -->
>
> A raw file may still be readable after its original application disappears, provided someone knows its numeric encoding and sample rate. SigMF records those facts in a companion description and can associate a capture with a tuning frequency. Saving the description beside the samples makes the recording usable by software the original listener never installed. [SigMF specification](https://sigmf.org/)

**Key points · Sources**

- Retain the capture application and version with the file.
- A filename extension alone cannot establish the encoding.

## 6.4 A reusable listening record

**Section summary.** Design a record with stable units and separate fields for observations and inferences.

In the [operator log](operator-log.html), record **programme identification** and **site identification** separately. Hearing a broadcaster name itself can confirm the programme while the relay remains unknown. If you name a tentative or corroborated site, record the independent source and UTC interval in your notes.

**Move the log to another device.** Download entries as CSV and keep the original file. On the second device open the operator log, choose **Restore entries from a handbook CSV**, and select that file. Compare the import count and open one entry with punctuation or a multiline note. Importing the same file again should report duplicates. Earlier eight-column exports leave the site unknown. If an entry was edited independently on both devices, compare the two retained versions before deciding which one to keep.

Copy this into your private notebook. Fill in the settings when you start, then add the identification evidence while listening. For a failed reception, keep the schedule entry and the symptom.

```text
UTC start / end:
Schedule source / season / target area:
Scheduled frequency / tuned frequency / mode:
Station as announced / tentative identification:
Programme detail / UTC of announcement:
Receiver / software build / Debian release and kernel:
Loop position and orientation / GA800 power:
RF gain or gain reduction / AGC / bias-T / notches:
AM filter width / capture sample rate:
Interference / noise / fading / speech intelligibility:
One change made / result / baseline restored:
```

Use a consistent orientation description such as “plane of loop parallel to window”. A note saying “pointed north” is ambiguous unless you specify the plane or its perpendicular. For storage calculations, playback checks and reception reporting, use the [advanced exercises](09-lab.md).

> [!NOTE]
> **The value of an empty identification field**
>
> A log with “language heard” completed and “station” left open can be corrected when better evidence appears. A guessed station name tends to propagate automatically into filenames and search results. Use an observation identifier that stays valid after an attribution changes, then add the later identification and the evidence that justified it.

**Key points · 6.4 A reusable listening record**

- Use UTC dates across midnight.
- Store mode and filter width next to the frequency.

## 6.5 Follow one recording from the receiver to the archive

**Section summary.** Preserve a chain from the original capture to the excerpt you share.

Suppose you want to compare the upper and lower sidebands of a public announcement after the programme ends. Record IQ for that question. If you only need to identify a language or hear an interval tune, demodulated audio takes much less space. Write down your question before choosing the recorder mode.

| Illustrative uncompressed format | Bytes each second | 30 seconds | 10 minutes |
| --- | ---: | ---: | ---: |
| Mono audio, 48,000 samples/s, 16-bit PCM | 96,000 | 2.88 MB | 57.6 MB |
| Stereo audio, same rate and encoding | 192,000 | 5.76 MB | 115.2 MB |
| IQ, 2 million pairs/s, signed 16-bit I and Q | 8,000,000 | 240 MB | 4.8 GB |

These are decimal payload sizes before headers. Check the actual file format and effective rate. A compressed audio file has a different storage model. Check the recording destination with `df -h .`, make a short trial and calculate bytes per second from its measured length before extending it.

**Worked notebook entry, illustrative.** “21:06–21:08 UTC, 7375 kHz, AM, 6 kHz total. Loop on battery parallel to the window. French speech intelligible except for two fades; no station announcement heard. Candidate from published winter schedule. Retain as tentative.” If a later announcement confirms the service, append the time and words that established it. Keeping the first observation intact explains why your confidence changed.

After saving a permitted recording, open it, **listen near both ends** and check that the duration covers the intended interval. For IQ, move the VFO within the captured span and back again to verify replay. Store a text note beside the file with UTC, centre frequency, *listening* frequency, sample format, rate and station identification evidence. To check that a later copy contains the same bytes on Debian, run `sha256sum` on the original and copy and compare the two digests. A matching digest verifies the copy; replay tests whether the original was useful.

For storage budgets and sample-format checks, see [Preserve and replay a recording](14-recordings.md). For a report to a broadcaster, see [Write a reception report](16-reports.md).

> [!NOTE]
> **Checking a copy by its file hash** <!-- note-a-digest-follows-bytes-through-an-archive -->
>
> Copy a recording and its checksum to a second drive. If the digest of the copy matches, you have tested byte-for-byte preservation with a strong hash. Convert the recording to another format and the digest normally changes even if the programme sounds identical. Keep the conversion as a related file with its own note and digest.

**Key points · 6.5 Follow one recording from the receiver to the archive**

- Keep the original file and log the edits made to a copy.
- A checksum detects byte changes but does not identify a station.

**Chapter key points**

- Recording speech and preserving a retunable RF band require different files.
- Confirm that a fresh recording contains the intended source and duration.
