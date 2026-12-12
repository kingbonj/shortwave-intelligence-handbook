# USB, audio and recording faults on Debian

**Start here.** If the RSP1B disappears when you reconnect USB, [watch the kernel messages during one reconnect](#section-2). If it disappears only after the laptop sleeps, [check which device and application recovered on wake](#section-4).

Check the receive chain in order. First confirm that the kernel lists the USB device. Then check that your desktop account can open it, that only one receiver application is acquiring samples, and that audio reaches the selected output. Record the first failed check before changing packages or permissions.

## 17.1 Capture a baseline without root

**Section summary.** Capture the state visible to your ordinary account before changing services or permissions.

Run the following in a terminal on the Debian desktop **while the station is working**. The commands inspect the host and create one private text file in a directory under your home. Each run uses a UTC timestamp so a later check can be compared with the original. Keep the log locally and redact hardware identifiers before sharing excerpts.

```sh
mkdir -p ~/shortwave-lab
stamp=$(date -u +%Y%m%dT%H%M%SZ)
{
  date -u
  cat /etc/os-release
  dpkg --print-architecture
  uname -r
  lsusb
  lsusb -t
} > "$HOME/shortwave-lab/baseline-$stamp.txt"
```

Append a short human note to your notebook: which port on the computer, cable, RSP1B, GA800 power state, selected SDRconnect source and selected sound output were in use? A USB bus/device address can change after reconnection. Avoid making that temporary address the station’s only identifier. The physical port and observed topology help explain why moving the receiver to a dock changed behaviour. [Debian usbutils](https://packages.debian.org/trixie/usbutils)

> [!NOTE]
> **A baseline made as the ordinary user**
>
> A program launched with elevated privileges may read a device that your normal desktop session cannot open. That makes a privileged test a different experiment. Capture the first successful receiver, playback and recording observations as the user who will operate the station. They form a much better comparison after a permissions or login change.

**Key points · 17.1 Capture a baseline without root**

- Save OS, kernel, USB and application versions.
- Record permission errors rather than treating missing log output as evidence of normal operation.

## 17.2 Follow one reconnect through the kernel

**Section summary.** Follow one reconnect from USB detection to application access.

Stop acquisition and note the time. On a systemd host, use a second terminal with access to the kernel journal to run `journalctl -kf --utc`. Unplug the receiver’s USB cable, wait for the removal event, then reconnect and watch for enumeration. Press Ctrl+C when finished. A user with restricted journal access may see limited output; report that limitation instead of treating an empty log as evidence of no event.

| Observation | What it establishes | Useful next test |
| --- | --- | --- |
| No change in either journal or USB listing | The original test has not established a working USB connection | Use the same port with another known data cable; confirm the log is accessible. |
| Device appears then repeatedly disconnects | Enumeration is unstable | Remove passive hubs, compare another port and note whether the same cable fails in both. |
| Device stays present, application reports busy | USB enumeration succeeded | Exit every receiver client you intentionally started, including a local server; retry once. |
| Stream survives while the sound route vanishes | The audio path needs separate investigation | Use a local file and wired headphones to establish an independent output baseline. |

A line printed at the same second as an audible click is a correlation. Repeat the trial with one changed variable. Do not copy somebody else’s USB permissions rule into a system that already streams normally.

> [!NOTE]
> **USB reconnection and stream restart** <!-- note-a-reconnect-is-a-short-sequence-of-events -->
>
> The cable first changes electrical state, then USB enumeration takes place, then user software may reopen the stream. A log message at one stage cannot stand in for all three. Note the UTC when you unplugged, the new kernel event and the moment fresh waterfall rows appeared. A delay between the last two can reveal a user-space problem.

**Key points · 17.2 Follow one reconnect through the kernel**

- Timestamp the physical reconnect and compare the kernel event.
- If enumeration succeeds, look next at ownership or application access.

## 17.3 Separate disk throughput from free space

**Section summary.** A disk can have sufficient space but still fall behind a sustained write stream.

*Free space* determines how long a recording can grow. *Sustained write rate* helps determine whether the recorder can keep up. A nearly empty removable drive can still be a poor destination for wide IQ. First run `df -h .` in the chosen directory. Make an authorised 30-second trial and verify playback; increase duration only after that succeeds.

If glitches begin during recording, note when they start relative to pressing Record. Repeat once with audio only, then with a lower IQ rate if selectable. Keep the same RF signal and output device. If only wide IQ fails, retain the original rate in the report along with the trial file size and duration. If all live audio stutters with recording off, the disk test addresses the wrong boundary.

Compare a saved file twice. If a gap reappears at **exactly the same elapsed time**, try a different playback output. A file defect follows the timestamp. Resource contention on playback may move with other activity. A successful read of a small test file does not prove sustained operation for a full evening.

### What a recording buffer does during a stall

**Section summary.** Think of the recording buffer as a short reserve of time.

![Queued data rises while samples arrive faster than storage accepts them, then falls when the writer catches up.](../docs/assets/17-debian.svg)

**Figure reading.** The example starts with an empty 2 MB buffer. At 4 MB/s input, a 0.25 s write stall queues 1 MB. Once the writer reaches 8 MB/s it drains the backlog in another 0.25 s while samples keep arriving.

Read time from left to right. The climb means new samples are arriving faster than the recorder can finish writing them. The later decline means the backlog is draining. If it hits capacity first, the recording chain may lose samples or stop. A later directory listing can still show plenty of free space. Rehearse the same capture length and destination and note the UTC of any fault. Compare the saved audio at that instant with the live observation. Use the [known-gap audio exercise](19-waveform.md#field-diagram) to practise locating a repeatable discontinuity before attributing one to disk performance.

**Key points · What a recording buffer does during a stall**

- A brief stall can be absorbed while there is spare buffer capacity.
- A sustained input rate above the output rate eventually causes loss.

> [!NOTE]
> **A buffer measured in seconds**
>
> At one million pairs/s and four bytes per pair, the recorder receives 4 MB/s. A 0.5 s write stall would need roughly 2 MB of spare queue capacity at its start, before overhead. A drive can exceed 4 MB/s on average and still cause a dropout if individual stalls exhaust the free buffer. Compare short and sustained writes and note the timing of the first failure.

**Key points · 17.3 Separate disk throughput from free space**

- Calculate the expected byte rate from the actual sample format.
- Compare a short recording with a longer run on the intended destination.

## 17.4 Catch a stale device after suspend

**Section summary.** After suspend, identify the first resource that did not return.

Reproduce the sequence deliberately while you can observe it. First stop and restart SDRconnect normally without suspending. Record whether the device can be reopened. Then stop acquisition, suspend the laptop, resume and repeat the USB inventory. Reopen the desktop application and confirm the local device, audio sink and streaming state.

If the device exists but the reopened application retains a stale selection, explicitly reselect the local receiver. If USB has disappeared, change one hardware variable. If both are healthy but sound is lost, check whether the desktop restored HDMI or a wireless sink instead of the original headphones. This sequence creates a report that separates a resume issue from a generic “sometimes it fails”.

> [!NOTE]
> **Device handles after suspend and resume** <!-- note-the-same-plug-can-acquire-a-new-identity -->
>
> Suspend and resume can leave an application holding an old device handle even though the receiver is back in the USB listing. Stop acquisition, reselect the device in the application and watch for new rows. Document whether a fresh application session differs from the resumed one before changing drivers.

**Key points · 17.4 Catch a stale device after suspend**

- Compare USB enumeration before and after resume.
- Close stale clients and retest the same receiver before rebuilding drivers.

## 17.5 Keep a useful change record

**Section summary.** Build a record that separates one changed package or setting from background churn.

When an upgrade precedes a fault, list the last successful session and first failed one, then record the relevant package, kernel and SDRconnect build dates. Debian packages and the vendor’s desktop installer have different release histories. An updated browser or unrelated package arriving the same day provides little evidence about a USB failure. Check the package’s actual change notes and the vendor’s release notes before drawing conclusions. [*Debian Reference*](https://www.debian.org/doc/manuals/debian-reference/) · [SDRconnect releases](https://sdrplay.com/sdrconnect/)

Use `diff -u` on the two saved baseline files, quoting their actual paths. Expect the time and possibly the USB bus address to differ. Look for a changed kernel release, missing device, new hub or change of architecture information. Add manual observations about output route and application build. A short excerpt around the meaningful difference is easier for a maintainer to use than two unannotated inventories.

> [!NOTE]
> **Recording how to restore a setting** <!-- note-a-change-record-needs-a-return-route -->
>
> Write the old value next to the new one and include the command or control that restores it. Changing two settings can appear to fix an intermittent fault even when the fault simply failed to recur. A reversible change makes it possible to test whether the symptom returns under its original conditions.

**Key points · 17.5 Keep a useful change record**

- Keep old versions and the first new symptom together.
- Record the rollback or alternative configuration that restored service.

## 17.6 Retest the repair with the original workload

**Section summary.** Close a fault using the workload that originally triggered it.

A repair is demonstrated by reproducing the condition that used to fail and observing it succeed. If a fault appeared after fifteen minutes of IQ capture, a thirty-second audio test is encouraging but incomplete. **Repeat the intended duration** with room to spare on the destination, listen during capture and replay the critical interval.

Record the result as “zero failures in three 20-minute trials after changing the USB cable” if those are your actual observations. Preserve an unresolved alternative, such as an incidental port change, when you could not isolate it. [Receiver fault cases](07-troubleshooting.md)

> [!NOTE]
> **Reproducing the duration of a failed capture** <!-- note-a-short-pass-and-a-long-failure-can-coexist -->
>
> A playback check samples seconds of audio. A scheduled capture may run for an hour and exercise storage, power management and buffering throughout. After a repair, repeat the duration and destination associated with the fault. Record how long the capture ran after the repair and whether it passed the point where it used to stop.

**Key points · 17.6 Retest the repair with the original workload**

- Repeat the same duration, rate, storage path and receiving setup.
- A short successful launch cannot clear a failure that took minutes to appear.

**Chapter key points**

- Collect USB and kernel events in the same time interval as the dropout.
- Test disk writing, live sound and replay separately before changing system settings.
