# Take the station to a quieter room

**Start here.** Before packing up, [record a home reference](#section-2) so you know how the station sounded in its usual position. At the new site, [repeat the comparison on the same frequency](#section-3) and note whether the speech is easier to follow.

A loop by the kitchen window can hear a different shortwave band from the same loop beside a desktop monitor. The receiver has travelled only a few metres. The transmitters have barely changed direction. What changed most was the collection of electric fields, cables and conductors close to the antenna. A useful portable test starts there, before driving to a remote location.

## 11.1 Pack for a question

**Section summary.** Choose what to compare at the second site, such as whether the same broadcast has less background buzz on battery power.

Choose one question for the outing. “Can I read the evening broadcast more easily away from the desk?” is specific enough to test. “Is this a better antenna site?” leaves the time, path, band and reference signal undefined. Choose a public programme with an interval long enough to set up twice. Copy the schedule, including time zone and season, before disconnecting the computer from the network.

| Pack together | Purpose | Check before leaving |
| --- | --- | --- |
| GA800 controller, loop and its identified leads | Preserve the same RF chain | Charge as directed for your controller revision; check it can run on battery. |
| RSP1B, supported SMA adaptor and USB data cable | Keep the receiver and its digital connection comparable | Assemble once at home and confirm a moving waterfall. |
| Debian laptop and wired headphones | Remove dependence on an unfamiliar display or audio sink | Test playback and confirm the local RSP1B is the selected source. |
| Site sketch, pencil and two target entries | Continue the comparison without an internet connection | Write UTC times, kHz, mode, target region and a second band. |
| Saved baseline settings | Recover from an accidental touch or retune | Record filter width, gain, notches, sample rate and antenna orientation. |

Keep the equipment dry. A feeder long enough to place the loop elsewhere does not confer a weatherproof rating. Begin at another indoor window or a sheltered dry location under your control. Keep the receiver disconnected from transmitting equipment. [Hardware and assembly](01-hardware.md)

> [!NOTE]
> **A cable can be a control specimen**
>
> Pack the lead used in the last successful home session and label it. If a borrowed lead at the new site behaves differently, the familiar lead gives you a reversible comparison. A bag of several unlabelled leads offers more possible combinations while giving you less evidence about any one failure.

**Key points · 11.1 Pack for a question**

- Bring the adaptor and a known working data lead.
- Keep the test channel and UTC window in the field notes.

## 11.2 Establish the home reference

**Section summary.** The home reference fixes what will count as an improvement away from the desk.

Run the laptop and GA800 on their batteries for the first comparison if charge allows. Record whether any charger remains connected to the computer, including a powered dock. Select AM, open squelch and tune a known broadcast. Listen hands-off. Note one occupied frequency and one nearby clear patch. Fix the spectrum scale and averaging so a later screenshot means the same thing.

Observe for a minute. Every twenty seconds record whether a whole sentence was intelligible, whether the floor changed and whether the carrier faded. Draw the loop plane relative to the window. An entry reading “parallel to glass, controller on sill, coax drops straight down” is reproducible. “Facing the station” is surprisingly difficult to reconstruct.

Stop acquisition before disconnecting the receiver. Support the adaptor and pack the lead loosely. Photograph the routing if it is the very thing you are testing.

> [!NOTE]
> **Take the room’s signature with you**
>
> A brief recording of an empty frequency can be as useful as a favourite station. Save it with the gain, passband and charger state. At the second room, a similar recording gives you two noise backgrounds to compare even if the programme schedule has changed during the move.

**Key points · 11.2 Establish the home reference**

- Record loop orientation, charging state and filter settings.
- Describe the programme against its background rather than comparing volume.

## 11.3 Run the comparison at the second site

**Section summary.** At the second site, separate moving the station from changing its power source.

1. Listen to the laptop’s local audio before starting SDRconnect. Reconnect the USB receiver and use the same USB port where practical. Select the local RSP1B, check bias-T off and assemble the RF path as in the first-listen procedure.
2. Restore the recorded mode, filter and gain. **Confirm the VFO by reading the digits**. A bookmark may also recall settings you did not intend to vary.
3. Recreate the antenna geometry as closely as the new room permits. Let the cable settle and step back. Run the same minute of observations on the same broadcast.
4. Try the clear patch at the same offset. Listen for broad hiss, a buzz that changes with activity, or evenly spaced narrow lines. Record what actually changed.
5. If time permits, return to the first site during the same transmission. If this is impossible, label it a *two-site survey* and repeat in the opposite site order another day.

A lower floor on an automatically rescaled display can appear just as bright as a high one. Compare the **numeric vertical scale** before comparing waterfall colours. If either site required a different gain to prevent overload, record two trials: one at the common usable setting and another at each site’s preferred setting.

> [!NOTE]
> **Why a move takes longer than a fade**
>
> By the time the loop is packed, carried and reconnected, a shortwave path may have changed. Include a nearby interference feature or a stable local reference as well as the distant station. If the local buzz changes reproducibly on returning home, the site comparison has evidence beyond one distant broadcaster’s fading signal.

### Separate site and power changes

**Section summary.** Separate the change of room from the change of power arrangement.

![Four trials separate computer charger state from listening position. Compare horizontally for power and vertically for site.](../docs/assets/11-portable.svg)

**Figure reading.** Read A to B across the desk row to test the laptop charger. Read A to C down the battery column to test position. If only D is noisy, repeat C to D at the window to check whether the charger effect depends on location.

Here the power column refers to the *laptop*; the GA800 stays on its own battery throughout. Start at A and compare B at the same desk. Restore A before moving to C. A change from A directly to D alters two things, so a quieter signal there cannot distinguish distance from charger noise. Keep cable layout as similar as the move allows, and check that unplugging the charger leaves the computer awake. Record a nearby clear frequency as well as the wanted programme. The [loop response diagram](04-reception.md#field-diagram) explains why a small accidental rotation can complicate a site comparison.

**Key points · Separate site and power changes**

- Repeat the home setup before disconnecting chargers.
- Mark the loop orientation at each site.

**Allow a third outcome.** On battery at the window a buzz falls, but the broadcast also fades. Give each position two short trials within the same transmission. Copy a few words at each, then compare both the background and the count of intelligible words. If the two repeats disagree, mark the placement decision unresolved. That is enough to plan a longer test without permanently moving the receiver or buying a longer feeder.

**Key points · 11.3 Run the comparison at the second site**

- Repeat the original signal and settings first.
- Try battery operation as a separate comparison.

## 11.4 Decide which part to move permanently

**Section summary.** Choose a permanent move by finding which component introduced the change.

| Observation across repeated visits | Likely next experiment | Practical decision if it repeats |
| --- | --- | --- |
| Loop farther from the laptop makes speech clearer; receiver location matters little | Keep loop position fixed and change only USB cable routing | Leave the computer at the desk and use the documented separated-loop arrangement. |
| Buzz vanishes when the laptop charger is removed and returns when reattached | Repeat on a clear patch and on the programme with loop and gain fixed | Use battery sessions as the quiet reference and log the charging configuration. |
| Carrier and noise both drop, but speech is easier | Compare their separation at identical FFT and bandwidth settings | Preserve the quieter position even if the signal meter reads lower. |
| Strongest site alternates on successive passes | Repeat on a second broadcast or shorter move interval | Treat propagation or changing room activity as a confounder. |
| Band disappears when a connector is nudged | Power down and substitute one lead or adaptor at a time | Resolve the mechanical fault before comparing antenna sites. |

A useful result can be modest. A spot that removes one lighting comb from the 49 m band during evening listening may be valuable even if it changes little elsewhere. Retain the frequency range, room state and observation date with the conclusion.

> [!NOTE]
> **Move the smallest part that reproduced the benefit**
>
> Suppose the loop by the window is quieter while the computer remains on the desk. Before moving the entire station, repeat with the feeder following its proposed permanent route. A cable placed parallel to a noisy power lead can reintroduce interference even though the loop itself occupies the successful test position.

**Key points · 11.4 Decide which part to move permanently**

- Move the loop while holding the receiver and computer fixed if possible.
- Allow slack at the SMA connector in the final arrangement.

## 11.5 Return with a usable record

**Section summary.** Write down enough physical detail to return to the same experiment next week.

Give each site a neutral name, such as Desk A or Window B. Keep exact household locations out of public reports. Save the original settings and compress your conclusion into three sentences: what improved, the evidence for it, and what changed unintentionally. If the programme ended during the move, keep the trial in the log. It tells you how long your next scheduled window must be.

Before the next visit, replay a short authorised reference clip through the same headphones. It gives you a reminder of the sound you were trying to improve. Playback through the laptop cannot test the antenna, but it can expose a changed audio route that would otherwise invalidate the next listening comparison.

> [!NOTE]
> **Record where the loop was pointing**
>
> “Window sill” identifies a location but leaves the angle unknown. Photograph a fixed feature in line with the plane of the loop and include the nearest section of feeder. This turns a vague place name into a reproducible arrangement even if the desk has been cleared before the next visit.

**Key points · 11.5 Return with a usable record**

- Sketch the cable route and the direction of the loop.
- Record local noise changes that could affect a future comparison.

**Chapter key points**

- Record both your return to the original position and the result at the new site.
- Base a permanent move on repeated intelligibility at relevant listening times.
