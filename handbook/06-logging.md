# Logging, recording and automation

[Open your operator log](operator-log.html) to save and edit receptions or export them as a CSV file.

## 6.1 Keep a reproducible station log

For lawful public broadcasts and authorised reference signals, keep a UTC-based record of frequency, demodulation mode, receiver software version, antenna orientation, gain settings and reception quality. Note the source of the expected frequency and the date on which it was consulted. Use a neutral identifier rather than asserting a station identity you have not established.

```csv
utc,frequency_khz,mode,source,antenna_power,quality,notes
2026-12-11T20:00:00Z,,AM,public broadcaster schedule,battery,,illustrative blank example
```

The example is a template, not an actual reception log. Private logs and recordings should remain outside the public project repository.

## 6.2 Audio and IQ

Demodulated audio contains the output of the chosen receive mode and filter. In-phase and quadrature (IQ) samples retain information about a captured spectrum segment, permitting later signal analysis within that segment. IQ recordings consume substantially more storage; their size depends on sample rate, sample format, channel count and duration.

Only record material you are authorised to receive and retain. Check disk space, time synchronisation and recording metadata before an extended session.

### Where audio and IQ recordings branch

![An IQ recorder branches before demodulation. An audio recorder saves the programme after demodulation.](../docs/assets/06-logging.svg)

Suppose the last word of a station name is buried under a whistle. A programme-audio file preserves what your chosen detector and filter produced. You can replay that word slowly, but the frequencies rejected by the filter are gone. If a suitably wide IQ recording retained both sidebands, you can instead retune or select the cleaner one on replay. Before leaving the desk, open the **saved file**, change a tuning control and check what actually changes. Use [the recording budget](14-recordings.md#field-diagram) to choose a sustainable rate. The [SigMF specification](https://sigmf.org/) explains how a dataset and its description can travel together.

## 6.3 Rehearse a timed capture

SDRplay offers a low-level hardware API for IQ acquisition and advertises a higher-level WebSocket API for SDRconnect integration. Before giving software control, rehearse a two-minute capture of material you may record. Write the intended UTC start and stop, select the local RSP1B, confirm mode and VFO, and start acquisition. Start the recorder separately. At the end stop the recorder first and reopen the file. Record the actual duration and destination. [SDRconnect WebSocket interface](https://sdrplay.com/websocket-api/)

For an automated session, require observable evidence at each transition: device available, samples flowing, requested frequency read back, file growing, file closed, and a successful replay. If the device is busy, report the missed slot. If the file stops growing, preserve the partial file and report the last successful time. A start command alone cannot tell you how much of a programme was captured. The [measurement bench](09-lab.md) describes the corresponding manual trial.

The GA800's tune-free design removes one manual operation, but an unattended station still needs verified power stability, thermal behaviour, USB reliability and adequate storage. Do not leave an unverified charging arrangement unattended.

## Sources

- [SDRplay hardware API and WebSocket API overview](https://sdrplay.com/hardware-api/)
- [SDRplay software](https://sdrplay.com/sdrconnect/)

## 6.4 A reusable listening record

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

## 6.5 Follow one recording from the receiver to the archive

Suppose you want to compare the upper and lower sidebands of a public announcement after the programme ends. Record IQ for that question. If you only need to identify a language or hear an interval tune, demodulated audio takes much less space. Write down your question before choosing the recorder mode.

| Illustrative uncompressed format | Bytes each second | 30 seconds | 10 minutes |
| --- | ---: | ---: | ---: |
| Mono audio, 48,000 samples/s, 16-bit PCM | 96,000 | 2.88 MB | 57.6 MB |
| Stereo audio, same rate and encoding | 192,000 | 5.76 MB | 115.2 MB |
| IQ, 2 million pairs/s, signed 16-bit I and Q | 8,000,000 | 240 MB | 4.8 GB |

These are decimal payload sizes before headers. Check the actual file format and effective rate. A compressed audio file has a different storage model. Check the recording destination with `df -h .`, make a short trial and calculate bytes per second from its measured length before extending it.

**Worked notebook entry, illustrative.** “21:06–21:08 UTC, 7375 kHz, AM, 6 kHz total. Loop on battery parallel to the window. French speech intelligible except for two fades; no station announcement heard. Candidate from published winter schedule. Retain as tentative.” If a later announcement confirms the service, append the time and words that established it. Keeping the first observation intact explains why your confidence changed.

After saving a permitted recording, open it, listen near both ends and check that the duration covers the intended interval. For IQ, move the VFO within the captured span and back again to verify replay. Store a text note beside the file with UTC, centre frequency, **listening** frequency, sample format, rate and station identification evidence. To check that a later copy contains the same bytes on Debian, run `sha256sum` on the original and copy and compare the two digests. A matching digest verifies the copy; replay tests whether the original was useful.

For storage budgets and sample-format checks, see [Preserve and replay a recording](14-recordings.md). For a report to a broadcaster, see [Write a reception report](16-reports.md).
