# Tracing receiver faults

**Start here.** If the receiver is silent, [play a local audio file and work back towards the antenna](#section-4). If it plays for a few minutes and then cuts out, [check the waterfall and USB events at the moment sound stops](#section-5).

## 7.1 Establish a baseline

**Section summary.** Find one reproducible success before dismantling a quiet station.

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

> [!NOTE]
> **A fault report needs one success**
>
> “No sound” covers failures at several stages. Add the most recent thing that definitely worked, such as hearing a known WAV through the same headphones a minute earlier. That single success places a boundary around the investigation and is especially useful to a second operator who cannot see your screen.

**Key points · 7.1 Establish a baseline**

- Check USB, waterfall and desktop audio separately.
- A broadcast known to be on air is a better RF test than an empty channel.

## 7.2 Collect a useful diagnostic report

**Section summary.** Collect the information that lets another operator repeat the failure.

Include distribution and version, architecture, kernel, SDRconnect version, RSP1B hardware model, GA800 seller/revision, USB cable and topology, antenna position and power state. Include the exact error message and what changed before the problem occurred. Redact identifiers and any private information. Do not upload intercepted communications as diagnostic examples.

> [!NOTE]
> **A timestamp gives two witnesses a meeting point**
>
> A kernel message at 20:11:03 and an audio hole near the fourth minute of a file might describe the same event. To compare them, someone needs the file’s start time and the clock convention used by the log. Record those once at the start of the trial, before trying to align a fault by ear.

**Key points · 7.2 Collect a useful diagnostic report**

- Keep software versions and the exact error text.
- Describe the smallest sequence that reproduces the symptom.

## 7.3 When a test is inconclusive

**Section summary.** An inconclusive test often changed two variables or used an uncertain signal.

**Change a single variable**, compare against the baseline and repeat. An online public WebSDR can be useful for comparing expected public broadcast activity, but a receiver in a different location experiences different propagation and noise. Agreement or disagreement is not definitive proof of a local fault.

> [!NOTE]
> **A test with two possible answers**
>
> If both a dead antenna and a wrong UTC slot explain an empty frequency, opening the same schedule again tests neither at the receiver. Try a strong, independently identified channel with the same setup. Hearing it establishes a working RF path on that channel. Then try the target again in its published window. If both fail but a saved IQ recording plays, you have narrowed the fault to the live path without yet proving the antenna defective.

**Key points · 7.3 When a test is inconclusive**

- Return to the previous configuration.
- Try a known recording when the live path cannot be controlled.

## 7.4 Follow silence through the receive chain

**Section summary.** Follow silence from the output back towards the antenna.

Start at the **first checkpoint whose result you do not know**. Use the same public AM target while moving between checkpoints.

| Checkpoint | Pass condition | If it fails |
| --- | --- | --- |
| Desktop output | A local sound file plays through the intended speakers or headphones. | Select the output and check its mute and volume. Leave the RF chain alone. |
| USB connection | One entry appears when the RSP1B is connected and stays present. | Try a known data cable and a direct host port. Repeat the before/after comparison. |
| Device ownership | The desktop application can select the RSP1B and start acquisition. | Close other local receiver clients, including a server instance if one is running. Capture the exact error. |
| Sample stream | The waterfall adds fresh lines. A tuning change reveals a different part of the spectrum. | Check the selected source and acquisition state. A paused display or file playback can resemble a live receiver. |
| RF path | A scheduled strong public channel has a carrier and sidebands. | Trace loop, controller power, output lead and adaptor. Check UTC and try a second scheduled band. |
| Demodulation | Speech or music varies with the sidebands. | Centre the VFO, select AM, open squelch and check demodulator bandwidth. |
| Application audio | With the stream running, receiver audio reaches the known working desktop output. | Inspect per-application routing and mute. Reconnect Bluetooth or HDMI outputs only after noting the previously selected device. |

> [!NOTE]
> **Silence at the wrong side of the detector**
>
> A squelch can suppress audio while frequency samples continue to reach the display. Watching a moving waterfall alone cannot establish that a detector is delivering sound to the desktop. Open squelch on a quiet channel and use the mute control once. A change tied to those controls is a clue about where the surviving signal path ends.

### Locate silence with two observations

**Section summary.** Two observations can split a long silence investigation into short branches.

![No fresh waterfall points towards acquisition. Fresh rows plus silence point towards the audio path. Fresh rows plus hiss move the investigation towards tuning and RF.](../docs/assets/07-troubleshooting.svg)

**Figure reading.** Pick the row that matches the desk right now. Fresh waterfall rows plus complete silence lead to the audio checks. If opening squelch produces hiss, move to the RF and tuning row and try a known broadcast.

Begin with a known local audio file. If it is silent too, check the desktop output and headphones. If it plays, start the receiver and observe the newest waterfall edge for several seconds. Hiss that appears when you open squelch is evidence that audio is getting through. It does not show whether the loop is powered or the intended broadcast is on air. Reuse the [first-broadcast checklist](00-first.md#section-5) for that test. If the waterfall freezes just as a USB event appears, save the event time and use the [Debian reconnect procedure](17-debian.md#section-2).

**Key points · Locate silence with two observations**

- Fresh waterfall rows indicate an active stream.
- Known desktop audio tests the downstream sound path.

**Key points · 7.4 Follow silence through the receive chain**

- A successful file replay tests the application and audio path independently of USB.
- A moving waterfall leaves antenna power, tuning and demodulation still to check.

## 7.5 Dropouts after several minutes

**Section summary.** A delayed failure needs a timed workload and a record of what happened at the transition.

First establish whether the symptom is missing audio, frozen samples or a whole USB disconnect. **Note the UTC second** when it happens. On a systemd Debian host the following read-only commands give useful context. Access to the kernel journal depends on account permissions.

```sh
date -u
lsusb -t
journalctl -k -b --utc --since "10 minutes ago" --no-pager
df -h .
```

Run the disk check from the recording destination. On systems using PipeWire with WirePlumber, `wpctl status` lists available sinks and streams. If that command is absent, inspect the desktop sound settings. Redact serial numbers, hostnames and unrelated journal records before sharing diagnostics.

| Repeatable pattern | Next controlled comparison | Evidence worth saving |
| --- | --- | --- |
| Receiver disappears from the USB tree at the glitch | Direct port versus hub, then a second data cable on the same port | Re-enumeration messages aligned to the UTC failure time |
| Audio breaks up, waterfall continues | Replay a known-good local audio file through the same output; try a wired output | Whether all audio or only live SDR audio breaks up |
| Waterfall and sound stall without a USB reset | Reduce acquisition rate if available, leaving tuned frequency and demodulator width fixed | Whether the lower workload restores continuous streaming |
| Fault starts only during recording | Compare live listening, audio capture, then brief IQ capture on the same destination | Free space, measured file growth and length of the replayable recording |
| Fault appears only after sleep | Test one normal stop/start, then one suspend/resume with the same setup | Which stage fails after resume: enumeration, acquisition or output routing |

A system load spike near one audible click is a lead. To test causality, repeat under the lighter setting and restore the original setting once. If the symptom persists during offline playback at exactly the same file position on another output, inspect the recording itself. Variable glitch positions suggest a playback or resource problem.

> [!NOTE]
> **Why a slow fault can look sudden**
>
> Imagine incoming data exceeding sustained write speed by only 0.2 MB/s. An initially empty 60 MB buffer could hide the mismatch for roughly five minutes. The first audible fault then appears long after acquisition started. A ten-second test can pass every time, which makes duration an important part of a believable reproduction.

**Key points · 7.5 Dropouts after several minutes**

- Check whether the USB device remains present at the first dropout.
- Compare recording to disk with monitoring the same stream without writing it.

## 7.6 Identify an unwanted line without chasing it around the band

**Section summary.** Test a suspicious line in both RF and receiver-relative coordinates.

Keep a known public carrier visible. Record its absolute frequency, the hardware centre frequency and the suspect line. Shift the **hardware centre** slightly and retune the VFO to the original public carrier. Ensure both frequencies remain within the usable span.

- A real carrier should return to the same absolute RF frequency. A line pinned to the centre as the hardware centre moves suggests a centre-related artefact.
- A strong signal mirrored about the centre can indicate I/Q imbalance. Repeat with a different centre and see whether the candidate’s apparent frequency changes while the real signal stays put.
- Multiple programme-like signals that collapse when RF gain is reduced suggest overload. If one component overloads the GA800 amplifier first, reducing receiver gain further downstream may have little effect. A negative receiver-gain test leaves that possibility open.
- A comb of evenly spaced lines that follows a nearby powered device suggests local interference. Change one device you control, then restore it to verify the association.

For raw IQ playback, first verify the complex sample rate, signedness, width, byte order, I/Q ordering and recorded centre frequency. A wrong sample rate stretches the frequency and time scales. Reversed spectral orientation suggests checking I/Q convention. Compare with a known recording before inferring a hardware defect. [IQ interpretation](https://pysdr.org/content/sampling)

> [!NOTE]
> **Three different rulers for a moving line**
>
> Record absolute RF, the hardware centre and the candidate’s offset from that centre. Changing the centre by 5 kHz moves a zero-offset artefact by 5 kHz on the absolute dial. A fixed broadcast stays at the same absolute RF and changes its displayed offset. Writing both columns prevents a moving screen position from masquerading as a moving transmitter.

**Key points · 7.6 Identify an unwanted line without chasing it around the band**

- Change the hardware centre while holding the suspect RF frequency in view.
- A line tied to centre is evidence of a receiver-relative artefact.

## 7.7 Make a fault reproducible for another operator

**Section summary.** Make a report small enough to reproduce and detailed enough to distinguish similar faults.

Write a five-line report: last known working configuration, first failing configuration, shortest reproducing sequence, observed result and the **single change that restores operation**. Include exact UTC times, hardware revision, Debian release, kernel, SDRconnect build and the source used. For a failure that occurs intermittently, report a count such as “two interruptions in five ten-minute trials”. A screen capture without settings or a denominator is hard to compare.

If the antenna and software were both changed, return one to the known baseline before deciding where the fault lies. If neither can be restored, describe the result as unresolved and list the missing comparison. [SDRplay support and FAQ](https://sdrplay.com/support/) · [*Debian Reference*](https://www.debian.org/doc/manuals/debian-reference/)

> [!NOTE]
> **The missing step in a reproducible fault**
>
> Starting a second receiver application while the first still owns the device is a different test from starting it after the first has exited. A report that says only “opened both programs” loses the distinction. Include the order and whether the first stream was still acquiring when the second application tried to open it.

**Key points · 7.7 Make a fault reproducible for another operator**

- Include a working comparison and one failing change.
- Avoid posting serial numbers or personal paths unnecessarily.

## 7.8 Three faults that all sound like silence

**Section summary.** Check what still works when sound disappears. Desktop playback, fresh waterfall rows and a recording of the intended programme each rule out a different fault.

| Worked case | First check | Next action and stopping point |
| --- | --- | --- |
| The receiver worked until headphones were unplugged. The waterfall still moves and the carrier has sidebands. | Play a local sound through the desired speakers, then inspect **Audio → Audio Device** in SDRconnect. | Select the same working output and check receiver mute. Once speech returns, preserve the RF settings. |
| Audio cuts out only during IQ capture. The USB tree remains stable. | Replay twice across the same timestamp. Then compare a short audio capture and IQ capture on the same destination. | A gap at the same file position suggests a capture defect. A gap that moves suggests playback load. Record destination free space and the rate that first fails before testing another disk. |
| Opening the computer at a new location produces hiss on every bookmark. | Select a currently scheduled public channel on another band, trace the controller output and test hands-off with the loop on battery. | If a different band yields an identifiable programme, the station can receive. Recheck the original path and schedule before replacing the adaptor. |

A useful repair report ends with the test that would expose the fault again. For the headphones case, disconnect and reconnect them once, restore the intended output and confirm the programme returns. For intermittent IQ loss, repeat the original duration and sample rate. A five-second success cannot close a fault first observed after twenty minutes.

For an example where raising gain makes speech harder to understand, [follow the overload case](18-cases.md#section-1).

> [!NOTE]
> **Three controls that can silence a healthy station**
>
> Audio mute acts after detection. Squelch opens or closes according to its threshold. Moving the channel away from the broadcaster changes the input to the detector. All three can remove a voice. Watch the carrier, the audio meter and the effect of opening squelch to tell which change actually restored it.

**Key points · 7.8 Three faults that all sound like silence**

- Desktop mute and an empty RF channel can both sound silent.
- A single positive observation can eliminate several unrelated causes at once.

**Chapter key points**

- State the last stage that demonstrably worked before changing the next one.
- Repeat the original failing action when assessing a repair.
