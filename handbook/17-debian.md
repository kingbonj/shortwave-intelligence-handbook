# Debian at the fault bench

A working USB radio depends on several agreements: the kernel must see a device, an ordinary desktop user must be able to open it, one application must own the sample stream, and audio must reach the chosen output. The station can fail at any boundary. Collect evidence from the boundary that failed before changing packages or permissions.

## 17.1 Capture a baseline without root

Run the following in a terminal on the Debian desktop while the station is working. The commands inspect the host and create one private text file in a directory under your home. Each run uses a UTC timestamp so a later check can be compared with the original. Keep the log locally and redact hardware identifiers before sharing excerpts.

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

## 17.2 Follow one reconnect through the kernel

Stop acquisition and note the time. On a systemd host, use a second terminal with access to the kernel journal to run `journalctl -kf --utc`. Unplug the receiver’s USB cable, wait for the removal event, then reconnect and watch for enumeration. Press Ctrl+C when finished. A user with restricted journal access may see limited output; report that limitation instead of treating an empty log as evidence of no event.

| Observation | What it establishes | Useful next test |
| --- | --- | --- |
| No change in either journal or USB listing | The original test has not established a working USB connection | Use the same port with another known data cable; confirm the log is accessible. |
| Device appears then repeatedly disconnects | Enumeration is unstable | Remove passive hubs, compare another port and note whether the same cable fails in both. |
| Device stays present, application reports busy | USB enumeration succeeded | Exit every receiver client you intentionally started, including a local server; retry once. |
| Stream survives while the sound route vanishes | The audio path needs separate investigation | Use a local file and wired headphones to establish an independent output baseline. |

A line printed at the same second as an audible click is a correlation. Repeat the trial with one changed variable. Do not copy somebody else’s USB permissions rule into a system that already streams normally.

## 17.3 Separate disk throughput from free space

Free space determines how long a recording can grow. Sustained write rate helps determine whether the recorder can keep up. A nearly empty removable drive can still be a poor destination for wide IQ. First run `df -h .` in the chosen directory. Make an authorised 30-second trial and verify playback; increase duration only after that succeeds.

If glitches begin during recording, note when they start relative to pressing Record. Repeat once with audio only, then with a lower IQ rate if selectable. Keep the same RF signal and output device. If only wide IQ fails, retain the original rate in the report along with the trial file size and duration. If all live audio stutters with recording off, the disk test addresses the wrong boundary.

Compare a saved file twice. If a gap reappears at exactly the same elapsed time, try a different playback output. A file defect follows the timestamp. Resource contention on playback may move with other activity. A successful read of a small test file does not prove sustained operation for a full evening.

### What a recording buffer does during a stall

![Queued data rises while samples arrive faster than storage accepts them, then falls when the writer catches up.](../docs/assets/17-debian.svg)

Read time from left to right. The climb means new samples are arriving faster than the recorder can finish writing them. The later decline means the backlog is draining. If it hits capacity first, the recording chain may lose samples or stop. A later directory listing can still show plenty of free space. Rehearse the same capture length and destination and note the UTC of any fault. Compare the saved audio at that instant with the live observation. Use the [known-gap audio exercise](19-waveform.md#field-diagram) to practise locating a repeatable discontinuity before attributing one to disk performance.

## 17.4 Catch a stale device after suspend

Reproduce the sequence deliberately while you can observe it. First stop and restart SDRconnect normally without suspending. Record whether the device can be reopened. Then stop acquisition, suspend the laptop, resume and repeat the USB inventory. Reopen the desktop application and confirm the local device, audio sink and streaming state.

If the device exists but the reopened application retains a stale selection, explicitly reselect the local receiver. If USB has disappeared, change one hardware variable. If both are healthy but sound is lost, check whether the desktop restored HDMI or a wireless sink instead of the original headphones. This sequence creates a report that separates a resume issue from a generic “sometimes it fails”.

## 17.5 Keep a useful change record

When an upgrade precedes a fault, list the last successful session and first failed one, then record the relevant package, kernel and SDRconnect build dates. Debian packages and the vendor’s desktop installer have different release histories. An updated browser or unrelated package arriving the same day provides little evidence about a USB failure. Check the package’s actual change notes and the vendor’s release notes before drawing conclusions. [Debian Reference](https://www.debian.org/doc/manuals/debian-reference/) · [SDRconnect releases](https://sdrplay.com/sdrconnect/)

Use `diff -u` on the two saved baseline files, quoting their actual paths. Expect the time and possibly the USB bus address to differ. Look for a changed kernel release, missing device, new hub or change of architecture information. Add manual observations about output route and application build. A short excerpt around the meaningful difference is easier for a maintainer to use than two unannotated inventories.

## 17.6 Close the fault with the original workload

A repair is demonstrated by reproducing the condition that used to fail and observing it succeed. If a fault appeared after fifteen minutes of IQ capture, a thirty-second audio test is encouraging but incomplete. Repeat the intended duration with room to spare on the destination, listen during capture and replay the critical interval.

Record the result as “zero failures in three 20-minute trials after changing the USB cable” if those are your actual observations. Preserve an unresolved alternative, such as an incidental port change, when you could not isolate it. A careful conclusion makes the next failure easier to interpret. [Receiver fault cases](07-troubleshooting.md)
