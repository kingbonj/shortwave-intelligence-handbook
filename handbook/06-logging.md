# Logging, recording and automation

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

## 6.3 Future software integration

SDRplay offers a low-level hardware API for IQ acquisition and advertises a higher-level WebSocket API for SDRconnect integration. A future chapter will document a tested workflow for scheduling lawful reference broadcasts, tuning, recording and managing receiver state. No automation code or specific API behaviour has been validated in this initial edition.

The GA800's tune-free design removes one manual operation, but an unattended station still needs verified power stability, thermal behaviour, USB reliability and adequate storage. Do not leave an unverified charging arrangement unattended.

## Sources

- [SDRplay hardware API and WebSocket API overview](https://sdrplay.com/hardware-api/)
- [SDRplay software](https://sdrplay.com/sdrconnect/)
