# Inside the passband

For digital broadcasts see the [decoder and input-format directory](22-software.md#section-4).

A shortwave receiver makes three different selections before you hear a word. Its front end admits a region of radio spectrum. Its digital tuning selects a channel inside the captured span. Its demodulator converts the changing radio waveform into something the loudspeaker can reproduce. A control at the wrong stage can make a problem quieter while leaving its cause untouched.

## 13.1 Draw the edges before choosing a preset

Take a wanted carrier at 7375 kHz. A symmetric 6 kHz receive filter spans roughly 7372–7378 kHz. A neighbour at 7380 kHz lies outside that interval, yet its speech components extend down towards your upper edge. If the neighbour has useful sideband energy 3 kHz below its carrier, some of it reaches 7377 kHz. Both programmes occupy that part of the spectrum. The filter cannot assign the overlapping energy to its original speaker.

Narrow the filter to 4 kHz total and the upper edge falls at 7377 kHz. Listen for two effects: reduced interference and the loss of high-frequency detail in the wanted voice. A real filter has a transition region; its labelled edge is not a brick wall. Changing width by 100 Hz may have little audible effect until the interfering sideband is well into the attenuated region. [PySDR filter diagrams and frequency response](https://pysdr.org/content/filters)

Use the passband calculator below to put numbers on that choice. Its edges are idealised arithmetic limits. Actual attenuation depends on the receiver’s filter shape.

### Read a 6 kHz AM passband

![An AM receiver centred at 6000 kHz with a 6 kHz total filter has nominal edges at 5997 and 6003 kHz.](../docs/assets/13-passband.svg)

Put a 1 kHz test tone on an imaginary AM transmitter at 6000 kHz. It produces sideband components at 5999 and 6001 kHz, both within the shaded region. A 4 kHz tone would put components at 5996 and 6004 kHz, beyond the nominal edges. This is why narrowing a filter can make consonants less distinct even as neighbouring interference falls. Real filter skirts roll off gradually. The sketch marks nominal limits. Use the calculator below to predict the edges at another centre, then compare with the [filter responses illustrated by PySDR](https://pysdr.org/content/filters).

## 13.2 Keep the useful half of an AM broadcast

For ordinary double-sideband AM, each sideband contains a version of the programme audio. When a higher-frequency neighbour dominates, the wanted lower sideband may remain readable. First tune the carrier correctly in AM and identify which side is occupied by the neighbour. In Aux SP enable asymmetric filter adjustment and pull the upper edge inward. Leave enough of the lower side to preserve the frequencies needed for speech.

Listen to an entire sentence at a fixed volume before deciding. Some sounds that distinguish words carry little energy. A narrow passband can sound pleasantly quiet while removing those sounds. Test a word you could not understand with the wider setting; if it remains unintelligible, the gain in listening comfort has not solved the original problem.

For synchronous AM, the detector uses a local carrier reference locked to the received signal. This can reduce some distortion from selective fading. A carrier too weak or unstable for reliable lock can produce poor results. Compare AM and SAM on the same replayed interval. Repeating the comparison live may simply select different moments in a fade. [SDRplay asymmetric filter demonstration](https://www.youtube.com/watch?v=IvS3h4ZKxtc)

**How an AM carrier carries one tone.**

![The carrier oscillates rapidly while its amplitude follows the slower audio tone.](../docs/assets/am-envelope.svg)

The frequency sketch earlier in this chapter spread the signal out along the dial. Here the horizontal axis is time. Follow the tops of the fast oscillations with your eye. Their outline repeats at the audio tone frequency. An envelope detector recovers that slower change. In a real broadcast many audio frequencies contribute to the outline, and selective fading can distort it. Compare the shape with the [waterfall view of a programme](03-operation.md#field-diagram).

## 13.3 Hear a tuning error

Imagine a single upper-sideband tone transmitted 1000 Hz above its suppressed carrier reference. With the receiver tuned 100 Hz too high, that component lies 900 Hz above the receiver reference. The recovered tone shifts down. A voice contains many components; shifting them all by the same amount changes the relationships that make speech sound natural. This is why moving the dial slightly can transform an unintelligible SSB voice.

On an authorised voice recording with a known dial frequency, start at that frequency in the correct sideband. Move the VFO one small step, listen, return to the reference, then step the other way. Keep the filter and volume fixed. Record the offset at which the voice sounded most natural **and** the nominal reference. Without independent identification, choosing the most natural pitch does not establish a transmitter frequency to laboratory accuracy.

CW reception takes advantage of the same difference-frequency idea. A keyed RF carrier has no audio pitch of its own. The receiver produces an audible beat. A narrower CW filter rejects nearby noise and signals, but a very narrow filter can make short elements sound less distinct. Use an authorised practice sample to compare comfortable tone pitch and readable timing independently.

## 13.4 Decide where an unwanted signal entered

| What changes the symptom? | Region to investigate | Next observation |
| --- | --- | --- |
| Moving an AM filter edge removes the second voice | Signals overlap near an edge of the selected channel | Note which side needed rejection and try the cleaner sideband. |
| Reducing RF gain removes many unrelated copies across the capture | One or more analogue stages may be overloaded | Repeat on a steady carrier and test the appropriate broadcast notch. |
| Moving only audio volume changes annoyance but leaves distortion | The problem already exists before the volume control | Inspect the demodulator, tuning, RF gain and source. |
| Pausing a browser stream removes a delayed second voice | Desktop audio routing | Replay the receiver alone before experimenting with RF settings. |
| Display zoom makes peaks look farther apart but their frequencies agree | Display scale | Inspect sample rate, FFT length and window before claiming improved resolution. |

For a strong interferer well outside your tuned channel, the RSP1B’s relevant front-end notch may help because it acts before later stages. A software notch applied to an already distorted stream can erase a visible line without undoing the intermodulation it caused upstream. Test notches one at a time, log the wanted signal and restore the baseline. [RSP1B hardware specifications](https://sdrplay.com/product/rsp1b/)

## 13.5 Recognise the limit of an analogue listening mode

Digital Radio Mondiale transports coded programme and service information across a structured radio signal. Heard through an AM envelope detector, it can sound like steady noise. Select a schedule explicitly marked DRM and compare its documented time and frequency with a conventional AM transmission. A bright, fairly flat block on a waterfall alone cannot identify the multiplex.

Separate three tasks: seeing energy at the right RF frequency, acquiring a digital signal with a compatible decoder, and successfully recovering the selected audio service. Losing audio in a digital receiver can occur abruptly as the channel deteriorates. A visible digital-looking signal can remain on screen below the threshold needed for sustained audio decoding. Use the DRM Consortium’s handbook for transmission modes and service structure, and verify receiver-software compatibility independently. [DRM Consortium handbook](https://www.drm.org/about-drm/drm-handbook/)

## 13.6 Preserve a useful comparison

Start a short permitted IQ recording before making the difficult filter choice. Note the centre frequency and sample rate so the wanted channel and its neighbour are both inside the recorded span. On replay, select a short sentence, write the approximate timestamp and compare three settings on those same words: ordinary AM at the starting width, narrower AM, and asymmetric or synchronous reception as appropriate.

Report the setting, the actual filter edges if available and one audible consequence. “Upper edge reduced until the second voice receded, but the final consonant disappeared” gives a later listener a testable trade-off. “Best filter 4 kHz” leaves out the programme, the neighbour and the reason for choosing it. [Recording and replay](06-logging.md)
