# Plan a path across the ionosphere

**Start here.** Before tuning, [read the time, target area and frequency together](#section-1), then [pick two bands for the same path](#section-2). If yesterday’s slot was silent, [use the log to choose what to try tonight](#section-6).

Record the receiving location and UTC interval, then use the broadcaster’s schedule to select a frequency and identify the target region. In the log, put the planned transmission alongside the signal level, interference and programme identification observed at your site.

## 12.1 Read past the frequency column

**Section summary.** Read a schedule as a transmission plan with dates, routes and exceptions.

A shortwave programme may originate in one country, travel over a contribution link and be transmitted from another. The receiving path starts at the **transmitter site**. The station name describes the programme service. The target describes the intended audience. These three places can be thousands of kilometres apart.

| Schedule field | What to copy | Common trap |
| --- | --- | --- |
| Season and effective dates | First and last date or season identifier | An archived page can rank highly in a web search. |
| Days and UTC interval | Both weekday and interval, including midnight crossings | A local Saturday can still be Friday UTC. |
| Frequency and emission | kHz plus analogue AM or DRM where specified | A digital multiplex sounds noise-like in AM. |
| Transmitter and target | Site if documented, target region separately | A programme language gives little evidence about transmitter location. |
| Parallel frequency or reserve | Mark whether simultaneous or used only after a fault | A backup listed beside the main frequency need not carry a regular signal. |

Use the broadcaster’s own current timetable and cross-check coordination data where available. HFCC’s published schedules describe planned frequency use. Their absence or presence alone does not establish what went on air. Record the date you consulted the source. [HFCC public schedule data](https://new.hfcc.org/data/guidepost.phtml)

> [!NOTE]
> **The transmitter’s intended coverage area** <!-- note-a-target-area-belongs-to-the-transmitter-plan -->
>
> A schedule can list a service in your language whose antenna is directed towards a different region. The programme may still be audible via another propagation path. Keep the target area in your notes alongside your receiving location. A missed slot outside its intended area is weak evidence of a transmitter outage.

**Key points · 12.1 Read past the frequency column**

- Check the schedule season and UTC weekday.
- A frequency registered for a target area may be weak elsewhere.

## 12.2 Predict two plausible bands

**Section summary.** Use illumination along the route and the available schedule to choose two candidate bands.

At HF, ionospheric electron density, path angle and frequency all matter. A wave travelling obliquely can return to Earth on a path that a vertically travelling wave at the same frequency would penetrate. This is why a local vertical sounding and a long-distance path forecast answer different questions. The maximum usable frequency refers to a particular path and conditions. There is no single MUF for the whole planet.

At the lower end, absorption and the noise at the receiving site can make a returned signal useless for speech. At the upper end, the ionosphere may no longer return sufficient energy along the path. Between these limits lies a range that varies over the day. Broadcasters often choose different frequencies for different UTC windows to follow that range. A high band remaining open after your sunset is quite plausible when much of the path is still sunlit. [Introduction to HF radio propagation, Australian Space Weather Services](https://www.sws.bom.gov.au/Category/Educational/Other%20Topics/Radio%20Communication/Intro%20to%20HF%20Radio.pdf)

Take a sheet of paper and sketch transmitter, receiver and a rough midpoint. Note whether it is daylight, twilight or dark at each during the proposed slot. Choose a lower and higher *scheduled* channel if offered. Write down which you expect to be clearer and why. Keep the prediction even if the opposite happens.

### A one-hop HF path through the ionosphere

**Section summary.** Trace one idealised hop and consider what happens to a lower or higher frequency on that route.

![A schematic HF ray curves through an ionised region and returns to Earth some distance from the transmitter.](../docs/assets/12-paths.svg)

**Figure reading.** Trace the curve from the transmitter to its return to Earth. The third dot, at the midpoint on the ground, marks a listener beneath the ray. The sketch illustrates how one skywave path can skip over a nearer listener.

At the midpoint between the two sites, the illustrated ray passes overhead. The midpoint can receive a weaker signal than the farther endpoint even though it is nearer the transmitter. Other launch angles, additional hops and ground-wave reception can change that outcome. The curve represents gradual refraction through a varying medium. Its height and distance are illustrative. Draw the two endpoints of your own intended path before consulting [NOAA’s D-region absorption map](https://www.spaceweather.gov/products/d-region-absorption-predictions-d-rap). That product addresses losses along a path. Deciding whether the selected band returns to Earth is a separate question.

**Key points · A one-hop HF path through the ionosphere**

- An oblique path samples a different geometry from a vertical sounding.
- A schematic path is a hypothesis until reception supports it.

> [!NOTE]
> **The lower and upper limits come from different losses**
>
> For a given route and time, a low frequency may suffer excessive absorption while a high frequency passes through the ionosphere without returning along that route. A service operating on two bands gives you a way to bracket the usable region. The thresholds depend on path and time. Do not infer either boundary numerically from one station heard and one missed; their powers, beams and interference may differ. [NOAA HF propagation conditions](https://www.spaceweather.gov/phenomena/solar-flares-radio-blackouts)

**Key points · 12.2 Predict two plausible bands**

- Record the predicted better band before tuning.
- Listen close enough in time that changing conditions do not dominate the comparison.

## 12.3 Compare a propagation prediction with logged reception

**Section summary.** A path diary is most valuable when it includes missed predictions.

Suppose a service lists two simultaneous analogue channels to your region. **Check whether the sites, times and languages match**. Fix gain and AM bandwidth and listen A–B–A for 30 seconds per interval. Record both the carrier and whether you could follow a sentence. A strong carrier with a competing co-channel voice may be the worse channel.

| Illustrative sequence | Lower channel | Higher channel | What you can infer |
| --- | --- | --- | --- |
| Early in the slot | Carrier, speech frequently masked | Clear speech | Higher channel works better **here and now**. |
| Mid-slot | Stronger wanted speech, some buzz | Deep periodic fades | The preferred channel can change within a programme. |
| After switching a local lamp off | Buzz vanishes, wanted carrier similar | No obvious change | At least part of the lower-channel disadvantage was local. |

Repeat at the same UTC on another day. Consider programme power, antenna beam, local noise and interference before attributing the entire difference to propagation. If one frequency was transmitted from a different site, you have compared two complete services. You can still select the better programme channel, but cannot isolate a frequency effect.

> [!NOTE]
> **Recording a band prediction before listening** <!-- note-write-tomorrow-s-test-before-tonight-s-result -->
>
> Make a dated prediction such as “the higher frequency will carry recognisable speech for longer after 18:00 UTC”. Define the same listening interval for both bands and allow the outcome “neither heard”. Writing down what would count against the prediction keeps a surprise from disappearing into a much vaguer retrospective explanation.

**Key points · 12.3 Compare a propagation prediction with logged reception**

- Write a reason for the original choice and the observed outcome.
- A non-reception without a second reference gives little evidence about the path.

## 12.4 Read a disturbance report without losing the local evidence

**Section summary.** A disturbance report describes a wider region than a single receiving desk.

NOAA’s D-RAP product gives modelled HF absorption associated with enhanced solar X-rays and energetic protons. Start with the map timestamp and legend. Compare the affected region with your proposed path; a coloured region on the other side of Earth may have little bearing on your listening session. For a polar path, check whether the mapped region of proton-related absorption overlaps the route. [NOAA D-region absorption predictions](https://www.spaceweather.gov/products/d-region-absorption-predictions-d-rap)

If several normally readable public signals fade together, try a broadcast on a different path and check whether the local floor changed. Open the desktop clock and verify UTC. Save a reference to the map valid at the time of the observation. A map viewed two hours later might depict a different event. Write “consistent with absorption along the path” until other explanations have been examined.

> [!NOTE]
> **Solar flares and absorption on sunlit paths** <!-- note-a-flare-reaches-one-side-of-earth-first-in-radio-terms -->
>
> Solar X-rays increase ionisation in the sunlit lower ionosphere and can sharply increase HF absorption there. Note how much of the relevant route was in daylight when reception changed. A second listener on a different route can experience a very different loss during the same event. [NOAA on radio blackouts](https://www.spaceweather.gov/phenomena/solar-flares-radio-blackouts)

**Key points · 12.4 Read a disturbance report without losing the local evidence**

- Compare the event time with your observation and the path geometry.
- Test a local noise explanation before attributing a fade to space weather.

## 12.5 Disentangle a delayed second voice

**Section summary.** A delayed voice can arise in propagation, rebroadcasting or the receiver’s own audio path.

A second copy of the same words can come from a relay, a second receiver running through the speakers, a browser stream or propagation over different paths. First close the browser player and mute other desktop sources. Stop acquisition briefly: if the voice continues, the sound has another route. Restart the RSP1B and check the programme returns.

If two voices persist only on-air, note whether they speak identical words at a *consistent delay*. Inspect whether two carriers are resolvable. Narrow a filter edge and observe which voice changes. A shared channel can carry unrelated programmes; matching language alone is weak evidence. Slow fading or a changing tonal quality may reflect multipath without an audibly distinct second programme.

> [!NOTE]
> **How far could an echo travel?**
>
> An extra 3,000 km of path takes roughly 10 ms at the speed of light. A second voice a whole second behind would require about 300,000 km of extra free-space travel. That order-of-magnitude check makes programme distribution or a delayed relay worth investigating before explaining a long, distinct echo solely by terrestrial skywave.

**Key points · 12.5 Disentangle a delayed second voice**

- Compare whether the delay follows a recording or only a live output.
- Preserve the delay estimate and any competing explanation.

## 12.6 Check a missed transmission and select a second slot

**Section summary.** Plan the next session from the part of today’s observation that was least certain.

A blank band can still narrow the possibilities. If the receiver opens, the floor responds to loop rotation, and a regional public service is readable, a distant target’s absence is a path or scheduling question worth revisiting. If the whole span changes when the controller’s output cable moves, fix the hardware first. If all activity is concentrated on the wrong side of the dial by a factor of 1000, check the frequency units before looking up solar conditions.

Close the log with the next discriminating observation: another UTC slot on the same band, a parallel frequency at the same UTC, or a known reference signal on a different path. Each changes one major variable. Three intentional comparisons tell you more than an hour spent spinning the dial at random.

> [!NOTE]
> **A missed slot can narrow the next search**
>
> Return to the same UTC on a different day but add a second scheduled frequency carrying the programme. If the parallel is identifiable, the programme was available on at least one route. This is a more informative next observation than spending twice as long on the original empty channel.

**Key points · 12.6 Check a missed transmission and select a second slot**

- Recheck the broadcaster’s current notice before returning.
- Choose a second frequency or time that distinguishes two explanations.

**Chapter key points**

- Use the transmitter site and UTC slot when sketching daylight along a path.
- Separate a useful listening prediction from a claim about the cause of a fade.
