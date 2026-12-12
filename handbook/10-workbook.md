# Twenty experiments at the listening desk

**Chapter route.** Start with a working sound output and the hardware disconnected. The exercises progress from tracing real cables to an independent handover of the whole station.

Start with a charged GA800, a Debian desktop with working sound, the RSP1B and a notebook. The first five exercises build a station you can put away and set up again. Later exercises work best with a short IQ recording you have permission to make and replay. If a broadcast is inaudible, log the attempted path and time. Use a labelled public recording for the listening exercises and mark its origin.

**At the computer.** These instructions use the SDRconnect desktop application on Debian. The handbook on your phone is a reference while you operate the receiver. In the standard layout, **Primary SP** is the main spectrum and waterfall, **Aux SP** shows the selected channel, and the sidebar holds mode, filter and audio controls. If the sidebar is hidden, use the sidebar toggle in Primary SP. The receiver’s Play/Stop starts or stops live samples; the Recording module has its own start/stop control for writing a file. Tool positions can vary with the installed build and layout. [SDRplay control walkthrough](https://www.youtube.com/watch?v=kHOVAJi1JBs) · [Illustrated SDRconnect control map from ICAS](https://icas.to/sdrplay/sdrconnect/SDRconnectBasics-jpn-2.htm)

**Choose a session to suit the conditions.** With a working broadcast and ten minutes, try exercise 04 to learn which control changes the sound. With a quiet band, try 10 using labelled archive audio or 16 using a generated IQ file. If the station cuts out, do 15 while the setup is still in the failing state. Use the section menu to go straight to an exercise. For each trial keep the starting settings, the one thing you changed, the observable result and the setting you restored.

## First evening · make the station repeatable

**Section summary.** The first five exercises commission the physical, USB and audio paths before asking you to recognise a difficult signal.

### The A–B–A test at the listening desk

**Section summary.** Use a repeated starting condition as a check on an apparent improvement.

![Measure the starting condition, change one setting, and restore the starting condition before deciding whether the change helped.](../docs/assets/10-workbook.svg)

**Figure reading.** Use a mark on the desk as 0°. Listen at the mark, turn the loop a quarter turn, then return to the mark. Hold frequency and gain steady. The second visit to 0° helps you spot fading during the comparison.

Use the loop’s foot as a pointer and make a removable mark. For each position, listen long enough to transcribe a short phrase. If B sounds clearer but the second A is just as clear, the programme or propagation may have improved during the trial. Repeat on the same channel before keeping the new position. If the result repeats, write the three observations beside the one setting you changed. The same sequence works with a filter preset or RF gain. For a direct application during the workbook, jump to [exercise 12 on the two sidebands](10-workbook.md#exercise-12) or [exercise 19 on small differences](10-workbook.md#exercise-19).

**Key points · The A–B–A test at the listening desk**

- Change one factor between A and B.
- A different second A exposes drift during the comparison.

### 01. Draw the station from the cables on your desk

**Section summary.** Build a drawing whose arrows distinguish RF from the two power paths.

1. **Disconnect the RSP1B’s USB cable**. Turn the GA800 controller off and unplug its USB-C charger. On the desk place the loop, controller, BNC-to-BNC lead, BNC-female to SMA-male adaptor and receiver in that order. Set aside the 3.5 mm lead.
2. Fit the loop to the controller’s loop connection as shown on your unit’s leaflet. Start in the direct-mount configuration if your kit permits it. Align the lugs on each BNC socket with the plug slots, push gently and turn the collar until it stops.
3. Attach one end of the BNC lead to the controller’s **receiver output**. Couple the other end to the adaptor. Leave the adaptor’s threaded SMA end free until you check the receiver’s bias-T in exercise 02. Support the cable so it cannot pull on the socket.
4. Draw the connections you actually made. Use a second colour for the cable between the computer and the RSP1B’s square USB Type-B socket. Mark the separate charging port on the GA800. If your controller differs from the picture, identify its two RF connections from its leaflet before proceeding.

**Checkpoint.** Trace the signal with your finger from loop to free SMA plug. You should be able to point to the controller output and explain where each device gets power. [Chelegance product photographs](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/) · [Hardware guide](01-hardware.md)

**Desk diagram.** [Two power paths at the desk](01-hardware.md#field-diagram)

**Key points · 01. Draw the station from the cables on your desk**

- Identify the marked controller output.
- Support the adaptor and leave bias-T off.

### 02. Find the receiver in Debian

**Section summary.** Test USB discovery separately from application acquisition.

1. With the RSP1B unplugged, open **Terminal** from the Debian application menu. Run `mkdir -p ~/shortwave-lab`, then `lsusb > ~/shortwave-lab/usb-before.txt`. If Debian reports “command not found”, install the Debian usbutils package as described in [Debian setup](02-linux.md).
2. Connect the receiver directly to the computer with the USB data cable. Run `lsusb > ~/shortwave-lab/usb-after.txt` and then `diff -u ~/shortwave-lab/usb-before.txt ~/shortwave-lab/usb-after.txt`. Find the new device line marked with a plus sign. Run `lsusb -t` to view the port tree.
3. Open SDRconnect from the desktop menu. In the device selector at the top left choose the local RSP1B, then press **Play**. In **Device Settings**, locate **Bias-T** and check it is off. Watch for new waterfall lines.
4. Stop acquisition and unplug the receiver’s USB cable. Screw the SMA adaptor from exercise 01 onto the RSP1B finger-tight, supporting the adaptor body. Reconnect USB, select the receiver, start acquisition again and verify bias-T remains off. Switch on the GA800 on battery power.

**Checkpoint.** A new USB line proves enumeration; a moving waterfall proves the application is streaming. If the first is missing, try a different cable. If only the second is missing, close other receiver applications and reselect the local device. [SDRplay startup sequence](https://sdrplay.com/product/rsp1b/)

**Desk diagram.** [What each Debian check proves](02-linux.md#field-diagram)

**Key points · 02. Find the receiver in Debian**

- Compare before-and-after USB lists.
- Look for new waterfall rows with the local receiver selected.

### 03. Hear something you can identify

**Section summary.** Finish a first tune with a piece of programme evidence.

1. Run `date -u` in Terminal. Find an analogue broadcast whose UTC interval includes that time and whose target includes your area. Copy its frequency in kHz. The [first-broadcast walkthrough](00-first.md) gives a dated western Europe example.
2. In SDRconnect select **Control → Mode → AM**. Choose a **Filter Preset** near 6 kHz total width, turn squelch off and set the listening volume low. In **Audio → Audio Device**, choose the output that plays a local sound file.
3. Point at one digit of the VFO frequency readout and turn the mouse wheel. The highlighted digit changes. Work from the largest digit down. For a schedule listing of 7375 kHz, a readout in Hz should show **7,375,000**. This number is a tuning example; use your actual schedule entry.
4. Look for a narrow carrier inside the shaded receive filter, with energy spreading either side as the programme plays. Bring up the audio volume and listen through an announcement. If you hear only hiss, try a second scheduled target before changing gain.

**Keep** UTC, the displayed frequency, filter width and the words that supported identification. If the waterfall moves but all channels are silent, check the selected desktop output and the receiver’s mute. [SDRplay direct-entry demonstration, 08:05](https://www.youtube.com/watch?v=kHOVAJi1JBs&t=485s)

**Desk diagram.** [From loop to loudspeaker](00-first.md#field-diagram)

**Key points · 03. Hear something you can identify**

- Check the dial unit and UTC window.
- Log the audible words or music even if identity remains tentative.

### 04. Put names to the controls by ear

**Section summary.** Move one control and predict which part of the signal chain it changes.

1. Tune a readable AM talk programme as in exercise 03. Write down the VFO frequency, **Filter Preset**, volume setting and frequency labels at the two sides of the spectrum. Leave the GA800 in place.
2. Move the receiver’s audio-volume slider towards minimum while watching the carrier. Listen for quieter speech, then restore the original setting. If the RF trace changes substantially, repeat during a steadier passage.
3. In **Control**, select the next narrower **Filter Preset**. Check that the shaded passband shrinks, listen to consonants and restore the first preset. The VFO should still show the original frequency.
4. Use the spectrum zoom control to bring more neighbouring channels into view. Compare the axis labels with your notes. Recheck the VFO, then restore the original span.

**Keep** one observation per control: what changed on screen, what changed by ear and what stayed steady. If you lost the station, retune using the VFO digits rather than dragging the plot.

**Desk diagram.** [One AM station on a waterfall](03-operation.md#field-diagram)

> [!NOTE]
> **A filter reaches the consonants first**
>
> A narrow AM passband can leave much of the vowel sound while removing higher audio frequencies that distinguish consonants. A familiar phrase can still seem clear because you know the missing words. An unfamiliar voice reading names makes a more revealing test of what the filter has removed.

**Key points · 04. Put names to the controls by ear**

- A volume change should affect loudness.
- A bandwidth change can alter both sound and admitted noise.

### 05. Make a bookmark that survives a restart

**Section summary.** Test whether a saved frequency is recoverable at the next session.

1. Tune an identified public broadcast and write down its VFO, mode and bandwidth. Open the **Frequencies** tab to find the stored-frequency list. SDRplay documents the bottom-right column as its default location from v1.0.6; a customised layout can place it elsewhere.
2. Select a personal list or create one in the module. Enable its edit mode and use its add-entry control. **Check the new row against the live VFO**; if it opens empty, enter the frequency using the units in the column. Give it a name that includes the service and season.
3. Finish editing the cell, then **leave edit mode** to save the list in builds following the v1.0.6 behaviour. Tune away by changing a VFO digit. Activate the saved frequency row and check that the VFO returns. Restore AM and the filter yourself if the row only restores frequency.
4. Stop acquisition, close SDRconnect normally and reopen it. Select the local receiver, check bias-T off, reopen your list and recall the row. Compare its settings with your notes.

**Checkpoint.** The row must survive a restart and tune the intended frequency. The last-used channel reappearing on startup alone does not test recall. [SDRplay release notes, Stored frequency module](https://api.sdrplay.com/docs/SDRconnect_Release_Notes.pdf)

**Desk diagram.** [Where audio and IQ recordings branch](06-logging.md#field-diagram)

**Key points · 05. Make a bookmark that survives a restart**

- Restart and recall the saved entry.
- Confirm mode and filter width as well as tuning.

**Key points · First evening · make the station repeatable**

- A correct cable sketch should show two power sources.
- A saved place earns its keep when it still works after restarting the application.

## Explore a band · learn to ask better questions

**Section summary.** Use short, recoverable experiments to connect what you hear with what you can independently check.

### 06. Make a portrait of a minute of radio

**Section summary.** Describe a minute in time order so another listener can recognise it.

1. With the GA800 on battery and a public AM programme audible, set a span that includes the carrier and neighbouring channels. In Terminal run `date -u` and start a one-minute timer on your phone or watch.
2. On paper draw a frequency axis centred on the VFO reading. Watch where each **new** waterfall line enters the display and draw an arrow for time. Mark the carrier as a straight line.
3. Every ten seconds add a mark for the activity to its left and right. Beside each mark write what you heard, such as a pause, a voice or music. Leave gain, zoom and filter alone.
4. Compare a quiet interval with a loud one. Find an interval where the carrier persisted as the sidebands faded or spread. If you cannot distinguish them, zoom in around the same carrier and repeat the minute.

**Keep** the labelled sketch, UTC start and dial setting. A sketch with only a carrier and no audible programme is a useful reason to try a stronger station.

**Desk diagram.** [One AM station on a waterfall](03-operation.md#field-diagram)

**Key points · 06. Make a portrait of a minute of radio**

- Separate a steady carrier from programme pauses.
- Note when interference starts relative to an audible event.

### 07. Find the clearest voice in the room

**Section summary.** Compare loop positions by how many words survive the noise.

1. Mark A and B on a dry desk at the same height. Choose one loop orientation, for example its plane parallel to the window. Arrange cable slack so moving the loop between marks will not tug the SMA connector.
2. Tune a public AM talk programme. Write down the VFO, filter and RF gain. At A, listen for 20 seconds, note missed words and estimate the height of the carrier above the nearby floor using the spectrum’s vertical scale.
3. Move the GA800 to B without rotating it. Keep the receiver and cable route as steady as possible. Repeat for 20 seconds, then return to A for another 20 seconds. Do not readjust volume to compensate.
4. Repeat B–A–B. Compare the two sets of observations. If B sounds clearer both times, mark that desk position for later use. If the two A readings disagree strongly, try again on a steadier signal.

**Keep** the six rows and a sketch of the loop orientation. Position and rotation are separate tests. [Antenna comparisons](04-reception.md)

**Desk diagram.** [Turn the loop through a noise null](04-reception.md#field-diagram)

**Key points · 07. Find the clearest voice in the room**

- Keep volume and RF gain steady.
- Return to the original angle before selecting a position.

### 08. Hear what a season change does to a bookmark

**Section summary.** Treat an old bookmark as a test of the schedule date.

1. In a browser, open a broadcaster’s current and previous seasonal schedules. Locate the **same language, target area and service** in both. Copy the effective dates, weekdays, UTC windows, frequencies and any DRM marking into two rows. [Schedule directory](05-signals.md)
2. Run `date -u` and select a current analogue slot. During that slot, turn on the GA800, select the RSP1B, press **Play** and choose AM. Multiply the current kHz entry by 1000 for the VFO readout in Hz.
3. Hover over the VFO digits and scroll until the readout matches. Check for a carrier and listen for an announcement. Store the entry in your personal list using exercise 05 and include the season in the name.
4. Open the saved entry again and compare its time and units with your two rows. Mark the old entry as historical in your notes. If the frequency stayed the same, look for a changed time or target; an unchanged schedule is also a result.

**Keep** both source links and distinguish “scheduled” from “heard” in each row.

**Desk diagram.** [A one-hop HF path through the ionosphere](12-paths.md#field-diagram)

**Key points · 08. Hear what a season change does to a bookmark**

- Check whether the frequency or target changed with the season.
- Record both the archived value and its replacement.

### 09. Search for a public time signal

**Section summary.** Use the published minute pattern to look for a recognisable public time service.

1. Choose a public time service that can plausibly reach you. For WWV, two candidate frequencies are **5.000 MHz** and **10.000 MHz**. Check the service’s own identification information; propagation to the UK can be poor. [NIST broadcast FAQ](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/nist-radio-broadcasts-frequently)
2. Start the local RSP1B with the GA800 on battery. Select AM, open squelch and choose about 6 kHz total bandwidth. Set the VFO digits to **5,000,000 Hz** for the first WWV candidate, or use your selected service’s first published frequency.
3. Listen across a minute boundary. Record ticks, tone changes and any voice ID separately. Read the UTC clock and retune to **10,000,000 Hz** or your service’s alternative. Keep the loop and gain fixed.
4. Return to the first frequency. Compare all three intervals. If both channels are empty, retune a known public broadcaster to check the receiver and save the time-service attempt as “not heard”.

**Checkpoint.** WWV in Colorado and WWVH in Hawaii share several frequencies. NIST uses different voices and announcement timing so listeners can distinguish the two when both paths are open. Ticks alone cannot distinguish them. Record a positive identity only when the announcement or another documented identifying feature supports it.

**Desk diagram.** [Where a received time tick can be delayed](15-time.md#field-diagram)

> [!NOTE]
> **Two voices sharing a minute**
>
> NIST arranges WWVH’s spoken time announcement earlier in the minute than WWV’s. On a path where both arrive, the order of the voices can help distinguish the signals. Compare a complete minute against the official format and record which parts you actually heard through the fading. [NIST broadcast format](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/wwv-and-wwvh-digital-time-code)

**Key points · 09. Search for a public time signal**

- Try more than one listed frequency.
- A tick without an identifying feature remains tentative.

### 10. Solve a mystery from the sound archive

**Section summary.** Make a listening note before reading the archive label.

1. Stop acquisition with **Play/Stop** so radio audio cannot mix with browser playback. Leave the RSP1B disconnected if starting here. In Debian’s sound settings choose the speakers or headphones you intend to use.
2. Open the [E03 archive](https://priyom.org/number-stations/english/e03) and [E11 archive](https://priyom.org/number-stations/english/e11) in separate browser tabs. Use each page’s audio player to hear the opening, then pause. Set both to a comfortable volume.
3. Ask a second listener to choose a tab, return its player to the beginning and start it while you look away. On your own, download permitted samples, shuffle them in your audio player and hide the playlist during playback.
4. Before looking at the title write the code you think you heard and a distinguishing feature, such as interval music, cadence or a spoken separator. Reveal the label and repeat using a different sample if available.

**Keep** the recording link, prediction, evidence and actual label. These are audio recordings; there is no IQ spectrum to retune in SDRconnect.

**Desk diagram.** [Hear the sequence in the E03 archive](05-signals.md#field-diagram)

**Key points · 10. Solve a mystery from the sound archive**

- Write the audible sequence in your own words.
- Compare it with the dated catalogue record.

**Key points · Explore a band · learn to ask better questions**

- Mark a repeatable loop position and a timed programme detail.
- Treat a saved frequency as a lead when the season changes.

## Controlled comparisons · keep one variable in view

**Section summary.** Control one variable at a time before comparing antennas, modes or recordings.

### 11. Discover what powers a comb of noise

**Section summary.** Find a piece of local equipment that changes a family of unwanted lines.

1. Keep the GA800 on battery, place it upright and choose a patch near a public broadcast where several thin lines are visible. Use **Primary SP** zoom until at least five consecutive lines fit on screen. Leave zoom, RF gain and loop position fixed.
2. Point the tuning cursor at the first line, read its frequency on the scale or tune the VFO to its centre and copy the readout. Do the same for the fifth. Subtract the two frequencies and divide by four. For example, 40 kHz from the first to fifth line gives 10 kHz spacing.
3. Choose one accessory you own, such as a desk lamp. Switch it off, on and off again while the receiver keeps streaming. At each change watch where the new waterfall lines enter. Note whether the whole comb changes together.
4. Restore the lamp and return to the original station. Repeat with a second accessory only after writing down the first result. Avoid interrupting the computer or USB receiver power.

**Keep** first and fifth frequencies, spacing, UTC and each switch state. If no comb is present, record the clear patch and try a different band. A null result is preferable to labelling an unexplained signal.

**Desk diagram.** [Separate site and power changes](11-portable.md#field-diagram)

> [!NOTE]
> **The spacing of a comb has a reciprocal**
>
> Equally spaced spectral teeth 20 kHz apart are consistent with a waveform repeating every 50 microseconds. That arithmetic gives a candidate repetition rate, not an identification of the appliance. Watch whether the teeth vanish together when you change one known source, and whether the spacing returns when it is restored.

**Key points · 11. Discover what powers a comb of noise**

- Switch or move one permitted device at a time.
- Restore its original state and look for the pattern to return.

### 12. Rescue one sideband

**Section summary.** Compare the two halves of one AM channel during the same programme.

1. Find a public AM programme with interference stronger on one side of its carrier. Select AM and a roughly 6 kHz **Filter Preset**. On **Aux SP**, zoom until the carrier and shaded passband edges are easy to distinguish. Leave loop and RF gain fixed.
2. Listen for 20 seconds. Note which side contains the neighbour: above the wanted carrier is the upper sideband, below it is the lower. Choose the next narrower AM preset and repeat. Listen for both improved speech and lost treble.
3. Return to the original width. Enable asymmetric filter adjustment on **Aux SP**. Move the passband edge on the interfering side inward towards the carrier, **keeping the opposite edge in place**. Watch the shaded region to verify which edge moved. [SDRplay asymmetric filter demonstration](https://www.youtube.com/watch?v=IvS3h4ZKxtc)
4. Select **SAM** if offered in your build and give the detector time to settle. Compare the cleaner side at similar audio volume. For a fair repeat, replay the same IQ passage using exercise 14. Return to AM and restore the original filter afterwards.

**Checkpoint.** You should be able to describe which side you rejected and whether speech became easier to follow. If both sides narrowed together, check the asymmetric-filter toggle before repeating.

**Desk diagram.** [Read a 6 kHz AM passband](13-passband.md#field-diagram)

**Key points · 12. Rescue one sideband**

- Note which side faces the adjacent signal.
- Judge improvement by the intelligibility of the words.

### 13. Map a path across sunset

**Section summary.** Build a time series across sunset rather than relying on one strong peak.

1. From one broadcaster’s timetable pick a lower and higher frequency for the same programme, UTC slot and target, ideally from the same transmitter. Use exercise 05 to store them as A and B. Check the slot overlaps local sunset; if it does not, choose another service or document an ordinary time-of-day comparison.
2. Mark the GA800’s position and orientation. Select AM and the same filter on both bookmarks. Record the SDRconnect RF gain, then put the controls aside. In a notebook draw columns for UTC, A, B and local noise.
3. About 20 minutes before sunset recall A, listen for 30 seconds, recall B for 30 seconds and return to A. For each interval mark “clear sentence”, “occasional words”, “carrier only” or “absent”. Use `date -u` for each observation.
4. Repeat shortly after sunset while the transmissions are still scheduled. Repeat on a second day, reversing A and B order. If a bookmark changes mode or bandwidth, restore the common settings before scoring.

**Keep** the two-day table, site, target and schedule. Check whether background noise changed along with reception before attributing a difference to the path. [HF propagation guide](04-reception.md)

**Desk diagram.** [A one-hop HF path through the ionosphere](12-paths.md#field-diagram)

**Key points · 13. Map a path across sunset**

- Keep UTC, band and target area together.
- Record both heard and missed slots.

### 14. Decide which recording to keep

**Section summary.** Choose the capture that preserves the evidence the next listener needs.

1. Open Terminal and run `mkdir -p ~/shortwave-lab/recordings`, then `cd ~/shortwave-lab/recordings`, `pwd` and `df -h .`. Copy the absolute folder path. In SDRconnect **Preferences**, select that folder as the recording destination. Start the local RSP1B on a public signal you may record.
2. Open **Recording** in the lower tool area. In its recording settings choose **IQ**, note the sample rate and encoding if shown, and set pre-roll to zero if enabled. For 16-bit I plus 16-bit Q, multiply pairs/s by 4 and by 30 for the expected bytes. Other encodings require their own byte count.
3. Click the recorder’s start control, time 30 seconds, then click its stop control. Leave device acquisition running. Choose **Audio** in the recorder, repeat for 30 seconds and stop. In Terminal run `ls -lht` to identify the two new files. For exact bytes run `stat -c '%s %n' -- "./your-file.wav"`, replacing your-file.wav with the actual name. Repeat with the other file.
4. Stop live acquisition. Select the IQ file as the playback source using the device/source selector and the file chooser in your build. Start playback; use **IQ Playback** to return to the beginning. Retune slightly within the saved span and change the filter. Restore the original VFO and confirm the same passage returns. Open the audio file with Debian’s audio player and replay it.
5. Return the source selector to the local RSP1B before the next live exercise. If no file appears, recheck the destination in Preferences and that you stopped **recording**, then try a five-second clip.

**Keep** both file sizes, actual durations, chosen mode and whether retuning worked. [SDRplay recording and replay demonstration, 08:54](https://www.youtube.com/watch?v=kHOVAJi1JBs&t=534s)

**Desk diagram.** [Byte budget for a complex sample](14-recordings.md#field-diagram)

**Key points · 14. Decide which recording to keep**

- Measure actual file size and duration.
- Reopen the chosen file before discarding a derivative.

### 15. Find the first failing link

**Section summary.** Locate a broken connection using the last known good observation.

1. Tune a readable AM programme. Note the application volume position, VFO and current UTC. Play a local sound file briefly through the same desktop output and then stop the file.
2. Slide only the SDRconnect volume to zero. **Leave the receiver streaming**. Run `lsusb` in Terminal, watch the waterfall for five seconds and briefly replay the local sound file. Record which checks still pass.
3. Restore the SDRconnect volume. Confirm programme audio returns. Now press the receiver’s **Stop** control instead. Repeat the USB, waterfall and local sound checks.
4. Compare the two cases: with volume zero the waterfall should continue; with acquisition stopped new samples should cease. Press **Play**, check the receiver is live and restore the original settings.

**Keep** a three-column table for USB present, fresh waterfall and application audio. If desktop sound fails too, check **Audio → Audio Device** and the Debian output selection before drawing a conclusion. [Fault isolation](07-troubleshooting.md)

**Desk diagram.** [Locate silence with two observations](07-troubleshooting.md#field-diagram)

**Key points · 15. Find the first failing link**

- Begin at a reproducible working boundary.
- Repeat the failing test after a single change.

**Key points · Controlled comparisons · keep one variable in view**

- Return to the original setting after every trial.
- Choose audio or IQ according to what a later listener needs to recover.

## Measurement bench · show how much you know

**Section summary.** Use numerical fixtures and repeat trials to put limits on conclusions about the live station.

### 16. Resolve two nearby carriers

**Section summary.** Use the generated IQ pair to predict two offsets before plotting.

1. Leave the receiver stopped. Open [the measurement bench](09-lab.md), jump to **9.12**, and open Terminal on Debian. Copy the **entire first shell block**, including its final delimiter, into Terminal. Press Enter. It creates a private temporary directory and writes a one-second IQ WAV containing two tones 40 Hz apart.
2. In that same Terminal run `pwd` and `ls -lh two-carriers.wav`. Keep this window open so the second command block will find the file.
3. Copy and run the **entire second shell block** in 9.12. It analyses the same samples with a Hann window at FFT lengths 1024 and 8192. Read the lines following each length. For the unmodified file expect one reported peak near 984 Hz on the short analysis and two near 1002 and 1037 Hz on the long one.
4. Divide 48000 by each length to get bin spacing. Compare the two values with the 40 Hz separation. To try a closer pair, rerun the first block after editing the generator’s second tone from 1040 to 1020, then rerun the second block in the new directory.

**Checkpoint.** Keep both outputs and the exact generated frequencies. If Python reports a missing WAV file, return to the directory printed by the generator. If Terminal shows a continuation prompt, make sure the closing line containing only `PY` was included.

**Desk diagram.** [How FFT bin spacing changes](09-lab.md#field-diagram)

> [!NOTE]
> **Forty hertz in the time domain**
>
> The relative phase of two tones 40 Hz apart goes through a full turn every 25 ms. A 1,024-sample observation at 48 kHz lasts only about 21 ms. The 8,192-sample observation lasts about 171 ms. This gives a time-domain intuition for why the longer window can distinguish the two tones in this file.

**Key points · 16. Resolve two nearby carriers**

- Keep sample rate and I/Q order fixed.
- Compare bin spacing against the known 40 Hz separation.

### 17. Identify a spur by moving the centre

**Section summary.** Move the hardware centre and track the suspect line in absolute RF.

1. Start the local RSP1B, select AM and identify one stable public carrier. Choose a second thin line near it. Open **Primary SP**, zoom out enough to keep both visible and write their absolute RF frequencies and the hardware centre. Use the hardware centre/LO indication for that last value; the VFO is the listening frequency.
2. Shift the acquisition centre while retaining the same sample rate. If your layout only shows the VFO, first tune far enough away to force a hardware retune, then tune to a frequency slightly above the original carrier. Use a wide enough captured span to contain the original carrier. Check the new centre/LO value or the centre of the full **unzoomed, unpanned** acquisition span. A zoom or pan alone does not perform this test.
3. With the capture centre held there, tune the VFO inside the passband back to the real carrier. Confirm its speech or programme detail. Verify that doing this left the centre different from the baseline. Copy the candidate’s new absolute frequency. Repeat with the centre below the carrier.
4. Compare the three rows. A line following the centre while the identified carrier stays on its published frequency suggests a centre artefact. If the VFO action keeps recentering the device and you cannot independently verify three centre values, mark the trial inconclusive.

**Keep** centre, wanted RF frequency, suspect RF frequency and RF gain for every row. Restore the original centre and VFO. [Troubleshooting unwanted lines](07-troubleshooting.md)

**Desk diagram.** [Compare a fixed carrier and a centre spur](18-cases.md#field-diagram)

If a candidate line is a mirror image of a fixed carrier, their midpoint lies at the tuning centre. Average the two absolute frequencies before each centre change. This extra arithmetic check can expose a wrongly copied dial reading even before you compare the size of the movements.

**Key points · 17. Identify a spur by moving the centre**

- Keep the same span while comparing both displays.
- A centre-locked line follows the tuning change.

### 18. Put an uncertainty on a frequency reading

**Section summary.** Separate display precision from the uncertainty of the observation.

1. For a hardware reading, identify an audible public frequency standard as in exercise 09. Fix the loop and gain, enter its nominal frequency, then open the spectrum display settings and note the effective sample rate, **FFT Size** and window. Zoom until its peak is clear of neighbours. Do not apply a frequency correction.
2. With the peak away from the exact capture centre if possible, read its frequency against the calibrated horizontal scale or a frequency marker. Take **three readings 20 seconds apart** without moving the VFO. Record displayed precision and bin spacing (rate divided by FFT length). A VFO that says exactly 10 MHz only tells you what you requested.
3. In Debian Calculator, subtract nominal Hz from each measured value. Divide that difference by nominal Hz, then multiply by 1,000,000. For a 10,000,020 Hz reading of a 10,000,000 Hz standard the apparent offset is +2 ppm. If your bin spacing or time variation exceeds 20 Hz, say so alongside the result.
4. Without an audible standard, run exercise 16’s two Python blocks. Use the stronger long-window peak, subtract the known +1000 Hz tone and record the offset in **baseband Hz** alongside the 5.86 Hz bin spacing. Label the result “synthetic file”; the RSP1B was outside this measurement.

**Keep** nominal frequency, each observation, FFT settings, range and uncertainty. Restore the normal display span. [Frequency measurement procedure](09-lab.md)

**Desk diagram.** [How FFT bin spacing changes](09-lab.md#field-diagram)

Five measurements that agree closely can all inherit the same offset from a receiver clock. Their spread tells you about repeatability over those observations. Comparison with a suitable reference addresses accuracy. Give the spread and the reference separately so the next reader can see which uncertainty you actually tested.

**Key points · 18. Put an uncertainty on a frequency reading**

- State the reference frequency and measurement interval.
- Include the effect of bin spacing or observed drift.

### 19. Decide whether a small improvement is real

**Section summary.** Challenge a small change with repeated returns to the starting state.

1. Place tape marks for two reproducible GA800 positions, A and B. Use a stable public carrier. Set one RF gain, capture span, FFT size, window and averaging. Write them down and keep the receiver, cable and loop orientation fixed while changing positions.
2. With the VFO on the carrier, use the spectrum’s vertical scale to read its peak and the floor in one nearby clear patch. Use the same patch throughout. Subtract floor from peak, e.g. −65 minus −90 gives 25 dB of displayed separation. Keep both raw readings.
3. Move the loop in the order **A, B, B, A**, allowing the same settling and observation time at each mark, e.g. ten seconds each. Make the second B a separate observation. Repeat three rounds for twelve rows. Return to the initial position at the end.
4. Separate the six A values and six B values. Sort each group. In Debian Calculator average its third and fourth values for its median; subtract smallest from largest for its range. Compare the difference between medians with the repeated readings’ spread. Displayed peak-to-floor separation is a relative metric dependent on FFT settings.

**Check your arithmetic.** For illustrative A readings of 18, 19, 19, 20, 21 and 23 dB, the median is 19.5 dB and the range is 5 dB. Keep the time order in the original log and **sort a copy** for this calculation.

**Keep** all twelve rows. If two visits to A disagree more than the apparent A/B improvement, report that the test did not resolve the difference. [Power and uncertainty](09-lab.md)

**Desk diagram.** [The A–B–A test at the listening desk](10-workbook.md#field-diagram)

**Key points · 19. Decide whether a small improvement is real**

- Keep the negative trials in the log.
- Report the range alongside the preferred setting.

### 20. Hand the station to another operator

**Section summary.** Test whether another operator can reproduce your successful station.

1. Select a public programme you may record with at least ten minutes left in its UTC slot. Write a handover sheet with primary and backup kHz, mode, filter, schedule link and intended UTC start/stop. Draw the RF cable path and note the GA800 power state and orientation.
2. Have the operator start at the desk with acquisition stopped. Follow the sheet to check the connections, launch SDRconnect, select the local RSP1B, verify bias-T off and press **Play**. Set AM, enter the primary VFO frequency and confirm a moving waterfall and audible programme. Write down the actual start UTC using `date -u`.
3. Select the recording directory and format as in exercise 14. Check `df -h .` in that directory. For the same mode and rate, multiply the measured size of a 30-second trial by 20 to estimate ten minutes. Start the recorder and note its running indication. If the primary is absent, try the documented backup and log the switch time.
4. Stop the **recorder** at the planned finish, then stop **acquisition**. Find the file with `ls -lht` and replay its beginning and end using the appropriate IQ or audio player. Write down the actual duration, identification evidence and any interruption.
5. Give just the sheet to a second operator, or use it yourself another day. Record the first step where a cable, setting or file path had to be guessed. Add that missing detail and repeat that step.

**Finish** with a handover sheet that another person can follow, the settings actually used and a replay result. If neither target was heard, record whether USB, streaming and audio each passed. [Listening record](06-logging.md) · [Diagnostic guide](07-troubleshooting.md)

**Desk diagram.** [Read a SINPO report one digit at a time](16-reports.md#field-diagram)

**Key points · 20. Hand the station to another operator**

- Leave one wiring sketch and a known reference observation.
- Ask the next operator to record the first ambiguous instruction.

**Build the final handover from earlier evidence.** Take the wiring sketch from exercise 01, the saved frequency from 05 and the uncertainty note from 18. Give the next operator those three records and a known IQ file. Ask them to predict where the two test carriers will appear before touching the live radio. If the file test succeeds but live reception fails, keep the handover focused on the physical station, backend or path.

**Key points · Measurement bench · show how much you know**

- State bin spacing or timing resolution alongside measured differences.
- Write the handover so another operator can reproduce the result.

**Chapter key points**

- Each exercise has a checkpoint that can be shown to a second operator.
- An inconclusive observation is reusable if its settings, evidence and next test survive.
