# Set up the RSP1B audio path on Debian

**Chapter route.** Make a working tune in SDRconnect, then record and replay a short file before routing audio between applications. A known decoder sample makes the final live test easier to interpret.

Start here for a first broadcast, a recording or an audio decoder. For another receiver application, a DRM broadcast, a SigMF archive or a programmable receiver, continue to the [IQ setup lab](24-iqdesk.md). On **Debian sid**, start with the [unstable package and maintainer build guide](25-sid.md). The stable package examples use Debian 13 (trixie). Run desktop applications as your ordinary user. Use a terminal on the machine with the receiver attached. These are documented setup procedures; the hardware-dependent checks below are for you to perform at the station.

| Goal | Install or use | Handoff | Success looks like |
| --- | --- | --- | --- |
| First analogue broadcast | SDRconnect and a working desktop audio output | RSP1B USB → SDRconnect → headphones | Speech, a moving waterfall and a repeatable tuning change |
| Edit or replay speech | Audacity or VLC | Demodulated WAV, or desktop audio monitor | Same phrase at the same elapsed time |
| Decode amateur digital signals | fldigi or WSJT-X | Upper-sideband audio → virtual output → decoder input | Recognisable text or a complete timed decode |
| Inspect samples or decode DRM | GNU Radio, SigMF, Dream, alternative SDR frontends | Complex samples retaining I and Q | Two test carriers on the expected side of centre |
| Keep a log | Browser, optionally Calc | Reception details → local entry → CSV | Reopened entry preserves UTC and frequency |

## Install SDRconnect and prove the first signal

**Section summary.** Install the vendor receiver first, then test hardware selection, acquisition and a scheduled AM signal.

1. Run `cat /etc/os-release`, `dpkg --print-architecture` and `uname -r`. The reference paths are 64-bit amd64 or arm64. Play a local sound through the intended headphones. Leave the RSP1B disconnected while installing. SDRplay lists Ubuntu LTS as its tested Linux platform. Check its [current requirements, installer and release notes](https://sdrplay.com/sdrconnect/).
2. Run the following in one terminal. The last command opens the downloaded installer for inspection. Press **q** to leave the viewer.

```sh
sudo apt update
sudo apt install curl ca-certificates usbutils less
install_dir=$(mktemp -d)
cd "$install_dir" || exit
curl -fL --show-error -o install.sh https://www.sdrplay.com/software/install.sh
less install.sh
```

3. Run `bash install.sh` in that directory and follow its installation prompts. If a dependency fails, save its exact name and inspect `apt-cache policy PACKAGE`. The [Debian installer walkthrough](02-linux.md#section-2) explains the vendor’s distribution checks. Keep logs of the actual build and architecture.
4. Run `lsusb`, attach the RSP1B by USB, and run it again. Open SDRconnect, choose the local RSP1B, start acquisition and verify bias-T **off**. Stop, disconnect USB power and attach the charged GA800 with its own controller. Reconnect and start acquisition as in the [wiring walkthrough](00-first.md#section-3).
5. Choose a currently scheduled analogue broadcaster. For the published winter 2026 evening western-Europe example, select **7375 kHz**, AM, roughly **6 kHz total bandwidth**, squelch off, during its listed UTC window. Confirm your computer’s UTC with `date -u`. Tune a few kHz off and return. Listen for speech or music to clear as the filter returns to the carrier. [Current listening slots](21-timetable.md)

**First failure to investigate:** no new USB entry means check the USB data path. A new entry and stationary waterfall means check device selection, permissions or another process holding the RSP. Fresh waterfall and silence means check mute, squelch and the selected desktop output. Hiss with no carrier warrants another scheduled frequency.

> [!NOTE]
> **A live waterfall and a silent application**
>
> The SDR can continue to deliver IQ even when the desktop routes its audio to an unplugged output. Use the application’s mute control and watch the playback stream in the mixer as you toggle it. Seeing that stream respond connects a specific receiver instance to a named audio destination, an important check on a machine with several outputs.

**Key points · Install SDRconnect and prove the first signal**

- Match the binary to the host CPU and check desktop sound separately.
- A moving waterfall and a recognisable programme establish different milestones.

## Make two reference recordings in SDRconnect

**Section summary.** Capture the same station at two points in the signal chain.

1. Create a directory with `mkdir -p ~/shortwave-lab/recordings`. Select it as the recording destination, or note the directory actually shown by the recorder. Set the station, mode and filter first. Write down UTC and hardware centre as well as tuned frequency.
2. With speech audible, select **audio** recording for the active receiver. Choose uncompressed WAV for the following file exercises. Start recording, wait about 15 seconds, stop the recorder and let it finish writing. Name or copy this file as `~/shortwave-lab/recordings/programme.wav`. Open it in VLC. You should hear the phrase you heard live.
3. Repeat with **IQ** recording, using a span wide enough to include the station and an adjacent visible carrier. Note the **sample rate, hardware centre and format**. After stopping, select the recording as an IQ playback device in SDRconnect. Start playback, tune away within the saved span and return. A changing selected channel over the same repeatable segment demonstrates retunable samples.
4. Compare file growth with `ls -lht ~/shortwave-lab/recordings`. Audio and IQ may both be labelled WAV. Keep their filenames and notes distinct. Use SDRconnect itself to establish that a vendor IQ recording replays before attempting any format conversion. [SDRplay recording demonstration, starting at 8:54](https://www.youtube.com/watch?v=kHOVAJi1JBs&t=534s)

> [!NOTE]
> **Why save two recordings of one phrase?**
>
> Preserve a phrase in demodulated audio and also in IQ, then compare what you can change during replay. Both can reproduce the words. Only the IQ recording gives a suitable receiver the opportunity to adjust the channel filter before detecting them again. The common phrase provides a time landmark across the two files.

**Key points · Make two reference recordings in SDRconnect**

- Audio preserves what was heard at that tuning.
- IQ can be reprocessed later if its rate, format and centre are known.

## Route live audio through PipeWire, WirePlumber and pavucontrol

**Section summary.** Make a dedicated virtual audio destination so the decoder hears the receiver rather than the entire desktop.

This makes a private desktop cable called **RadioFeed**. The receiver plays into it. A decoder records from its **monitor**. An isolated output keeps desktop alerts and microphone audio out of the decode. Keep decoder playback on the normal speakers.

1. Install the control tools with `sudo apt install pulseaudio-utils pavucontrol`. Run `pactl info` and `wpctl status`. On a working PipeWire desktop the former identifies the Pulse-compatible server and the latter lists devices and streams. An existing PulseAudio desktop can use the same virtual-output steps without WirePlumber. On a new Debian desktop where you have chosen PipeWire, install `sudo apt install pipewire-audio wireplumber`, review APT’s proposed sound-server changes, log out and back in, and rerun both checks. [Debian PipeWire setup](https://wiki.debian.org/PipeWire) · [WirePlumber controls](https://pipewire.pages.freedesktop.org/wireplumber/man/wpctl.html)
2. Create the virtual output in a terminal. Keep this shell open. The module number lets you remove exactly this temporary connection.

```sh
radio_module=$(pactl load-module module-null-sink sink_name=RadioFeed rate=48000 sink_properties=device.description=RadioFeed)
pactl list short sinks
pactl list short sources
```

3. Look for **RadioFeed** among sinks and **RadioFeed.monitor** among sources. Start SDRconnect playing, open `pavucontrol`, find the receiver’s stream under **Playback** and move that stream to **RadioFeed**. The speakers can now go quiet. Under **Input Devices**, show monitors or all devices if necessary. The monitor meter should move with the programme.
4. Start the decoder or recorder so that it has an open capture stream. In **Recording**, move that application to **Monitor of RadioFeed**. If it presents its own list, select the Pulse/PipeWire input for that monitor. Mute the **receiver stream** briefly, then unmute. A matching change on the decoder meter verifies the route. If clapping into the microphone moves the meter, reselect the source.
5. For an independent file check with SDRconnect playing, run `parecord --device=RadioFeed.monitor --file-format=wav --rate=48000 --channels=1 ~/shortwave-lab/recordings/monitor.wav`. Stop with Ctrl+C after a phrase and play the file through the physical output. Silence here places the fault upstream of the decoder.
6. At the end move SDRconnect playback back to the headphones, then run `pactl unload-module "$radio_module"` in the original terminal. If you closed it, identify the matching RadioFeed module using `pactl list short modules` before unloading its numeric ID. [Pulse-compatible virtual sink](https://docs.pipewire.org/page_pulse_module_null_sink.html)

**Prove separation as well as signal.** While the decoder input meter follows SDRconnect, briefly mute the receiver’s playback stream. The decoder meter should fall with it. Play an unrelated desktop sound on the normal speakers. If that sound appears at the decoder too, inspect the selected monitor and application routing before interpreting a decode. Restore the receiver stream, then repeat with a known test signal. [PipeWire Pulse-compatible null sink](https://docs.pipewire.org/page_pulse_module_null_sink.html)

> [!NOTE]
> **A private sink with an audible consequence**
>
> A null sink accepts a playback stream without driving a physical loudspeaker. Its monitor makes that stream available to a recording application. The sudden loss of speaker sound can therefore be the expected consequence of moving SDRconnect to RadioFeed. Observe the monitor meter and test a short capture to establish where the sound went. [PipeWire null sink](https://docs.pipewire.org/page_pulse_module_null_sink.html)

### Which end of RadioFeed goes in each tab?

**Section summary.** Match each application to the direction in which it moves programme audio.

![Two pavucontrol selections route SDRconnect playback into RadioFeed and fldigi capture from its monitor, with desktop alerts on a separate output.](../docs/assets/decoder-audio-route.svg)

**Figure reading.** Start at Playback while the receiver is playing. Its output feeds the virtual sink named RadioFeed. Move down to Recording while fldigi has its input open. Select Monitor of RadioFeed there. Muting only SDRconnect should drop the decoder meter even while a desktop alert remains audible on the speakers.

**Key points · Which end of RadioFeed goes in each tab?**

- If the receiver row is missing, start audio playback. If the decoder row is missing, open its capture stream.
- A meter that follows your microphone points to the wrong recording source.

**Key points · Route live audio through PipeWire, WirePlumber and pavucontrol**

- Route SDRconnect playback into the chosen sink.
- Select that sink’s monitor on the decoder recording stream and confirm activity.

## Audacity, VLC and Python: prove the saved audio

**Section summary.** Use several readers to check a file’s structure and audible content.

1. Install `sudo apt install audacity vlc python3`. From a desktop terminal run `vlc "$HOME/shortwave-lab/recordings/programme.wav"`. Seek back and listen for the same phrase. A file that fails to open warrants checking its path and whether the recorder has finished writing.
2. Start `audacity`. Choose **File → Open** and the same WAV. Select a short phrase in the waveform, play the selection, zoom in and compare the ends of the phrase with its quiet pauses. For a live test, choose a Pulse-compatible recording device, start recording and assign Audacity to **Monitor of RadioFeed** using the previous section. Stop after 10 seconds. A moving recording cursor alone is insufficient: play the captured phrase back.
3. In the terminal run the block below on an **uncompressed PCM** audio file. The printed duration should agree with the player to the nearest second. A compressed file or unsupported WAV subtype can play in VLC while failing the Python check.

```sh
cd ~/shortwave-lab/recordings || exit
python3 - <<'PY'
import wave
with wave.open("programme.wav", "rb") as f:
    print("channels, bytes per sample, frames/s:", f.getparams()[:3])
    print("seconds:", round(f.getnframes() / f.getframerate(), 2))
PY
```

4. For an exact comparison without propagation or hardware, follow the [known-gap Python recipe](19-waveform.md#section-1). Its two-second mono file contains a deliberate quarter-second silence. Open it in Audacity and measure the interval with the selection tool, then compare it with the chapter’s sample count. [Audacity import guide](https://manual.audacityteam.org/man/importing_audio.html) · [Python wave documentation](https://docs.python.org/3/library/wave.html)

> [!NOTE]
> **One phrase can test three tools**
>
> Choose a clip containing a short distinctive word near the end. In the player, note the elapsed time. In the editor, locate the waveform at the same point. In Python, compare the file duration calculated from frames and rate. Agreement joins a listening observation, a visual position and a numerical check on one unchanged file.

**Key points · Audacity, VLC and Python: prove the saved audio**

- Verify duration against the known recording interval.
- Confirm speech or a recognisable tone as well as a moving playback cursor.

## fldigi: decode a known RTTY message, then switch to RF

**Section summary.** Decode an artificial known message before trusting live RTTY settings.

1. Install `sudo apt install fldigi pulseaudio-utils pavucontrol`. Start `fldigi` as your user, complete its first-run wizard for receive-only use, and choose a PulseAudio-compatible capture path in the sound-card settings. Leave rig control and PTT unused.
2. Select RTTY **45.45 baud**, **170 Hz shift**, five-bit Baudot. Save the handbook’s [generated RTTY test audio](../docs/assets/test-rtty-audio.wav) to Downloads. This is a mono audio file with a 2125 Hz mark and 1955 Hz space. It contains six repetitions of **TEST**.
3. Create RadioFeed as above. Start fldigi receiving and select **Monitor of RadioFeed** for it. From a terminal run `paplay --device=RadioFeed "$HOME/Downloads/test-rtty-audio.wav"` (adjust the path if your browser saved it elsewhere). Click the pair of traces in fldigi’s waterfall so the two tuning markers straddle both tones, centred around **2040 Hz**. Replay the file to give the decoder a fresh start. Read **TEST** repeatedly. If the traces line up but only gibberish appears, check baud, shift and the reverse setting; change one at a time.
4. For live reception, stop the test player. Choose a public amateur RTTY transmission, use USB on SDRconnect, route its playback to RadioFeed, and line up fldigi’s two markers on the received tones. The test file proves the decoder path even on an empty band. A live two-tone signal alone cannot establish that the transmission uses this RTTY format. [fldigi project and operating guides](https://w1hkj.org/)

> [!NOTE]
> **Two tones are only the start of a teleprinter message**
>
> In the supplied RTTY exercise, mark and space are 170 Hz apart. At 45.45 baud a symbol takes about 22 ms. Seeing two tones with the correct spacing checks one part of the setup. Recovering the expected text also exercises symbol timing and character interpretation, which is why the known message makes a better check than a busy waterfall. [fldigi documentation](https://www.w1hkj.org/)

**Key points · fldigi: decode a known RTTY message, then switch to RF**

- Match the fixture’s speed, shift and polarity.
- Move to receiver audio only after the expected text appears.

## WSJT-X: compare a sample FT8 decode with the live 15-second cycle

**Section summary.** A reference FT8 file separates decoder configuration from live timing and propagation.

1. Install `sudo apt install wsjtx wsjtx-data`. Start `wsjtx`. Choose **FT8**. Under **Help → Download samples**, download an FT8 sample. Open it via **File → Open**. Watch **Band Activity** for decoded rows. This establishes that the decoder can recover a known file. [WSJT-X basic operating tutorial](https://wsjt.sourceforge.io/wsjtx-main_en.html)
2. For live input use **Settings → Radio** with rig **None** for manual tuning, keep **Enable Tx** off and choose a Pulse-compatible input under **Audio**. Leave the decoder’s playback output on the physical device. Start **Monitor** and use pavucontrol to connect its recording stream to **Monitor of RadioFeed**.
3. As a worked example use the 20 m FT8 entry in the programme’s frequency list, conventionally **14.074 MHz USB**. Manually set SDRconnect to the same dial frequency and a passband covering approximately 0.2–3 kHz of audio. Route its playback to RadioFeed. Verify UTC and synchronisation with `timedatectl status`. Watch several complete 15-second periods.
4. Expect bursts of parallel traces and, when a signal decodes, time-stamped rows with audio offsets. The software frequency selector alone cannot move a manually controlled receiver. If the known file decodes but live audio does not, check the receiver dial, USB mode, clock, recording source and whether the received band is active. Reduce receiver audio level if the meter is pinned.

> [!NOTE]
> **Why a sample can decode while live FT8 stays blank**
>
> A known file already contains a complete transmission at a defined point in the recording. On air, the computer must also capture the appropriate 15-second interval and receive the audio in its passband. A successful file decode therefore narrows the remaining investigation to the live path, clock and signal conditions. [WSJT-X and user guide](https://wsjt.sourceforge.io/wsjtx.html)

**Key points · WSJT-X: compare a sample FT8 decode with the live 15-second cycle**

- Confirm a sample decode before routing live USB audio.
- Compare the host UTC clock with the mode’s 15-second cycle.

## Browser log, spreadsheet and maintenance utilities

**Section summary.** Check the path from a log entry to an exported file before the log grows large.

1. To use the local operator log on Debian, install either `sudo apt install firefox-esr` or `sudo apt install chromium`, then [open the operator log](operator-log.html). Enter UTC, frequency, mode and a phrase from your recording, save, reload and check that the entry persists in the same browser profile. This is a **metadata handoff**; the browser does not open the USB receiver.
2. Install `sudo apt install libreoffice-calc`. Export the log to CSV, open it in Calc and use the import preview to select comma as separator and double quote as text delimiter. Set the UTC column to text if you want to retain its exact spelling. Check that a note containing a comma stays in one cell and that the logged frequency matches the receiver dial.
3. Most shell tools are present already. If the documented diagnostics are missing, install packages for the specific command: `usbutils` for `lsusb`, `coreutils` for `date`, `df`, `stat` and `sha256sum`, and `diffutils` for `diff`. APT and dpkg are Debian system components. On a systemd installation `journalctl -k -b --utc` reads kernel events and `timedatectl status` shows clock state. These utilities consume system records or files. Check their output against one timed USB reconnect or the size of a completed recording. [Complete command index](22-software.md#section-5)
4. **Maintainers only:** install `sudo apt install git python3-venv`. Clone the [handbook repository](https://github.com/kingbonj/shortwave-intelligence-handbook), enter it, then run `python3 -m venv .venv`, `. .venv/bin/activate`, `python -m pip install -r requirements.txt`, `python scripts/build.py` and `python -m http.server 8000 --directory docs`. Open `http://localhost:8000/` and follow a chapter link. This checks the Mistune build and local preview. These tools take Markdown and site assets as input; they have no radio or audio configuration.

> [!NOTE]
> **A spreadsheet can quietly rewrite your evidence**
>
> A UTC time or an identifier beginning with zero may be reinterpreted during import. For a trial export, include an entry such as 00:05 and a group recorded as 00123. Reopen the file using explicit text columns where needed and verify both strings. Losing a leading zero can change a radio observation rather than merely its appearance.

**Key points · Browser log, spreadsheet and maintenance utilities**

- Reopen an export and inspect UTC, frequency and quoting.
- Keep a separate backup of logs that matter.

**Chapter key points**

- Verify the recording source by muting that stream and checking the meter.
- Save the recorder’s rate and channel count with the test result.
