# First broadcast desk card

**Start here.** With the kit unplugged, [match the leads and start the receiver](#section-1). Once fresh rows are appearing on the waterfall, [choose a broadcast and tune for speech](#section-2).

## Connect the station

**Section summary.** Lay out the parts on a dry desk. Start with the receiver USB and the GA800 charging lead disconnected.

### Which end goes where?

![Connector recognition drawing showing the BNC bayonet, standard SMA centre pin, USB Type-B and USB-C shapes.](../docs/assets/connector-key.svg)

**Figure reading.** Identify each fitting by its fastening and its centre. A BNC collar locks onto two lugs. The receiver end of the adaptor has a threaded nut with a pin inside it. A similar-looking end with a centre socket is the wrong mating part. Compare the actual kit with the [GA800 assembly guide](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608).

1. **Prepare the loop.** Charge the controller as its leaflet directs, disconnect its charger and switch it off. Seat the loop on the controller. Lock the BNC receiver lead to the controller’s marked radio output and fit the BNC-to-SMA adaptor to the free end. Rest the coax on the desk with the SMA plug disconnected from the RSP1B.
2. **Prove USB first.** If SDRconnect is missing, follow the [Debian installation steps](02-linux.md#section-2). Run `lsusb`, connect the RSP1B by its USB data lead and run it again. Select the local receiver in SDRconnect and press **Play**. Look for new waterfall rows. Open the receiver controls and confirm **Bias-T off**. If its state is unclear, keep the coax disconnected.
3. **Complete the RF path.** Stop the stream and unplug receiver USB. Support the RSP1B, align the SMA plug straight and tighten with your fingers. Switch on the battery-powered GA800, reconnect USB, resume reception and confirm Bias-T is still off. [Detailed connection sequence](00-first.md#section-3)

> [!NOTE]
> **Checking bias-T before connecting the antenna** <!-- note-why-the-last-connector-waits -->
>
> The receiver can send DC out of its antenna socket. Keep the SMA plug out of the antenna socket during the USB test. The receiver then has no electrical connection to the GA800 while you check the Bias-T setting.

**Key points · Connection**

- Battery power serves the loop. USB powers the receiver and returns samples to Debian.
- A fresh waterfall with the coax unplugged is already a useful checkpoint.

## Tune and recognise a programme

**Section summary.** Choose a public AM service aimed at your region during the current UTC interval. The [broadcast planner](21-timetable.md#section-1) also gives a paper timetable.

### Read the dial and the passband together

![A carrier at 7375 kHz centred between AM filter edges at 7372 and 7378 kHz.](../docs/assets/first-am-dial.svg)

**Figure reading.** The centre mark is the station’s carrier. The shaded 6 kHz strip admits 3 kHz on either side. Zoom changes the view. The VFO changes the frequency being heard. The numbers illustrate the winter 2026–27 western Europe example.

1. **Set the dial.** Check `date -u`. For the listed 21:00–21:30 UTC French service to western Europe, enter **7.375 MHz** or **7,375,000 Hz**, choose **AM**, and start at **6 kHz** total width. Outside the listed slot or region, use the primary frequency from your chosen row. [Broadcaster’s schedule](https://www.rri.ro/fr/info-utiles/frequences/horaires-et-frequences-de-rri-pour-lhiver-2026-2027-id1073365.html)
2. **Open the audio.** Lower the listening volume, unmute, open squelch, then bring volume up. Centre the filter on the carrier. A carrier with speech or music on either side gives you a programme to investigate. Listen for an announcement or compare the programme with the broadcaster’s own audio.
3. **If quiet, choose one branch.** Frozen waterfall → reselect the receiver and start acquisition. Fresh rows and silence → check the desktop output with known audio. Hiss on a quiet channel → check UTC, AM and dial units, then try a second listed service. [Symptom index](desk-index.md)
4. **Keep one line.** Record UTC, kHz, mode and the words or music you heard. If the station name is uncertain, leave it open. [How to identify a station](16-reports.md#section-1)

> [!NOTE]
> **Scheduled time and on-air identification** <!-- note-a-clock-and-a-carrier-answer-different-questions -->
>
> Two stations can use the same frequency at different hours. Match the UTC time to the schedule and listen for an on-air identification. Record the name you heard alongside the scheduled name.

**Key points · First tune**

- A programme can be audible before you have enough evidence to give it a name.
- Save the successful frequency, mode and width as your starting point next time.
