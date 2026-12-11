# Troubleshooting

## 7.1 Establish a baseline

Test with the simplest possible station configuration: receiver connected directly to the computer, GA800 on its own battery, bias-T off, a short coaxial path and one receiver application open. Use a scheduled public broadcast as a reference where reception is plausible.

| Symptom | First checks |
| --- | --- |
| Receiver absent from USB device list | Data-capable cable, USB port, connector seating |
| Receiver enumerates but software cannot open it | Correct software/architecture, permissions, another application using the device, vendor installation instructions |
| Spectrum visible but no audio | Playback device, volume, demodulation mode, squelch and filter placement |
| No expected signal | Antenna power, output cable and adaptor, schedule, propagation, receive frequency |
| Strong noise across the band | Antenna location, USB charging noise, nearby electronics, excessive RF gain |
| Many repeated or implausible signals | Overload or intermodulation; reduce gain and compare appropriate filters |
| Reception deteriorates over time | Power state, loose connectors, noise source changes, propagation |

## 7.2 Collect a useful diagnostic report

Include distribution and version, architecture, kernel, SDRconnect version, RSP1B hardware model, GA800 seller/revision, USB cable and topology, antenna position and power state. Include the exact error message and what changed before the problem occurred. Redact identifiers and any private information. Do not upload intercepted communications as diagnostic examples.

## 7.3 When a test is inconclusive

Change a single variable, compare against the baseline and repeat. An online public WebSDR can be useful for comparing expected public broadcast activity, but a receiver in a different location experiences different propagation and noise. Agreement or disagreement is not definitive proof of a local fault.
