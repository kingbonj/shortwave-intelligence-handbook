# Tune a practice broadcast

**Start here.** Leave the receiver unplugged and [tune the practice file by ear](#section-1). Listen for the station name and reference word, then [compare your notes with the worked log](#section-2). Alder Beacon Radio is a fictional broadcast made with synthesised speech.

## Tune the file by ear

**Section summary.** The stereo WAV holds a piece of radio spectrum. The left channel is I and the right is Q. The separate mono WAV holds the sound an AM detector recovers from that same file.

PRACTICE-RECEIVER

1. Use the practice receiver on this page or download the [stereo IQ recording](../docs/assets/alder-beacon-iq.wav) for SDR++. The file contains **48,000 complex samples per second**, signed 16-bit PCM, I first. Assign **7367 kHz** as the centre of the recorded band.
2. In the practice receiver start at **7367 kHz** with the volume low and select **Play tuned audio**. The carrier is 8 kHz above centre, outside the 6 kHz AM filter at this setting. Move the dial to **7375 kHz** and play again. In SDR++, select **File** as the source, open the IQ WAV with Float32 mode off, start playback, choose AM and set about 6 kHz total width. If your file source uses zero as its origin, tune **+8000 Hz** on its relative scale. [SDR++ file setup on Debian](24-iqdesk.md#section-5)
3. Listen for the rising three-note opening, the station name and one ordinary word identified as the reference word. Write what you hear. Compare it with the [recovered mono audio](../docs/assets/alder-beacon-audio.wav). Speech in the mono file with silence in IQ playback points to the file source, tuning offset or detector. A carrier on the opposite side of zero warrants a check of channel order.
4. Keep the IQ and audio downloads together. The installed handbook also caches both assets for offline use. On paper, enter **kingbonj.github.io/shortwave-intelligence-handbook/practice.html** in the browser. The [five listening-atlas clips](03-operation.md#section-10) let you practise recognising a fade or an interfering tone next.

> [!NOTE]
> **Tuning an AM carrier in a stereo IQ file** <!-- note-a-wav-file-can-contain-a-radio-dial -->
>
> An audio player treats the two IQ channels as left and right loudspeaker signals. An SDR treats them as coordinates of one rotating voltage. Here the rotation places the carrier at +8 kHz and the changing radius carries the voice. An AM detector follows that radius. The recovered mono file is convenient for checking the words, while the stereo file preserves the chance to tune past them.

**Key points · File replay**

- The centre and the tuned frequency differ by 8 kHz.
- The same spoken identification should survive the browser and desktop replay routes.

## Compare your log

**Section summary.** Compare the name and reference word you heard with the log below. The dial reading comes from the file’s assigned centre frequency.

| Field | Completed practice entry |
| --- | --- |
| Source and time | Synthetic IQ replay. Use the UTC time you actually played the file. |
| Dial and detector | 7375 kHz nominal, AM, 6 kHz total width. File centre 7367 kHz. |
| Programme and evidence | Alder Beacon Radio. Three rising notes precede the spoken name. The reference word is **lantern**. The name is repeated at sign-off. |
| Confidence | Programme confirmed within the exercise by the announcement. Transmitter site unknown or inapplicable. There was no over-the-air transmission. |

Record 7375 kHz and AM on your log sheet, or [open a browser log entry for Alder Beacon Radio](operator-log.html?frequency=7375&mode=AM&station=Alder%20Beacon%20Radio). Mark the source as synthetic replay so you can distinguish it from an on-air reception.

> [!NOTE]
> **File position and UTC playback time** <!-- note-two-clocks-in-one-notebook -->
>
> A file offset tells another listener where the words occur. The UTC time on your computer tells you when you replayed them. Neither supplies an original transmission time for a synthetic station. This distinction also matters when an archive preserves an announcement but has lost the recording date.

**Key points · Evidence**

- Quote a heard detail before assigning confidence.
- Record the file as the source of this identification.

## Recordings used in the exercises

**Section summary.** Open **kingbonj.github.io/shortwave-intelligence-handbook/practice.html** for the recordings below. Match the file to the input your software expects.

| Exercise | File or player | First check |
| --- | --- | --- |
| Tune the practice AM broadcast | [Alder Beacon stereo IQ](../docs/assets/alder-beacon-iq.wav) · [Recovered mono audio](../docs/assets/alder-beacon-audio.wav) | Tune the IQ file 8 kHz above its centre. Compare the spoken name with the mono file. |
| Recognise fading, interference and mistuning | [Listening atlas, clips A–E](03-operation.md#section-10) · [Clip C, interfering whistle](../docs/assets/listen-neighbour.wav) | Play A for the reference tune. In C, listen during a rest for the whistle that continues. |
| Resolve two carriers | [Two-carrier stereo IQ](../docs/assets/two-carriers-iq.wav) | Open as I/Q at 48,000 pairs/s. The two peaks are at +1000 and +1040 Hz relative to the file centre. |
| Set up fldigi for RTTY | [RTTY test audio](../docs/assets/test-rtty-audio.wav) | Feed this mono file to fldigi at 45.45 baud and 170 Hz shift. Look for the word TEST. |

> [!NOTE]
> **Why the IQ file sounds different in a music player**
>
> In the two-carrier file, left and right are the I and Q components of the same signal. A spectrum analyser combines them in that order to tell which side of centre each tone occupies. In the RTTY file the tones are already audio. A decoder can recover the letters directly from that single channel. The WAV extension alone tells you which container holds the samples. The channel description tells you how to use them.

**Key points · Practice files**

- Use stereo I/Q input when you need to tune or measure a recorded band.
- Use the mono audio files for a listening comparison or an audio decoder.
