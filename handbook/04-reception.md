# Antennas, interference and propagation

**Start here.** If a buzz masks speech, [map the noise around the room](#section-5) while keeping the receiver tuned. If speech fades with the loop untouched, [compare the carrier with the nearby noise floor](#section-8) as the words disappear.

## 4.1 The HF environment

**Section summary.** The same receiver can hear a different band an hour later because both the path and local noise change.

Shortwave (HF) occupies 3–30 MHz. Ionospheric refraction can permit reception beyond the visual horizon, but the usable frequencies and distances vary with local time, season, solar conditions and the path between transmitting and receiving stations. Lower HF frequencies often become more useful at night, and higher frequencies may work better during daylight; neither rule is universal.

Absence of a signal on a known frequency does not prove the receiver is faulty. The transmitter may be silent, the schedule may have changed, or propagation may not support the path at that time.

> [!NOTE]
> **The band changes at both ends of the path**
>
> Sunset at the listening desk is only one point on a long route. The transmitter and the ionosphere between the two sites may still be sunlit. Mark local sunset beside the UTC of a signal change and look at daylight along the route. A station can strengthen gradually despite a sharp local sunset time.

**Key points · 4.1 The HF environment**

- Sunlit and dark portions of the path can behave differently.
- Compare a second frequency before diagnosing hardware trouble.

## 4.2 Improve signal-to-noise ratio

**Section summary.** Judge each adjustment by the difference between programme and background.

**Test one change at a time**. Compare a permitted reference broadcast from two antenna positions, then repeat with different loop orientations. Note the change in signal relative to the nearby noise floor, not just a larger signal reading. The antenna's directional response can help reject a local noise source.

If possible, compare battery-only antenna operation against USB charging, using the same gain and filter settings. This establishes whether the charging source introduces noise in your specific installation. It does not establish whether indefinite charging is safe; consult the documentation for your unit.

Common interference sources include LED lighting, chargers, computers, displays and power-line networking. Switch only equipment you can safely control; do not open mains equipment or disconnect protective earth. Keep receiving cables away from mains leads and noisy electronics.

> [!NOTE]
> **Loop orientation and speech intelligibility** <!-- note-the-loudest-position-can-lose-the-most-words -->
>
> Suppose turning the loop reduces the carrier by 3 dB and the interfering noise by 9 dB, with gain and bandwidth fixed. The displayed separation between the carrier and that noise reading increases by 6 dB. Keep the FFT length, window and display averaging fixed as well. Compare speech at both angles. The lower carrier reading can coincide with clearer speech.

### Turn the loop through a noise null

**Section summary.** Compare a noise minimum with the wanted programme at the same angle.

![An ideal small-loop response has two opposite minima. The diagram shows relative pickup as the loop turns past one distant source.](../docs/assets/04-reception.svg)

**Figure reading.** The centre of the figure-eight is the loop position. Read the distance to the curve as relative pickup from that direction. The two minima lie 180° apart. Aim one at a steady buzz and listen to what happens to the wanted voice.

The sketch assumes a stationary source and a rotating loop. In the sketch the distance from the centre represents the received amplitude. It falls to a minimum twice per full turn, so a minimum alone cannot distinguish opposite directions. A desk, the coax and nearby wiring can spoil this ideal shape. Mark the position where a particular buzz is weakest, then check whether speech is easier to follow there. Keep gain fixed and [return to the starting mark](10-workbook.md#field-diagram) before crediting the change to the antenna. Keep separate notes for different noise sources because they may have different minima.

On the broad top of an ideal loop response, a small turn changes pickup only slightly. Near a deep minimum, a small turn can make a buzz reappear distinctly. Approach the quiet angle from each side and **mark both points where the buzz returns**. Their midpoint is a more repeatable desk setting than a guess made in one sweep.

**Key points · Turn the loop through a noise null**

- Turn the assembly slowly and keep the feed slack.
- Repeat the angle to distinguish a null from a fade.

**Key points · 4.2 Improve signal-to-noise ratio**

- A lower meter reading can accompany clearer speech.
- Keep gain and audio level fixed while rotating the loop.

## 4.3 Test record

**Section summary.** Turn an impression into a comparison another session can repeat.

| Variable | Record |
| --- | --- |
| Reference broadcast | Frequency, mode and schedule source |
| Time | UTC start and end |
| Antenna | Position, orientation and power state |
| Receiver | Gain, filter width, sample rate, bias-T state |
| Observation | Relative noise floor, intelligibility and overload symptoms |

Record how much speech you could follow at each position. A clearer voice at the window today gives you a place to try when the programme returns.

> [!NOTE]
> **Logging an interrupted trial** <!-- note-a-fair-comparison-survives-a-missing-reading -->
>
> If the station signs off before you measure the second loop position, mark that trial as incomplete and record the sign-off time. The two positions can only be compared while the programme is still on air.

**Key points · 4.3 Test record**

- Record UTC, frequency, mode and total filter width.
- Write down the control that moved and the one that stayed fixed.

## 4.4 Choose a second band when the first is quiet

**Section summary.** Use a second scheduled band to test whether the first failure was path-specific.

The band names are approximate wavelengths. A quick conversion is wavelength in metres ≈ 300 divided by frequency in MHz. Thus 6 MHz is near 50 m and 15 MHz near 20 m. Traditional broadcast band names are rounded labels. Tune the broadcaster’s actual frequency.

| Band to try | Example dial region | Listening experiment |
| --- | --- | --- |
| 49 m | Around 6 MHz | Try a scheduled regional or international service after dark. Compare with daylight reception. |
| 41 m and 31 m | Around 7.3 and 9.6 MHz | Compare an evening service with a higher band on the same path if the schedule offers parallel transmissions. |
| 25 m and 19 m | Around 11.8 and 15.3 MHz | Try a daytime broadcast aimed at your region. Note whether it fades as either end of the path approaches darkness. |
| 16 m | Around 17.7 MHz | Try a daytime long-distance target. Use a lower scheduled alternative if the band is quiet. |

Daylight absorption can weaken lower HF signals. Higher frequencies can travel well when ionospheric conditions support the path, or pass through the ionosphere when they do not. Consider daylight at both ends and along the path. A parallel broadcast from a different transmitter site changes two variables at once.

> [!NOTE]
> **Two bands can bracket an opening**
>
> If the lower band is noisy and the higher band returns no recognisable station, an intermediate band is an informative third trial. Absorption and the ability of the path to return a signal to Earth vary with frequency in different ways. Record what you heard on each band in a short interval so a changing path does not obscure the comparison.

**Key points · 4.4 Choose a second band when the first is quiet**

- Check both frequencies are in service during the test.
- A distant broadcaster aimed elsewhere is a weak reference for receiver health.

## 4.5 Make a noise map of the room

**Section summary.** Map the room with one channel and move one object at a time.

Choose a quiet patch beside a public broadcast and leave the receiver settings fixed. Compare the window, desk and an interior wall with the loop orientation unchanged. At each position note the noise pattern and whether the nearby broadcast is intelligible. Then repeat at the best position with the loop turned a quarter-turn. This separates the benefit of placement from the benefit of rotation.

Switch one nearby light or charger you control **off and back on**. A comb of evenly spaced lines that disappears and returns with that device provides a repeatable clue. Record the device and cable positions. With impulsive clicks, compare the receiver’s noise blanker at a low setting. With steady hiss, try modest noise reduction and listen for watery speech. Restore the baseline after each comparison. [SDRplay noise processing application note](https://api.sdrplay.com/docs/SDRconnectNBNRappnote.pdf)

> [!NOTE]
> **Mapping individual sources of interference** <!-- note-a-map-of-a-single-buzz -->
>
> Give one recognisable interference sound its own map. A buzz that gets louder toward a monitor and a whistle that gets louder toward a window need separate marks. Combining them into one “noise level” map can hide the fact that moving the loop helped one interference source and worsened the other.

**Key points · 4.5 Make a noise map of the room**

- Mark the original loop position and cable route.
- Repeat a suspected improvement after returning to the starting point.

## 4.6 Compare HF paths at different distances

**Section summary.** Think of the path as a circuit through a changing ionosphere, rather than ranking stations by distance alone.

Some energy reaches nearby receivers along the surface. Some travels upwards and returns after refraction through ionised regions of the atmosphere. Between useful surface coverage and the first returning skywave there can be a *skip zone*. Distance alone is therefore a poor guide to which programme will sound strongest.

The path changes over the day. Increasing ionisation can support a higher usable frequency, while absorption lower in the ionosphere can weaken a lower-frequency daytime path. The useful frequency depends on the whole route, its length and angle, and conditions at the time. Compare a broadcaster’s lower and higher parallel channels when its schedule gives the same transmitter site and target. Different antenna beams or powers are still possible confounders.

Two paths from the same transmitter can arrive with slightly different delays. Their contributions reinforce or cancel differently across the signal bandwidth. During *selective fading*, a carrier and one sideband may fade differently from the other sideband. Distorted AM speech accompanied by a moving dip across the sidebands is a reason to try synchronous detection or the cleaner sideband. Record which worked and how long the improvement lasted.

> [!NOTE]
> **Skip distance and received signal strength** <!-- note-distance-along-the-ground-can-mislead -->
>
> A skywave can return to Earth beyond a nearby listener and give a stronger signal at a more distant site. The launch angle and ionospheric conditions affect where that return occurs. Ground distance alone is insufficient to predict which site will receive the stronger signal.

**Key points · 4.6 Compare HF paths at different distances**

- A higher band can reach a distant target while skipping a nearer one.
- A local noise source can mask either path.

## 4.7 Read a space-weather map alongside your log

**Section summary.** Space-weather products describe regions and probabilities. Connect the map to a timed observation at your own station.

NOAA’s D-Region Absorption Predictions product estimates HF absorption associated with solar X-rays and energetic protons. Read the map’s valid time, units and legend first. Trace the daylight portion of a plausible transmitter-to-receiver path, then compare your reception log with another public service on a substantially different path. A model map describes conditions over a region; your recording also includes transmitter changes, local noise and receiver settings.

Keep the map time in UTC alongside the log. Look for a change over several observations, including a comparison interval when the map was quiet. An isolated missed announcement cannot establish that a solar event caused the loss. [NOAA D-RAP product and interpretation](https://www.spaceweather.gov/products/d-region-absorption-predictions-d-rap)

> [!NOTE]
> **Matching a reception time to a blackout map** <!-- note-the-timestamp-behind-a-blackout-map -->
>
> An X-ray flare can increase absorption on sunlit HF paths quickly. Mark the approximate transmitter, receiver and daylight portion of the route, then compare the time of the drop with the map timestamp. If a local noise comb also rises across the display, both effects remain possible. Repeat a short comparison on a second band and after the event. [NOAA explanation of flares and radio blackouts](https://www.spaceweather.gov/phenomena/solar-flares-radio-blackouts)

**Key points · 4.7 Read a space-weather map alongside your log**

- Locate the daylight portion of the radio path.
- Keep a second-band observation and the issue time of the map.

## 4.8 Read a fade as a sequence of events

**Section summary.** Listen through a fade and note what changes first.

These illustrative readings come from a paper exercise using a single public carrier. Use the same FFT, gain and clear patch beside the signal throughout your own trial.

| Loop position | Carrier | Nearby floor | Displayed separation | Audio |
| --- | ---: | ---: | ---: | --- |
| A | −65 dBFS | −85 dBFS | 20 dB | Whole sentences |
| B | −71 dBFS | −95 dBFS | 24 dB | Clearer pauses |
| Back at A | −66 dBFS | −85 dBFS | 19 dB | Background buzz returns |

At B the carrier fell by 6 dB and the local noise floor fell by 10 dB, giving a **4 dB increase in displayed separation**. Compare the two readings at A to check for fading during the move. Repeat B–A–B to see whether the advantage recurs at B.

Consider a different observation: with the loop stationary, the carrier drops 12 dB, the floor hardly moves, and the programme recovers half a minute later. Try a parallel channel and note whether its fades coincide. If a dip moves across one sideband as speech becomes rough, compare synchronous AM. If the floor rises across many channels together, revisit the room noise test. Each pattern suggests a different next move, even though all three sound like a weak station.

Build a path diary from an actual schedule with [Plan a path across the ionosphere](12-paths.md).

> [!NOTE]
> **How a fade became evidence for the ionosphere**
>
> In his Nobel lecture, Edward Appleton describes varying the transmitted wavelength to study interference between the ground wave and a signal returning from above. Their relative phase changed, producing measurable maxima and minima. On a shortwave AM broadcast, signals arriving over different paths can also cause selective fading. Unequal fading of the sidebands can give speech a hollow sound. [Appleton’s Nobel lecture](https://www.nobelprize.org/uploads/2018/06/appleton-lecture.pdf)

**Key points · 4.8 Read a fade as a sequence of events**

- Loss of one sideband can distort speech while a carrier remains visible.
- Repeated peaks and troughs alone cannot identify the cause.

**Chapter key points**

- Keep mode, width and gain fixed during a placement test.
- Use a second frequency and a timed return to the first before attributing a change to propagation.
