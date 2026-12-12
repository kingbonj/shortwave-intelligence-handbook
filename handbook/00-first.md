# Hear your first shortwave broadcast on Debian

Clear a dry patch of desk and lay out the GA800, RSP1B and loose leads with both USB cables unplugged. Keep the loop and controller together for the first test. Once you hear a programme, you can move the loop and judge whether the new position improves reception. You need the internet for the installer and timetable. The broadcast itself comes through the loop.

## 1. Trace the two cables before applying power

### Identify the leads by their ends

| Pick up | Look for | Where it goes |
| --- | --- | --- |
| BNC-to-BNC receiver lead | Round metal collar with two locking slots at each end | From the controller’s radio output to the adaptor at the receiver. It carries the radio-frequency signal (RF). |
| BNC-female to standard SMA-male adaptor | Two lugs on the BNC end. The smaller end has a threaded nut and a centre **pin**. | The BNC lead locks onto the lugs. The pin mates with the centre socket in the RSP1B. A reverse-polarity SMA plug looks similar but has a centre socket and is unsuitable. |
| Receiver USB data lead | Almost square Type-B plug with two bevelled corners, often called a printer plug | From the RSP1B to a data port on the computer. It powers the receiver and returns digital samples. Choose the computer end to fit your port. |
| GA800 charging lead | Small oval USB-C plug | Into the controller to charge its battery. Set it aside during listening. |
| Other leads in some kits | Slim 3.5 mm plug, or a separate loop extension | The slim plug serves radios with a different antenna socket. Keep the extension for the placement test. |

Compare your parts with the [manufacturer’s photograph of the controller and leads](https://chelegance.com/wp-content/uploads/2022/06/deshibo-ga800-active-loop-antenna-controller-and-cables.webp). Kit contents vary. Even if the antenna adaptor is missing, you can do the USB receiver test in section 3.

### Assemble up to the receiver end of the coax

1. **Charge the controller.** Switch it off and use its USB-C port with the charging supply specified in your leaflet. Stay nearby and unplug the charger when the leaflet’s full-charge indication appears. The battery powers the active antenna circuitry. Listening on battery also takes a possible source of radio noise, the charger, out of your first test. Published battery descriptions differ, so follow your unit’s leaflet for the indicator. [Illustrated GA800 guide from Passion Radio](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608)
2. **Mount the loop directly.** Support the housing at the foot of the ring. Line up its connector with the loop connection on top of the controller, as shown in the assembly drawing. For the bayonet fitting, align the two slots with the lugs, press gently and turn the collar until it locks. Stand the loop upright with space to turn the assembly. Direct mounting takes an extension lead and two joints out of the first test. [GA800 assembly drawing](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608)
3. **Attach the receiver lead.** Identify the controller’s separate radio output from its markings or leaflet. Lock one end of the BNC-to-BNC cable there. Fit the adaptor onto the far end of the cable the same way. Hold the metal bodies and lightly draw them apart to check each bayonet has caught. A half-locked connector can work until the cable moves.
4. **Park the free SMA end beside the RSP1B.** Leave it disconnected while you install SDRconnect and check **Bias-T** in section 3. This switch can send DC power out through the receiver’s antenna socket. The GA800 already has its own supply. [RSP1B hardware and getting started](https://sdrplay.com/product/rsp1b/)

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
3. With the antenna still disconnected, open the selected RSP1B’s device controls in SDRconnect. Find **Bias-T** and confirm it is **off**. If its state is unclear, leave the coax aside while you check the [SDRconnect documentation](https://sdrplay.com/sdrconnect/). Fresh waterfall lines at this stage already establish that the receiver and computer are exchanging samples.
4. Stop acquisition and unplug the receiver’s USB lead to remove its power. Support the RSP1B and bring the SMA plug straight to its antenna socket. Start the nut gently with your fingers. It should turn freely for the first few turns. If it catches immediately, back it off and realign it. Finish finger-tight and rest the cable on the desk with a little slack so its weight cannot pull sideways on the socket.
5. Switch on the charged GA800 using its marked power control. Reconnect the RSP1B’s USB cable, select the same receiver, resume acquisition and confirm Bias-T is still off. The controller’s operating indication checks antenna power. Fresh waterfall lines check the sample stream. Intelligible speech or music in section 5 checks the whole path.
6. Turn the listening volume down, unmute the receiver and disable squelch for this exercise. Bring the volume up gradually. With acquisition running, an empty AM channel normally produces hiss. A moving waterfall and silent headphones point first to audio routing, mute or squelch.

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
