# Antennas, interference and propagation

## 4.1 The HF environment

Shortwave (HF) occupies 3–30 MHz. Ionospheric refraction can permit reception beyond the visual horizon, but the usable frequencies and distances vary with local time, season, solar conditions and the path between transmitting and receiving stations. Lower HF frequencies often become more useful at night, and higher frequencies may work better during daylight; neither rule is universal.

Absence of a signal on a known frequency does not prove the receiver is faulty. The transmitter may be silent, the schedule may have changed, or propagation may not support the path at that time.

## 4.2 Improve signal-to-noise ratio

Test one change at a time. Compare a permitted reference broadcast from two antenna positions, then repeat with different loop orientations. Note the change in signal relative to the nearby noise floor, not just a larger signal reading. The antenna's directional response can help reject a local noise source.

If possible, compare battery-only antenna operation against USB charging, using the same gain and filter settings. This establishes whether the charging source introduces noise in your specific installation. It does not establish whether indefinite charging is safe; consult the documentation for your unit.

Common interference sources include LED lighting, chargers, computers, displays and power-line networking. Switch only equipment you can safely control; do not open mains equipment or disconnect protective earth. Keep receiving cables away from mains leads and noisy electronics.

## 4.3 Test record

| Variable | Record |
| --- | --- |
| Reference broadcast | Frequency, mode and schedule source |
| Time | UTC start and end |
| Antenna | Position, orientation and power state |
| Receiver | Gain, filter width, sample rate, bias-T state |
| Observation | Relative noise floor, intelligibility and overload symptoms |

Repeat on different days before treating a result as a general finding. No controlled measurements for this handbook's particular reference station have yet been supplied.

## 4.4 Choose a second band when the first is quiet

The band names are approximate wavelengths. A quick conversion is wavelength in metres ≈ 300 divided by frequency in MHz. Thus 6 MHz is near 50 m and 15 MHz near 20 m. Traditional broadcast band names are rounded labels. Tune the broadcaster’s actual frequency.

| Band to try | Example dial region | Listening experiment |
| --- | --- | --- |
| 49 m | Around 6 MHz | Try a scheduled regional or international service after dark. Compare with daylight reception. |
| 41 m and 31 m | Around 7.3 and 9.6 MHz | Compare an evening service with a higher band on the same path if the schedule offers parallel transmissions. |
| 25 m and 19 m | Around 11.8 and 15.3 MHz | Try a daytime broadcast aimed at your region. Note whether it fades as either end of the path approaches darkness. |
| 16 m | Around 17.7 MHz | Try a daytime long-distance target. Use a lower scheduled alternative if the band is quiet. |

Daylight absorption can weaken lower HF signals. Higher frequencies can travel well when ionospheric conditions support the path, or pass through the ionosphere when they do not. Consider daylight at both ends and along the path. A parallel broadcast from a different transmitter site changes two variables at once.

## 4.5 Make a noise map of the room

Choose a quiet patch beside a public broadcast and leave the receiver settings fixed. Compare the window, desk and an interior wall with the loop orientation unchanged. At each position note the noise pattern and whether the nearby broadcast is intelligible. Then repeat at the best position with the loop turned a quarter-turn. This separates the benefit of placement from the benefit of rotation.

Switch one nearby light or charger you control off and back on. A comb of evenly spaced lines that disappears and returns with that device provides a repeatable clue. Record the device and cable positions. With impulsive clicks, compare the receiver’s noise blanker at a low setting. With steady hiss, try modest noise reduction and listen for watery speech. Restore the baseline after each comparison. [SDRplay noise processing application note](https://api.sdrplay.com/docs/SDRconnectNBNRappnote.pdf)
