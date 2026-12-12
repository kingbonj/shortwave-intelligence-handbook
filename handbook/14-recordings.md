# Keep recordings that remain intelligible to another operator

**Start here.** Before a long IQ capture, [calculate the disk space and check it against a short trial](#section-2). If a saved station plays at the wrong pitch or appears on the other side of centre, [check the sample rate and I/Q order](#section-5).

A WAV file may contain mono programme audio, stereo audio or two channels representing in-phase and quadrature samples. Record the channel interpretation, sample rate and source alongside the file. For a receiver capture, also record UTC and tuning frequency so another operator can locate the same signal on replay.

## 14.1 Choose the smallest capture that answers the question

**Section summary.** Choose a file by the operations you want to perform after leaving the station.

| Your question | Capture | What to write down before pressing Record |
| --- | --- | --- |
| What station name was announced? | Demodulated audio | UTC interval, service candidate, tuned RF frequency and selected mode |
| Would the other AM sideband have sounded better? | IQ including both sidebands | Centre, tuned frequency, rate, format and filter used during live listening |
| Was there an adjacent carrier? | IQ wide enough to include both channels | Expected separation and usable capture edges |
| Did the sound card drop out? | A short controlled recording plus a timed note during live monitoring | Desktop output and UTC of the audible gap |
| Did a carrier drift during warm-up? | Repeated narrow measurements or suitable IQ intervals | Reference identity, elapsed warm-up time, FFT window and resolution |

A wide IQ file can include signals beyond your intended programme. Choose the narrowest suitable capture and record only material you are authorised to retain. A short trial also makes it practical to inspect every stage of the process before committing a long session.

> [!NOTE]
> **The smallest useful recording may be an excerpt**
>
> If the question is which language a presenter used, a short audio excerpt containing the announcement and context may be enough. If the question is whether an adjacent carrier spoiled it, preserving a wider IQ interval matters. Write down the question while tuned, because the missing part of a discarded band cannot be reconstructed from programme audio.

**Key points · 14.1 Choose the smallest capture that answers the question**

- Audio is sufficient to revisit speech or music.
- Complex samples retain frequency information for retuning within the recorded span.

## 14.2 Estimate, measure and revise the storage budget

**Section summary.** Convert sample pairs into a byte rate before promising a recording duration.

For PCM audio, multiply sample rate by channels and bytes per sample. For raw complex samples, use **pairs per second and bytes per pair**. At 2 million complex pairs/s, 16-bit I plus 16-bit Q consumes 8 million bytes/s. A nominal 30-minute capture needs 14.4 GB before headers or file splitting. If the file uses 32-bit floating point for each component, the same interval needs twice that space.

Open the intended directory in Terminal and run `pwd` followed by `df -h .`. The dot selects the filesystem containing that working directory; checking the home filesystem while writing to a removable drive gives the wrong budget. Record a 30-second trial with the chosen rate and recorder settings. Use the actual file length in bytes divided by actual duration. Multiply that measured rate by the intended session duration. Allow for other writes, filesystem overhead and an orderly stop.

If the estimate and trial differ, look first for a count of one component where two were written. Then check whether the recorder saves a decimated stream, whether compression was selected, and whether pre-roll extended the duration. A small header explains a few extra bytes. It rarely explains a factor of two.

> [!NOTE]
> **Decimal and binary units for storage capacity** <!-- note-why-a-drive-and-a-file-manager-disagree -->
>
> A decimal gigabyte is 1,000,000,000 bytes. A gibibyte is 1,073,741,824 bytes. A 10 GB capture therefore occupies about 9.31 GiB even before considering filesystem overhead. Compare exact byte counts when checking a recording budget. A difference caused solely by the display unit can look remarkably like missing samples.

### Byte budget for a complex sample

**Section summary.** Convert sample encoding into bytes per complex pair.

![Two 16-bit components occupy four bytes per complex pair. At two million pairs per second that produces eight million bytes each second.](../docs/assets/14-recordings.svg)

**Figure reading.** Read I and Q as two halves of one time sample. Two bytes per component give four bytes per pair. At two million pairs per second, 30 seconds needs 240 MB of payload before any header or metadata.

Think of one sample instant as a row with two columns labelled I and Q. Counting only the first column underestimates the space by half. In this raw-format example a 30-second trial should contain about 240 MB of sample data in decimal units. Divide the actual byte count by elapsed seconds and compare. A large disagreement warrants checking the recorded rate and datatype before starting a long capture. [SigMF’s datatype definitions](https://sigmf.org/) distinguish component size, numeric representation and byte order. The [Debian buffer diagram](17-debian.md#field-diagram) explains why ample free space alone cannot guarantee a gap-free file.

**Key points · Byte budget for a complex sample**

- Two 16-bit components require four bytes per pair.
- Container overhead is additional to the sample payload.

**Key points · 14.2 Estimate, measure and revise the storage budget**

- Multiply pairs per second by bytes per pair and by seconds.
- Measure a short actual file to catch a wrong format assumption.

## 14.3 Write a companion note while the station is still tuned

**Section summary.** Record the sample format and rate needed for replay, along with the receiver settings and time of acquisition.

Use a name that sorts in UTC and is safe on common filesystems, for example `20261211T210600Z_7375kHz_AM`. This is a naming example. Keep the recorder’s original file extension and make a plain-text note with the same stem. If the recording was copied from an archive, put the archive’s recording date and your download date in separate fields.

```text
Source: live local receiver / existing public archive / generated test
UTC start and end:
Recorder application and build:
Receiver model, source and host:
RF centre / VFO / sample rate:
Container / encoding / channels or I-Q order:
Live demodulation mode and filter:
Antenna position, power, gain and notch state:
Identification evidence and timestamp inside the file:
Permission or source terms relevant to retention:
Replay software, date and result:
```

For a raw interchange file, *byte order, sample type and component order* are essential. The Signal Metadata Format describes a structured way of pairing sample data with metadata, including datatype and sample rate. Its specification is useful even if you keep ordinary notes. Giving an existing file a new suffix does not convert its encoding or supply missing metadata. [SigMF specification](https://sigmf.org/)

> [!NOTE]
> **Recording the tuned frequency of a narrow IQ capture** <!-- note-the-missing-coordinate-in-a-narrow-iq-file -->
>
> Baseband zero tells you the centre of the recorded slice. It does not tell a later listener where that slice lay on the radio dial. If the file was translated to centre a 7.375 MHz station, store that RF frequency with the resulting rate. The hardware’s earlier tuning centre belongs in the processing history.

**Key points · 14.3 Write a companion note while the station is still tuned**

- Record the sample encoding, rate and RF centre.
- Keep the UTC start and reception circumstances with the samples.

## 14.4 Check recording completeness, playback and file integrity

**Section summary.** Verify integrity, interpretability and content as three separate checks.

1. **Completeness.** Stop the recorder normally. Compare the first and last playable moments with the intended UTC interval. If the first words are already halfway through the announcement, label the recording partial. A correct duration does not establish a correct start time.
2. **Interpretability.** Replay audio in an audio player. Replay IQ in a source that supports the actual format. For IQ, move the VFO away from and back to the original carrier, then try another filter. A WAV container opening in a music player does not establish correct I/Q interpretation.
3. **Integrity after copying.** In Debian run `sha256sum -- "original.wav" "copy.wav"` using the two real paths. Compare the digests. Equal digests establish that those bytes match. They cannot establish that the RF frequency or identity in the filename was correct.

Listen once near a quiet interval as well as near the loudest passage. Clipping can become obvious during a peak while dropouts stand out in steady tones. Note where a fault occurs within the file. A glitch at the same playback timestamp through two different outputs is strong evidence that it is present in the captured material.

> [!NOTE]
> **Checking a raw file against its stated format** <!-- note-what-survives-a-misleading-filename -->
>
> Suppose a raw capture is 3,840,000 bytes. With cf32 samples, each complex pair occupies eight bytes, giving 480,000 pairs. At 48 kS/s that is ten seconds. If replay runs for twenty seconds, inspect the assumed rate and datatype first. For a WAV file, use the frame count from the header instead of dividing its entire on-disk size. Preserve byte order for raw multibyte samples. [SigMF datatype conventions](https://sigmf.org/)

**Key points · 14.4 Check recording completeness, playback and file integrity**

- Compare the SHA-256 digest of the copy with the digest of the original.
- A replayed station ID checks that the intended programme was captured.

## 14.5 Diagnose sample-rate and I/Q playback errors

**Section summary.** Check playback duration and frequency offsets against known values to identify an incorrect sample rate or reversed I/Q channels.

Suppose an IQ recording shows the expected carrier but a second reference known to be above it appears below. Before assigning a surprising frequency, check whether the analyser expects I+jQ or the opposite sign convention. Exchanging the components or reversing the sign of one component can mirror frequency orientation. Use a known positive-offset synthetic tone to test the analysis path.

If every offset and duration is wrong by the same factor, inspect the **effective sample rate**. Playing samples acquired at 48,000 pairs/s as 96,000 pairs/s doubles frequency offsets and halves duration. A correct-looking centre label can hide the mistake because the centre is often metadata supplied separately from the samples.

If the shape looks reasonable but levels are wildly wrong, inspect integer versus float representation and amplitude normalisation. Preserve the original bytes and experiment on a copy. Write down each assumed format rather than trying random combinations until the waterfall looks familiar. [Known two-tone reference](09-lab.md)

> [!NOTE]
> **Playback pitch and sample-rate mismatch** <!-- note-an-octave-reveals-a-rate-mistake -->
>
> If a file captured at 48 kHz is interpreted at 96 kHz, a one-second passage lasts half a second and a 1 kHz tone sounds at 2 kHz. A shifted musical pitch together with the wrong duration is a particularly good lead. Check the declared rate before attributing the effect to receiver tuning.

**Key points · 14.5 Diagnose sample-rate and I/Q playback errors**

- A changed sample rate scales both bandwidth and apparent time.
- Check the side of centre using an asymmetric known signal.

## 14.6 Build a listening collection you can search by evidence

**Section summary.** Build an archive around the evidence you may want to retrieve.

Keep separate directories for original captures, derived audio and notes. A filtered replay exported to share with a colleague is a *derivative*. Record the input filename, time offsets, mode, filter edges and any processing so the result can be reproduced. Retain original timestamps and avoid publishing material for which you lack permission.

An index can start as a small table: UTC, frequency, source, identity confidence, interesting timestamp and filename. Give an uncertain station a neutral label. If a later identification changes, append the evidence and retain the original attribution. Six well-described examples of fading, overload and adjacent interference make a more useful training collection than hundreds of unexplained recordings.

> [!NOTE]
> **Metadata in Broadcast WAVE files** <!-- note-the-archivist-s-version-of-a-wav-file -->
>
> Broadcast WAVE adds a metadata block called bext. It can carry the originator, creation date and time along with the audio. A simple PCM WAV can sound identical in a player yet lack this history. When you make a cleaned excerpt, keep the source identifier and the extraction interval in a companion note too. They survive workflows that preserve the samples but discard optional metadata. [Library of Congress format description](https://www.loc.gov/preservation/digital/formats/fdd/fdd000357.shtml)

**Key points · 14.6 Build a listening collection you can search by evidence**

- Include time and frequency in searchable metadata.
- Link derivative clips to their source capture and editing notes.

**Chapter key points**

- Put sample representation, rate, centre frequency and time beside a raw capture.
- Compare the checksum after copying the file. Replay the segment containing the station announcement to check which programme you saved.
