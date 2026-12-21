# Twenty shortwave operating exercises

**Start here.** With the kit unplugged, [trace the cables in exercise 01](#exercise-01). With ten minutes and an audible broadcast, [try the receiver controls by ear](#exercise-04). On a quiet band, [identify an archive clip](#exercise-10) or [resolve two carriers in a recording](#exercise-16).

Start with a charged GA800, a Debian desktop with working sound, the RSP1B and a notebook. The first five exercises build a station you can put away and set up again. Later exercises work best with a short IQ recording you have permission to make and replay. If a broadcast is inaudible, log the attempted path and time. Use a labelled public recording for the listening exercises and mark its origin.

**At the computer.** These instructions use the SDRconnect desktop application on Debian. The handbook on your phone is a reference while you operate the receiver. In the standard layout, **Primary SP** is the main spectrum and waterfall, **Aux SP** shows the selected channel, and the sidebar holds mode, filter and audio controls. If the sidebar is hidden, use the sidebar toggle in Primary SP. The receiver’s Play/Stop starts or stops live samples; the Recording module has its own start/stop control for writing a file. Tool positions can vary with the installed build and layout. [SDRplay control walkthrough](https://www.youtube.com/watch?v=kHOVAJi1JBs) · [Illustrated SDRconnect control map from ICAS](https://icas.to/sdrplay/sdrconnect/SDRconnectBasics-jpn-2.htm)

If the station cuts out, [try exercise 15](#exercise-15) while the setup is still in the failing state. Stop at the exercise checkpoint. A short observation, a sketch or a saved setting is usually enough.

## Station setup and first reception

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

**Checkpoint.** Trace the signal with your finger from loop to free SMA plug. Point to the controller’s RF output. The controller uses its battery and the RSP1B takes power from the computer over USB. [Chelegance product photographs](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/) · [Hardware guide](01-hardware.md)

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

**Checkpoint.** A new RSP1B entry confirms USB detection. With the local RSP1B selected, check that starting acquisition adds waterfall rows and stopping it stops the updates. If the first is missing, try a different cable. If only the second is missing, close other receiver applications and reselect the local device. [SDRplay startup sequence](https://sdrplay.com/product/rsp1b/)

**Desk diagram.** [USB, sample-stream and audio checks](02-linux.md#field-diagram)

**Key points · 02. Find the receiver in Debian**

- Compare before-and-after USB lists.
- Look for new waterfall rows with the local receiver selected.

### 03. Hear something you can identify

**Section summary.** Tune an AM broadcast and write down one phrase, announcement or musical cue you hear.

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
> **Filter bandwidth and consonant intelligibility** <!-- note-a-filter-reaches-the-consonants-first -->
>
> A narrow AM passband can leave much of the vowel sound while removing higher audio frequencies that distinguish consonants. A familiar phrase can still seem clear because you know the missing words. An unfamiliar voice reading names makes a more revealing test of what the filter has removed.

**Check the noise controls on one phrase.** If you have an IQ recording containing intermittent clicks, replay a ten-second interval with both blankers off. Enable only the wideband blanker under AGC/Squelch, adjust its threshold and replay from the same point. Note whether a click disappears and whether you can still transcribe the same words. Turn blanking off, then try audio noise reduction alone. Restore both settings. If your sample contains no impulses, record that observation and use it to practise locating the controls. [Noise controls and comparison table](03-operation.md#section-4)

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

**Find the saved channel in SDRconnect 1.0.12.** In Frequencies, use Search to locate the name you saved. Select the entry, compare the VFO frequency with your log and check the mode and width. Clear the search to see the other entries. This release remembers sort preference and column order, so the row may appear in a different position after restarting. [Release notes, page 2](https://sdrplay.com/wp-content/uploads/2026/04/SDRconnect_Release_Notes-1.pdf)

**Key points · 05. Make a bookmark that survives a restart**

- Restart and recall the saved entry.
- Confirm mode and filter width as well as tuning.

**Key points · Station setup and first reception**

- A correct cable sketch should show two power sources.
- After restarting the application, recall the bookmark and compare its frequency, mode and filter width with your log.

## Band monitoring and signal identification

**Section summary.** Compare what you hear with a waterfall sketch, a seasonal schedule, a time-station announcement or an archive recording.

### 06. Sketch one minute of an AM waterfall

**Section summary.** Describe a minute in time order so another listener can recognise it.

1. With the GA800 on battery and a public AM programme audible, set a span that includes the carrier and neighbouring channels. In Terminal run `date -u` and start a one-minute timer on your phone or watch.
2. On paper draw a frequency axis centred on the VFO reading. Watch where each **new** waterfall line enters the display and draw an arrow for time. Mark the carrier as a straight line.
3. Every ten seconds add a mark for the activity to its left and right. Beside each mark write what you heard, such as a pause, a voice or music. Leave gain, zoom and filter alone.
4. Compare a quiet interval with a loud one. Find an interval where the carrier persisted as the sidebands faded or spread. If you cannot distinguish them, zoom in around the same carrier and repeat the minute.

**Keep** the labelled sketch, UTC start and dial setting. A sketch with only a carrier and no audible programme is a useful reason to try a stronger station.

**Desk diagram.** [One AM station on a waterfall](03-operation.md#field-diagram)

**Key points · 06. Sketch one minute of an AM waterfall**

- Separate a steady carrier from programme pauses.
- Note when interference starts relative to an audible event.

### 07. Compare speech reception at two loop positions

**Section summary.** Compare loop positions by how many words survive the noise.

1. Mark A and B on a dry desk at the same height. Choose one loop orientation, for example its plane parallel to the window. Arrange cable slack so moving the loop between marks will not tug the SMA connector.
2. Tune a public AM talk programme. Write down the VFO, filter and RF gain. At A, listen for 20 seconds, note missed words and estimate the height of the carrier above the nearby floor using the spectrum’s vertical scale.
3. Move the GA800 to B without rotating it. Keep the receiver and cable route as steady as possible. Repeat for 20 seconds, then return to A for another 20 seconds. Do not readjust volume to compensate.
4. Compare the two visits to A with the single visit to B. Keep B if words were easier there and the return to A brought back the difficulty. If the two A results differ substantially, leave the choice open.

**Keep** one useful phrase or noise description beside each position. [Antenna comparisons](04-reception.md)

**Desk diagram.** [Turn the loop through a noise null](04-reception.md#field-diagram)

**Key points · 07. Compare speech reception at two loop positions**

- Keep volume and RF gain steady.
- Keep the loop angle fixed and return to position A before comparing the three observations.

### 08. Check a broadcast bookmark against two seasonal schedules

**Section summary.** Treat an old bookmark as a test of the schedule date.

1. In a browser, open a broadcaster’s current and previous seasonal schedules. Locate the **same language, target area and service** in both. Copy the effective dates, weekdays, UTC windows, frequencies and any DRM marking into two rows. [Schedule directory](05-signals.md)
2. Run `date -u` and select a current analogue slot. During that slot, turn on the GA800, select the RSP1B, press **Play** and choose AM. Multiply the current kHz entry by 1000 for the VFO readout in Hz.
3. Hover over the VFO digits and scroll until the readout matches. Check for a carrier and listen for an announcement. Store the entry in your personal list using exercise 05 and include the season in the name.
4. Open the saved entry again and compare its time and units with your two rows. Mark the old entry as historical in your notes. If the frequency stayed the same, look for a changed time or target; an unchanged schedule is also a result.

**Keep** both source links and distinguish “scheduled” from “heard” in each row.

**Desk diagram.** [A one-hop HF path through the ionosphere](12-paths.md#field-diagram)

**Key points · 08. Check a broadcast bookmark against two seasonal schedules**

- Check whether the frequency or target changed with the season.
- Record both the archived value and its replacement.

### 09. Search for a public time signal

**Section summary.** Use the published minute pattern to look for a recognisable public time service.

1. Choose a public time service that can plausibly reach you. For WWV, two candidate frequencies are **5.000 MHz** and **10.000 MHz**. Check the service’s own identification information; propagation to the UK can be poor. [NIST broadcast FAQ](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/nist-radio-broadcasts-frequently)
2. Start the local RSP1B with the GA800 on battery. Select AM, disable squelch and choose about 6 kHz total bandwidth. Set the VFO digits to **5,000,000 Hz** for the first WWV candidate, or use your selected service’s first published frequency.
3. Listen across a minute boundary. Record ticks, tone changes and any voice ID separately. Read the UTC clock and retune to **10,000,000 Hz** or your service’s alternative. Keep the loop and gain fixed.
4. Return to the first frequency. Compare all three intervals. If both channels are empty, retune a known public broadcaster to check the receiver and save the time-service attempt as “not heard”.

**Checkpoint.** WWV in Colorado and WWVH in Hawaii share several frequencies. NIST uses different voices and announcement timing so listeners can distinguish the two when both paths are open. Ticks alone cannot distinguish them. Record a positive identity only when the announcement or another documented identifying feature supports it.

**Desk diagram.** [Where a received time tick can be delayed](15-time.md#field-diagram)

> [!NOTE]
> **WWV and WWVH announcement order** <!-- note-two-voices-sharing-a-minute -->
>
> NIST arranges WWVH’s spoken time announcement earlier in the minute than WWV’s. On a path where both arrive, the order of the voices can help distinguish the signals. Compare a complete minute against the official format and record which parts you actually heard through the fading. [NIST broadcast format](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/wwv-and-wwvh-digital-time-code)

**Key points · 09. Search for a public time signal**

- Try more than one listed frequency.
- A tick without an identifying feature remains tentative.

### 10. Identify an archived recording by ear

**Section summary.** Make a listening note before reading the archive label.

1. Stop acquisition with **Play/Stop** so radio audio cannot mix with browser playback. Leave the RSP1B disconnected if starting here. In Debian’s sound settings choose the speakers or headphones you intend to use.
2. Open the [E03 archive](https://priyom.org/number-stations/english/e03) and [E11 archive](https://priyom.org/number-stations/english/e11) in separate browser tabs. Use each page’s audio player to hear the opening, then pause. Set both to a comfortable volume.
3. Ask a second listener to choose a tab, return its player to the beginning and start it while you look away. On your own, download permitted samples, shuffle them in your audio player and hide the playlist during playback.
4. Before looking at the title write the code you think you heard and a distinguishing feature, such as interval music, cadence or a spoken separator. Reveal the label and repeat using a different sample if available.

**Keep** the recording link, prediction, evidence and actual label. These are audio recordings; there is no IQ spectrum to retune in SDRconnect.

**Desk diagram.** [Hear the sequence in the E03 archive](05-signals.md#field-diagram)

**Key points · 10. Identify an archived recording by ear**

- Write the audible sequence in your own words.
- Compare it with the dated catalogue record.

**Key points · Band monitoring and signal identification**

- Mark a repeatable loop position and a timed programme detail.
- Treat a saved frequency as a lead when the season changes.

## Controlled comparisons of receiver settings and interference

**Section summary.** Control one variable at a time before comparing antennas, modes or recordings.

### 11. Test a local source of evenly spaced interference

**Section summary.** Find a piece of local equipment that changes a family of unwanted lines.

1. Keep the GA800 on battery, place it upright and choose a patch near a public broadcast where several thin lines are visible. Use **Primary SP** zoom until at least five consecutive lines fit on screen. Leave zoom, RF gain and loop position fixed.
2. Point the tuning cursor at the first line, read its frequency on the scale or tune the VFO to its centre and copy the readout. Do the same for the fifth. Subtract the two frequencies and divide by four. For example, 40 kHz from the first to fifth line gives 10 kHz spacing.
3. Choose one accessory you own, such as a desk lamp. Switch it off, on and off again while the receiver keeps streaming. At each change watch where the new waterfall lines enter. Note whether the whole comb changes together.
4. Restore the lamp and return to the original station. Write down whether that one change moved the comb. Avoid interrupting the computer or USB receiver power.

**Keep** first and fifth frequencies, spacing, UTC and each switch state. If no comb is present, record the clear patch and try a different band. A null result is preferable to labelling an unexplained signal.

**Desk diagram.** [Separate site and power changes](11-portable.md#field-diagram)

> [!NOTE]
> **Comb spacing and repetition period** <!-- note-the-spacing-of-a-comb-has-a-reciprocal -->
>
> Equally spaced spectral teeth 20 kHz apart are consistent with a waveform repeating every 50 microseconds. That arithmetic gives a candidate repetition rate, not an identification of the appliance. Watch whether the teeth vanish together when you change one known source, and whether the spacing returns when it is restored.

**Key points · 11. Test a local source of evenly spaced interference**

- Switch or move one permitted device at a time.
- Restore its original state and look for the pattern to return.

### 12. Compare sidebands when an adjacent station interferes

**Section summary.** Compare the two halves of one AM channel during the same programme.

1. Find a public AM programme with interference stronger on one side of its carrier. Select AM and a roughly 6 kHz **Filter Preset**. On **Aux SP**, zoom until the carrier and shaded passband edges are easy to distinguish. Leave loop and RF gain fixed.
2. Listen for 20 seconds. Note which side contains the neighbour: above the wanted carrier is the upper sideband, below it is the lower. Choose the next narrower AM preset and repeat. Listen for both improved speech and lost treble.
3. Return to the original width. Enable asymmetric filter adjustment on **Aux SP**. Move the passband edge on the interfering side inward towards the carrier, **keeping the opposite edge in place**. Watch the shaded region to verify which edge moved. [SDRplay asymmetric filter demonstration](https://www.youtube.com/watch?v=IvS3h4ZKxtc)
4. Select **SAM** if offered in your build and give the detector time to settle. Compare the cleaner side at similar audio volume. For a fair repeat, replay the same IQ passage using exercise 14. Return to AM and restore the original filter afterwards.

**Checkpoint.** Note which edge you moved and whether you could distinguish more words afterwards. If both sides narrowed together, check the asymmetric-filter toggle before repeating.

**Desk diagram.** [Read a 6 kHz AM passband](13-passband.md#field-diagram)

**Key points · 12. Compare sidebands when an adjacent station interferes**

- Note which side faces the adjacent signal.
- Judge improvement by the intelligibility of the words.

### 13. Map a path across sunset

**Section summary.** Compare two bands now and use sunset along the path to plan a later tune.

1. From one broadcaster’s timetable pick a lower and higher frequency for the same programme, UTC slot and target, ideally from the same transmitter. Use exercise 05 to store them as A and B. Check the slot overlaps local sunset; if it does not, choose another service or document an ordinary time-of-day comparison.
2. Mark the GA800’s position and orientation. Select AM and the same filter on both bookmarks. Record the SDRconnect RF gain, then put the controls aside. In a notebook draw columns for UTC, A, B and local noise.
3. Recall A, listen long enough for a phrase, then recall B. Mark each as “clear sentence”, “occasional words”, “carrier only” or “absent”. Write the UTC and note which end of the path is near sunset.
4. Use the path map to choose a band for a later slot. A second visit at dusk is an optional way to test that prediction. For a daytime session, finish by noting what result would make you revise it.

**Keep** the two band entries and your prediction. A single comparison gives you a listening choice. A claim about sunset would need observations across the change in daylight. [HF propagation guide](04-reception.md)

**Desk diagram.** [A one-hop HF path through the ionosphere](12-paths.md#field-diagram)

**Key points · 13. Map a path across sunset**

- Keep UTC, band and target area together.
- Record both heard and missed slots.

### 14. Decide which recording to keep

**Section summary.** Choose audio to replay the programme or IQ to retune a nearby channel afterwards.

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

**Key points · Controlled comparisons of receiver settings and interference**

- Return to the original setting after every trial.
- Choose audio or IQ according to what a later listener needs to recover.

## Frequency, bandwidth and timing measurements

**Section summary.** Use two known tones to check frequency resolution. On air, compare a returned reading with the first before attributing a small change to the receiver.

### 16. Resolve two nearby carriers

**Section summary.** Use the generated IQ pair to predict two offsets before plotting.

1. Leave the receiver stopped. Open the [two-carrier file generator and analysis in §9.12](09-lab.md#section-12), then open Terminal on Debian. Copy the **entire first shell block**, including its final delimiter, into Terminal. Press Enter. It creates a private temporary directory and writes a one-second IQ WAV containing two tones 40 Hz apart.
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

### 18. Estimate uncertainty in a frequency reading

**Section summary.** Separate display precision from the uncertainty of the observation.

1. For a hardware reading, identify an audible public frequency standard as in exercise 09. Fix the loop and gain, enter its nominal frequency, then open the spectrum display settings and note the effective sample rate, **FFT Size** and window. Zoom until its peak is clear of neighbours. Do not apply a frequency correction.
2. With the peak away from the exact capture centre if possible, read its frequency against the calibrated horizontal scale or a frequency marker. Read the peak once and note whether it wanders over the next few seconds. Record displayed precision and bin spacing (rate divided by FFT length). A VFO that says exactly 10 MHz only tells you what you requested.
3. In Debian Calculator, subtract nominal Hz from each measured value. Divide that difference by nominal Hz, then multiply by 1,000,000. For a 10,000,020 Hz reading of a 10,000,000 Hz standard the apparent offset is +2 ppm. If your bin spacing or time variation exceeds 20 Hz, say so alongside the result.
4. Without an audible standard, run exercise 16’s two Python blocks. Use the stronger long-window peak, subtract the known +1000 Hz tone and record the offset in **baseband Hz** alongside the 5.86 Hz bin spacing. Label the result “synthetic file”; the RSP1B was outside this measurement.

**Keep** the nominal and observed frequencies, bin spacing and visible drift. Restore the normal display span. [Measure apparent tuning error](09-lab.md#section-10)

**Desk diagram.** [How FFT bin spacing changes](09-lab.md#field-diagram)

A stable-looking peak can inherit an offset from the receiver clock. Its movement during a short observation tells you about short-term stability. Comparison with a suitable reference addresses accuracy. Give the spread and the reference separately so the next reader can see which uncertainty you actually tested.

**Key points · 18. Estimate uncertainty in a frequency reading**

- State the reference frequency and measurement interval.
- Include the effect of bin spacing or observed drift.

### 19. Compare a level change with the variation between trials

**Section summary.** Compare a reading at B with two readings at A, taken before and after B.

1. Place tape marks for two reproducible GA800 positions, A and B. Use a stable public carrier. Set one RF gain, capture span, FFT size, window and averaging. Write them down and keep the receiver, cable and loop orientation fixed while changing positions.
2. With the VFO on the carrier, use the spectrum’s vertical scale to read its peak and the floor in one nearby clear patch. Use the same patch throughout. Subtract floor from peak, e.g. −65 minus −90 gives 25 dB of displayed separation. Keep both raw readings.
3. Try **A → B → A** once, pausing just long enough to read the same peak and noise patch each time. Check whether moving back restores the original reading. The return gives you a measure of how much the signal changed while you were moving.
4. **Worked decision.** Suppose A reads 18 dB, B reads 21 dB, then A reads 22 dB. The return to A changed by 4 dB while the apparent advantage of B was only 3 dB. Write “position advantage unresolved” and keep the more convenient position. You can work this example on paper if the band is quiet.

**Keep** three values and one decision. If the change at B is comparable to the difference between the two readings at A, record the result as inconclusive. [Power and uncertainty](09-lab.md)

**Desk diagram.** [The A–B–A test at the listening desk](10-workbook.md#field-diagram)

**Key points · 19. Compare a level change with the variation between trials**

- Record all three readings, including trials in which changing position produced no clear difference.
- Use the return to A to judge how much the signal changed.

### 20. Write and test a receiver setup card

**Section summary.** Turn a working tune into a short set of instructions you can use yourself.

1. Choose an existing broadcast bookmark or the two-carrier IQ file. Copy just the settings needed to reopen it. For a broadcast, include UTC, kHz, mode, width and antenna power. For a file, include the filename, sample rate and I/Q order.
2. Put the receiver in its ordinary stopped state, or close the file. Use your card to open the saved source once. With a scheduled broadcast listen for programme audio. With the example IQ file look for peaks near +1,000 and +1,040 Hz using the longer window.
3. Add the first detail you had to look up. If reception has faded, write the last successful checkpoint and the next check.

**Example card.** Two-carrier file, 48,000 complex pairs/s, left I and right Q. Open using the chapter 09 analysis, use 8,192 samples and check the two positive offsets. If they appear on the negative side, check the channel order. [Replay and file checks](14-recordings.md#section-4)

**Key points · 20. Leave a station card**

- Record one recognisable result beside the settings.
- A precise file path or frequency unit can save a second setup from scratch.

**Key points · Frequency, bandwidth and timing measurements**

- State bin spacing or timing resolution alongside measured differences.
- Write the handover so another operator can reproduce the result.

**Chapter key points**

- On your station card, record one tune you can repeat, including UTC, dial, mode and filter width.
- If two settings sound equally clear, record both settings and the phrase you heard.
