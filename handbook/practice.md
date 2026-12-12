# Tune a practice broadcast

**Chapter route.** A fictional station called Alder Beacon Radio gives its name and a reference word. This original recording was made with speech synthesis and amplitude modulation. Every sound comes from a file. You can complete the session with your laptop speakers before connecting the receiver.

## Tune the file by ear

**Section summary.** The stereo WAV holds a piece of radio spectrum. The left channel is I and the right is Q. The separate mono WAV holds the sound an AM detector recovers from that same file.

PRACTICE-RECEIVER

1. Use the practice receiver on this page or download the [stereo IQ recording](../docs/assets/alder-beacon-iq.wav) for SDR++. The file contains **48,000 complex samples per second**, signed 16-bit PCM, I first. Assign **7367 kHz** as the centre of the recorded band.
2. In the practice receiver start at **7367 kHz** with the volume low and select **Play tuned audio**. The carrier is 8 kHz above centre, outside the 6 kHz AM filter at this setting. Move the dial to **7375 kHz** and play again. In SDR++, select **File** as the source, open the IQ WAV with Float32 mode off, start playback, choose AM and set about 6 kHz total width. If your file source uses zero as its origin, tune **+8000 Hz** on its relative scale. [SDR++ file setup on Debian](24-iqdesk.md#section-5)
3. Listen for the rising three-note opening, the station name and one ordinary word identified as the reference word. Write what you hear. Compare it with the [recovered mono audio](../docs/assets/alder-beacon-audio.wav). Speech in the mono file with silence in IQ playback points to the file source, tuning offset or detector. A carrier on the opposite side of zero warrants a check of channel order.
4. Keep the IQ and audio downloads together. The installed handbook also caches both assets for offline use. On paper, enter **kingbonj.github.io/shortwave-intelligence-handbook/practice.html** in the browser. The [five listening-atlas clips](03-operation.md#section-10) let you practise recognising a fade or an interfering tone next.

> [!NOTE]
> **A WAV file can contain a radio dial**
>
> An audio player treats the two IQ channels as left and right loudspeaker signals. An SDR treats them as coordinates of one rotating voltage. Here the rotation places the carrier at +8 kHz and the changing radius carries the voice. An AM detector follows that radius. The recovered mono file is convenient for checking the words, while the stereo file preserves the chance to tune past them.

**Key points · File replay**

- The centre and the tuned frequency differ by 8 kHz.
- The same spoken identification should survive the browser and desktop replay routes.

## Compare your log

**Section summary.** Keep the evidence you heard separate from the coordinates assigned to the file. Use this example after listening.

| Field | Completed practice entry |
| --- | --- |
| Source and time | Synthetic IQ replay. Use the UTC time you actually played the file. |
| Dial and detector | 7375 kHz nominal, AM, 6 kHz total width. File centre 7367 kHz. |
| Programme and evidence | Alder Beacon Radio. Three rising notes precede the spoken name. The reference word is **lantern**. The name is repeated at sign-off. |
| Confidence | Programme confirmed within the exercise by the announcement. Transmitter site unknown or inapplicable. There was no over-the-air transmission. |

To keep your own entry, open the [operator log with the practice dial filled in](operator-log.html?frequency=7375&mode=AM&station=Alder%20Beacon%20Radio). Mark it as synthetic replay in your notes so a later search can distinguish it from a reception.

> [!NOTE]
> **Two clocks in one notebook**
>
> A file offset tells another listener where the words occur. The UTC time on your computer tells you when you replayed them. Neither supplies an original transmission time for a synthetic station. This distinction also matters when an archive preserves an announcement but has lost the recording date.

**Key points · Evidence**

- Quote a heard detail before assigning confidence.
- Record the file as the source of this identification.
