# First broadcast desk card

**Start here.** With the kit unplugged, [match the leads and start the receiver](#section-1). Once fresh rows are appearing on the waterfall, [choose a broadcast and tune for speech](#section-2).

## Connect the station

**Section summary.** Start on a dry desk with both USB leads unplugged.

### Identify the loop, receiver and computer connections

**Section summary.** Match the BNC, SMA and USB fittings to the drawing.

![Connector recognition drawing showing the BNC bayonet, standard SMA centre pin, USB Type-B and USB-C shapes.](../docs/assets/connector-key.svg)

**Figure reading.** Lock the BNC collar onto two lugs. At the RSP1B, use the threaded SMA plug with a centre pin. Compare your parts with the [GA800 assembly guide](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608).

1. **Prepare the loop.** Charge the controller as directed. Unplug its charger, switch it off and seat the loop. Fit the BNC lead to the controller’s radio output and the adaptor to the free end. Leave the SMA plug disconnected.
2. **Check USB and samples.** [Install SDRconnect](02-linux.md#section-2) if needed. Run `lsusb` before and after connecting the RSP1B by USB. Look for the added device. Select the local RSP1B in SDRconnect, press **Play** and look for new waterfall rows. In device settings, confirm **Bias-T off** before proceeding.
3. **Complete the RF path.** Stop the stream and unplug receiver USB. Support the RSP1B, align the SMA plug straight and tighten with your fingers. Switch on the battery-powered GA800, reconnect USB, resume reception and confirm Bias-T is still off. [Detailed connection sequence](00-first.md#section-3)

> [!NOTE]
> **Checking bias-T before connecting the antenna** <!-- note-why-the-last-connector-waits -->
>
> Bias-T sends DC through the antenna socket. The GA800 uses its own battery. Leave the coax disconnected if you cannot confirm the receiver setting.

**Key points · Connection**

- Battery power serves the loop. USB powers the receiver and returns samples to Debian.
- New waterfall rows from the local RSP1B confirm acquisition.

## Tune and recognise a programme

**Section summary.** Choose a public AM service aimed at your region during the current UTC interval. The [broadcast planner](21-timetable.md#section-1) also gives a paper timetable.

### Read the dial and the passband together

**Section summary.** Set the dial to the published carrier and centre the AM filter on it. Use the shaded band to check the selected width.

![A carrier at 7375 kHz centred between AM filter edges at 7372 and 7378 kHz.](../docs/assets/first-am-dial.svg)

**Figure reading.** The centre mark is the station’s carrier. The shaded 6 kHz strip admits 3 kHz on either side. Zoom changes the view. The VFO changes the frequency being heard. The numbers illustrate the winter 2026–27 western Europe example.

1. **Set the dial.** Check `date -u`. For the listed 21:00–21:30 UTC French service to western Europe, enter **7.375 MHz** or **7,375,000 Hz**, choose **AM**, and start at **6 kHz** total width. Outside the listed slot or region, use the primary frequency from your chosen row. [Broadcaster’s schedule](https://www.rri.ro/fr/info-utiles/frequences/horaires-et-frequences-de-rri-pour-lhiver-2026-2027-id1073365.html)
2. **Check the audio output.** Lower the volume, unmute SDRconnect, disable squelch and bring the volume up gradually. Centre the filter on the carrier. Listen for speech or music while the carrier is inside the filter. Listen for an announcement or compare the programme with the broadcaster’s own audio.
3. **If quiet, choose one branch.** Frozen waterfall → reselect the receiver and start acquisition. Fresh rows and silence → check the desktop output with known audio. Hiss on a quiet channel → check UTC, AM and dial units, then try a second listed service. [Symptom index](desk-index.md)
4. **Keep one line.** Record UTC, kHz, mode and the words or music you heard. If the station name is uncertain, leave it open. [How to identify a station](16-reports.md#section-1)

> [!NOTE]
> **Scheduled time and on-air identification** <!-- note-a-clock-and-a-carrier-answer-different-questions -->
>
> Two stations can use the same frequency at different hours. Match the UTC time to the schedule and listen for an on-air identification. Record the name you heard alongside the scheduled name.

**Key points · First tune**

- A programme can be audible before you have enough evidence to give it a name.
- Save the successful frequency, mode and width as your starting point next time.
