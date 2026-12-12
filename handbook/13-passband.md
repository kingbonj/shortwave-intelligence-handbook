# Inside the passband

**Start here.** To see what a 6 kHz AM filter admits, [work out its two edges on the dial](#section-1). If a whistle covers one side of a voice, [listen to the clearer sideband](#section-2).

For digital broadcasts see the [decoder and input-format directory](22-software.md#section-4).

The receiver front end passes a range of radio frequencies. Digital tuning selects a channel within the sampled band, and the demodulator recovers audio from that channel. The effect of a control depends on where it acts. Lowering speaker volume, for example, reduces the loudness of distortion that has already occurred in the receiver.

## 13.1 Draw the edges before choosing a preset

**Section summary.** Passband arithmetic gives a concrete meaning to width and centre frequency.

Take a wanted carrier at 7375 kHz. A symmetric 6 kHz receive filter spans roughly 7372–7378 kHz. A neighbour at 7380 kHz lies outside that interval, yet its speech components extend down towards your upper edge. If the neighbour has useful sideband energy 3 kHz below its carrier, some of it reaches 7377 kHz. Both programmes occupy that part of the spectrum. The filter cannot assign the overlapping energy to its original speaker.

Narrow the filter to 4 kHz total and the upper edge falls at 7377 kHz. Listen for two effects: reduced interference and the loss of high-frequency detail in the wanted voice. A real filter has a *transition region*; its labelled edge is not a brick wall. Changing width by 100 Hz may have little audible effect until the interfering sideband is well into the attenuated region. [PySDR filter diagrams and frequency response](https://pysdr.org/content/filters)

For a symmetric AM filter, subtract half its total width from the carrier to find the lower edge and add half to find the upper edge. You can try other widths in the [web calculator](#passband-tool). Its edges are idealised arithmetic limits. Actual attenuation depends on the receiver’s filter shape.

> [!NOTE]
> **Sideband spacing for a single audio tone** <!-- note-how-much-room-does-one-audio-tone-need -->
>
> A 2 kHz tone in ideal conventional AM makes components 2 kHz below and above the carrier. The distance between them is 4 kHz. This is why a receiver setting expressed as total RF width can have a different number from the useful audio range. Check which quantity a preset displays before drawing its edges.

### Read a 6 kHz AM passband

**Section summary.** Draw the lower and upper edge relative to the tuned carrier.

![An AM receiver centred at 6000 kHz with a 6 kHz total filter has nominal edges at 5997 and 6003 kHz.](../docs/assets/13-passband.svg)

**Figure reading.** Start at the tall 6,000 kHz carrier and move 3 kHz in either direction to the filter edges. Both sidebands share the 6 kHz total width. A tone 1 kHz from the carrier on either side falls inside the shaded band.

Put a 1 kHz test tone on an imaginary AM transmitter at 6000 kHz. It produces sideband components at 5999 and 6001 kHz, both within the shaded region. A 4 kHz tone would put components at 5996 and 6004 kHz, beyond the nominal edges. This is why narrowing a filter can make consonants less distinct even as neighbouring interference falls. Real filter skirts roll off gradually. The sketch marks nominal limits. Use the calculator below to predict the edges at another centre, then compare with the [filter responses illustrated by PySDR](https://pysdr.org/content/filters).

**Key points · Read a 6 kHz AM passband**

- Half of 6 kHz is 3 kHz.
- An interfering carrier outside the nominal edge may still leak through a real filter skirt.

**Nominal edges have slopes.** A carrier at 7378.2 kHz lies 200 Hz outside the calculated upper edge of a 7375 kHz, 6 kHz-wide symmetrical passband. A real filter does not become infinitely deep at that boundary. A strong neighbour can still be audible. Narrow the upper edge if the frontend allows it and compare the same phrase. If the unwanted product remains as you move the edge past it, revisit where in the receiver it was generated. [PySDR filter responses](https://pysdr.org/content/filters)

**Key points · 13.1 Draw the edges before choosing a preset**

- A 6 kHz symmetrical passband extends 3 kHz on each side.
- Compare the calculated edges with the neighbouring signal before widening.

## 13.2 Keep the useful half of an AM broadcast

**Section summary.** Use redundant AM sidebands to avoid interference on one side of the carrier.

For ordinary double-sideband AM, each sideband contains a version of the programme audio. When a higher-frequency neighbour dominates, the wanted lower sideband may remain readable. First tune the carrier correctly in AM and identify which side is occupied by the neighbour. In Aux SP enable asymmetric filter adjustment and pull the upper edge inward. Leave enough of the lower side to preserve the frequencies needed for speech.

Listen to an entire sentence at a fixed volume before deciding. Some sounds that distinguish words carry little energy. A narrow passband can sound pleasantly quiet while removing those sounds. Test a word you could not understand with the wider setting; if it remains unintelligible, the gain in listening comfort has not solved the original problem.

For synchronous AM, the detector uses a local carrier reference locked to the received signal. This can reduce some distortion from selective fading. A carrier too weak or unstable for reliable lock can produce poor results. Compare AM and SAM on **the same replayed interval**. Repeating the comparison live may simply select different moments in a fade. [SDRplay asymmetric filter demonstration](https://www.youtube.com/watch?v=IvS3h4ZKxtc)

> [!NOTE]
> **Filter choice for single-sided interference** <!-- note-a-whistle-tells-you-which-side-to-borrow -->
>
> With an AM carrier at 6,000 kHz, an unwanted narrow carrier at 6,001 kHz lies on the upper side. Recovering the lower sideband alone can retain the broadcaster’s speech while rejecting much of that whistle. Try it on a recording containing both sides and compare the very same word before judging the improvement.

### How an AM carrier carries one tone

**Section summary.** Follow the envelope over several RF cycles, then connect its repetition rate to the spacing of the sidebands.

![The carrier oscillates rapidly while its amplitude follows the slower audio tone.](../docs/assets/am-envelope.svg)

**Figure reading.** Follow the upper outline for one slow cycle. The rapid oscillations inside are the RF carrier. The time between successive crests of the outline is one period of the modulating tone that an AM detector can recover.

The frequency sketch earlier in this chapter spread the signal out along the dial. Here the horizontal axis is time. Follow the tops of the fast oscillations with your eye. Their outline repeats at the audio tone frequency. An envelope detector recovers that slower change. In a real broadcast many audio frequencies contribute to the outline, and selective fading can distort it. Compare the shape with the [waterfall view of a programme](03-operation.md#field-diagram).

**Key points · How an AM carrier carries one tone**

- Envelope peaks recur at the modulation rate.
- A pure modulating tone produces one ideal sideband on each side of the carrier.

**Key points · 13.2 Keep the useful half of an AM broadcast**

- Keep the carrier reference stable when comparing sides.
- Retain the clearer side only if speech actually improves.

## 13.3 Hear a tuning error

**Section summary.** Tuning error sounds different with different detectors.

In the diagram the upper-sideband signal contains one tone 1000 Hz above its suppressed carrier reference. With the receiver tuned 100 Hz too high, that component lies 900 Hz above the receiver reference. **The recovered tone shifts down**. A voice contains many components; shifting them all by the same amount changes the relationships that make speech sound natural. This is why moving the dial slightly can transform an unintelligible SSB voice.

On an authorised voice recording with a known dial frequency, set the dial to that frequency and select the sideband named in the recording notes (USB or LSB). Move the VFO one small step, listen, return to the reference, then step the other way. Keep the filter and volume fixed. Record the offset at which the voice sounded most natural **and** the nominal reference. Without independent identification, choosing the most natural pitch does not establish a transmitter frequency to laboratory accuracy.

CW reception takes advantage of the same difference-frequency idea. A keyed RF carrier has no audio pitch of its own. The receiver produces an audible beat. A narrower CW filter rejects nearby noise and signals, but a very narrow filter can make short elements sound less distinct. Use an authorised practice sample to compare comfortable tone pitch and readable timing independently.

> [!NOTE]
> **Tuning error and pitch in SSB** <!-- note-the-musical-effect-of-a-misplaced-reference -->
>
> A receiver-generated reference displaced by 100 Hz shifts recovered SSB audio components by roughly 100 Hz in magnitude, with direction depending on sideband. A 500 Hz tone and a 1,000 Hz tone can become 600 and 1,100 Hz. Their original two-to-one ratio is lost, one reason mistuned speech has such an unnatural timbre.

**Key points · 13.3 Hear a tuning error**

- In SSB a small frequency offset shifts the recovered audio pitch.
- Return to the same reference carrier after each adjustment.

## 13.4 Decide where an unwanted signal entered

**Section summary.** Follow the unwanted energy through the receiver before choosing a remedy.

| What changes the symptom? | Region to investigate | Next observation |
| --- | --- | --- |
| Moving an AM filter edge removes the second voice | Signals overlap near an edge of the selected channel | Note which side needed rejection and try the cleaner sideband. |
| Reducing RF gain removes many unrelated copies across the capture | One or more analogue stages may be overloaded | Hold the dial and gain steady. If you suspect a strong local MW or FM broadcaster, switch its matching receiver notch on and off and compare the unwanted copies. |
| Moving only audio volume changes annoyance but leaves distortion | The problem already exists before the volume control | Inspect the demodulator, tuning, RF gain and source. |
| Pausing a browser stream removes a delayed second voice | Desktop audio routing | Replay the receiver alone before experimenting with RF settings. |
| Display zoom makes peaks look farther apart but their frequencies agree | Display scale | Inspect sample rate, FFT length and window before claiming improved resolution. |

For a strong interferer well outside your tuned channel, the RSP1B’s relevant front-end notch may help because it acts before later stages. A software notch applied to an already distorted stream can erase a visible line without undoing the intermodulation it caused upstream. Test notches one at a time, log the wanted signal and restore the baseline. [RSP1B hardware specifications](https://sdrplay.com/product/rsp1b/)

> [!NOTE]
> **A downstream filter cannot undo earlier mixing**
>
> If two strong signals have already produced an unwanted mixing product inside an overloaded stage, that product can sit directly inside the desired channel. Narrowing a later filter may leave it untouched. A change made before the overloaded stage can affect the product and the wanted signal differently, providing a more revealing comparison.

**Key points · 13.4 Decide where an unwanted signal entered**

- An RF overload product generated upstream survives a narrower audio filter.
- Check whether a line follows the hardware centre or a fixed RF channel.

## 13.5 Recognise the limit of an analogue listening mode

**Section summary.** A wide digital broadcast can look active while producing no intelligible AM audio.

Digital Radio Mondiale transports coded programme and service information across a structured radio signal. Heard through an AM envelope detector, it can sound like steady noise. Select a schedule explicitly marked DRM and compare its documented time and frequency with a conventional AM transmission. A bright, fairly flat block on a waterfall alone cannot identify the multiplex.

Separate three tasks: seeing energy at the right RF frequency, acquiring a digital signal with a compatible decoder, and successfully recovering the selected audio service. Losing audio in a digital receiver can occur abruptly as the channel deteriorates. A visible digital-looking signal can remain on screen below the threshold needed for sustained audio decoding. Use the DRM Consortium’s handbook for transmission modes and service structure, and verify receiver-software compatibility independently. [DRM Consortium handbook](https://www.drm.org/about-drm/drm-handbook/)

> [!NOTE]
> **DRM service identification and audio decoding** <!-- note-a-digital-broadcast-can-announce-itself-in-layers -->
>
> A receiver may find a digital signal’s structure or service label before it delivers continuous programme audio. These are separate outcomes, each needing enough useful data. Note which indicator appeared and for how long. A service label is a meaningful reception observation even during an interval when the speaker remains quiet.

**Key points · 13.5 Recognise the limit of an analogue listening mode**

- Verify the scheduled transmission mode and the complete channel capture.
- A decoder must first acquire the digital signal before audio quality has meaning.

## 13.6 Preserve a useful comparison

**Section summary.** Record enough settings to repeat a sideband comparison on the same signal.

Start a short permitted IQ recording before making the difficult filter choice. Note the centre frequency and sample rate so the wanted channel and its neighbour are both inside the recorded span. On replay, select a short sentence, write the approximate timestamp and compare three settings on those same words: ordinary AM at the starting width, narrower AM, then AM with only the edge facing the interfering station moved inward if your receiver supports asymmetric filtering.

Report the setting, the actual filter edges if available and one audible consequence. “Upper edge reduced until the second voice receded, but the final consonant disappeared” gives a later listener a testable trade-off. “Best filter 4 kHz” leaves out the programme, the neighbour and the reason for choosing it. [Recording and replay](06-logging.md)

> [!NOTE]
> **Replaying the same passage to compare filters** <!-- note-the-best-comparison-starts-at-the-same-syllable -->
>
> Bookmark an elapsed time in the source IQ and start both listening passes a few seconds earlier. That lead-in lets gain or detector behaviour settle before the target passage. Record the source offset with the filter settings so a second listener can audition the same consonant or interfering whistle.

**Key points · 13.6 Preserve a useful comparison**

- Save RF centre, dial frequency, detector and passband edges.
- Use the same excerpt when comparing filters offline.

**Chapter key points**

- Record whether a bandwidth figure describes the complete filter or one side of the carrier.
- Return the VFO to its reference after a tuning-error experiment.
