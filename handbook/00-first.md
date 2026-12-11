# Hear your first shortwave broadcast on Debian

Start with a charged GA800, the RSP1B, a Debian desktop with working sound and an internet connection for the installer and schedule. The radio programme itself comes through the loop. These are commissioning instructions based on supplier documentation. Reception and installation on this particular station still await a physical test.

## 1. Trace the two cables before applying power

1. Set the GA800 controller on a dry surface and turn it off. Identify the connection for the loop and the separate RF output towards the radio using the markings and leaflet supplied with your unit. Charge the controller as directed, then unplug its USB-C charging lead for the listening test.
2. Fit the loop to the controller in the configuration shown on your leaflet. If using the separate feeder between loop and controller, trace it end to end. Start with the loop upright near a window and give yourself space to turn it.
3. Follow the signal from the controller’s receiver output along the BNC-to-BNC lead. For a lead ending in a male BNC plug, fit a BNC-female to standard SMA-male adaptor. Align the BNC lugs and turn the collar to lock. The SMA end mates with the RSP1B antenna input. Support the cable so its weight does not hang from the SMA socket. The 3.5 mm lead supplied with some kits is for a different receiver input.
4. Leave the SMA end disconnected until you have confirmed the bias-T setting in section 3. The GA800 uses its own battery. The RSP1B receives power and sends samples through its square USB Type-B socket.

**Bench check.** You should be able to trace one RF path from loop to receiver, and a separate USB data path from receiver to computer. The computer’s headphone socket plays audio and has no place in the RF path. [Hardware and assembly](01-hardware.md) · [What happens to the signal inside each box](01-hardware.md#section-7)

### From loop to loudspeaker

![The loop supplies RF to the receiver, USB takes samples to Debian, and SDRconnect turns the selected AM channel into audio.](../docs/assets/00-first.svg)

Trace the drawing with a finger and stop at the first place you can verify a change. Unplugging the RSP1B removes a USB device. Starting acquisition adds fresh waterfall rows. Unmuting a tuned AM channel can produce hiss even between programmes. Each observation checks a different part of the chain. If you hear hiss, try a scheduled station before reinstalling anything. If you see a carrier and hear no sound at all, follow the [audio branch of the silence procedure](07-troubleshooting.md#section-4). Use the [RSP1B getting-started material](https://sdrplay.com/product/rsp1b/) to identify the receiver connections.

## 2. Prepare Debian and install SDRconnect

Open a terminal. Run these commands with the receiver unplugged. Keep the output for comparison.

```sh
cat /etc/os-release
dpkg --print-architecture
uname -r
lsusb
date -u
```

The installer offers x64 and ARM64 builds. On Debian these normally correspond to `amd64` and `arm64`. If `lsusb` is missing, install `usbutils` from Debian. Play a short sound through the desktop and select the speakers or headphones you will use for the radio.

Follow the [Debian installation procedure](02-linux.md), then return here. SDRplay specifies Ubuntu LTS for supported Linux operation. Its non-Ubuntu installer option skips dependency checks. A successful download alone tells you nothing about USB access or sound. [SDRconnect downloads and support](https://sdrplay.com/sdrconnect/)

## 3. Start the receiver and prove samples are arriving

1. Connect the RSP1B directly to the computer with a USB data cable. Run `lsusb` again and look for a new entry. If nothing changed, try another data cable or port before adjusting software.
2. Open SDRconnect as your desktop user. Select the local RSP1B in the device selector at the top left and press **Play**. Watch the waterfall for fresh lines. If the receiver appears in Debian but acquisition fails, close any other programme using the receiver. [SDRplay startup instructions](https://sdrplay.com/product/rsp1b/)
3. Check the RSP1B bias-T is off. With the SMA lead still disconnected, stop acquisition, disconnect the receiver’s USB power, fit the SMA adaptor finger-tight, then reconnect USB and resume with bias-T off. Switch on the charged GA800 according to its leaflet.
4. Turn the listening volume down, unmute the receiver and disable squelch for this exercise. Bring the volume up gradually. With acquisition running, an empty AM channel normally produces hiss. A moving waterfall and silent headphones point first to audio routing, mute or squelch.

## 4. Choose a transmission you can reasonably hear

Read the broadcaster’s season dates, target region, UTC interval, language and transmission mode. Choose analogue shortwave. A digital DRM broadcast needs a decoder and sounds noise-like in ordinary AM. Compare the time with `date -u` before tuning.

**Worked example for western Europe.** Radio Romania International lists its French service on **7375 kHz, 21:00–21:30 UTC**, from **25 October 2026 to 27 March 2027**. Its published backup is 6030 kHz in the event of transmitter trouble. On a receiver displaying MHz, enter **7.375 MHz**. This is a scheduled opportunity, not a reception report. Outside that season, region or time slot, select a current entry aimed at your area. [Broadcaster’s winter schedule](https://www.rri.ro/fr/info-utiles/frequences/horaires-et-frequences-de-rri-pour-lhiver-2026-2027-id1073365.html)

## 5. Turn a visible carrier into intelligible audio

1. In the SDRconnect sidebar choose **Control → Mode → AM**. On the VFO readout, hover over the digit you want to change and turn the mouse wheel. Work from the largest digit down. For the 7375 kHz example the Hz display must read **7,375,000**. Zooming the spectrum changes the view and can leave the listening frequency untouched.
2. Start with roughly **6 kHz total receive bandwidth**. Centre the filter on the carrier, the narrow line down the middle of a conventional AM signal. Programme audio produces activity either side of that line, often in time with syllables or music.
3. Listen for a sentence or musical phrase. If another voice leaks in from the next channel, narrow the filter a little and listen again. If speech is dull and neighbouring channels are clear, widen it. Keep the setting that makes the words easiest to follow.
4. Rotate the loop slowly, pause, then return to the starting position. Compare speech against the background at the same volume. Nearby electrical noise may fall more sharply than the programme as you turn the loop.
5. Wait for a station announcement. Hearing intelligible programme audio completes the receiver check. Record the station as tentative until an announcement or distinctive programme detail supports its identity.

## 6. If the first attempt is quiet

| What you have established | Next observation |
| --- | --- |
| No new USB device | Disconnect the receiver and repeat the before/after USB check with a known data cable. |
| USB entry, no moving waterfall | Reselect the local receiver, press Play and note the exact error if it fails. |
| Moving waterfall, no sound anywhere | Play desktop audio again. Check SDRconnect’s output, mute, volume and squelch. |
| Hiss, no carrier on the target | Recheck kHz/MHz, UTC and season. Try another scheduled analogue broadcast on a different band. |
| Carrier, poor or distorted speech | Centre the AM filter, compare a narrower width, rotate the loop, then test reduced RF gain. |
| Programme heard, identity uncertain | Save time, frequency, language and what you could identify. Leave the station name tentative. |

**At the end of the first ten minutes.** If you heard speech but missed the station name, you have already proved the aerial, sample stream and audio path work together. Leave the controls alone and listen through the next programme boundary. If two scheduled channels produced only hiss, keep the last working checkpoint and start next time with a different band or UTC window. There is no need to repeat installation to investigate an unidentified programme.

For a first log, write one line with UTC date and time, frequency, AM filter width, antenna position, power state, what you heard and how you identified it. Save the frequency as a bookmark. On the next session, try the same broadcast and change just one setting. [Receiver controls](03-operation.md) · [Station log](06-logging.md) · [Troubleshooting](07-troubleshooting.md)
