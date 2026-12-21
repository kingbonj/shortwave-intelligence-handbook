# Set up the RSP1B IQ path on Debian

**Start here.** To open the RSP1B in Gqrx, [check the SDRplay runtime and Soapy bridge](#section-1), then [tune a familiar AM station](#section-2). To practise without the receiver, [open an IQ recording in SDR++](#section-5).

On **Debian sid**, start with the [unstable package and maintainer build guide](25-sid.md). Use this chapter when an application needs complex samples from the RSP1B. Begin with a short **file-only** test wherever possible. A known file lets you separate a decoder or display problem from receiver permissions and propagation. The [audio lab](23-audiodesk.md) covers the mandatory SDRconnect setup and programmes that need demodulated audio.

Save the [two-carrier IQ WAV](../docs/assets/two-carriers-iq.wav) to Downloads. It is one second, 48,000 IQ pairs/s, signed 16-bit PCM, **left = I, right = Q**. Its two signals are at **+1000 and +1040 Hz** relative to the centre. There is no absolute RF frequency in this file. Loop the recording and zoom the spectrum or use the [printed Python frequency measurement](09-lab.md#section-12) to resolve both peaks. The example is generated mathematically and can be reproduced from that chapter.

## Install the SDRplay runtime and SoapySDRPlay3 bridge

**Section summary.** Work up from the vendor runtime to Soapy discovery and then to a real receiver probe.

1. Use the ordinary [SDRconnect first-signal check](23-audiodesk.md#section-1) first. Note the release and serial locally. Close SDRconnect and any headless receiver process before another frontend opens the same device. With a new frontend, **verify bias-T off** before attaching the battery-powered GA800.
2. Check whether your application already has its required driver. For the Soapy route below, use SDRplay hardware API **3.15 or later compatible v3**. Obtain the Linux installer for your architecture from the [vendor hardware API page](https://sdrplay.com/hardware-api/). Copy the downloaded Linux `.run` file into an otherwise empty working directory and open a terminal there. Run `ls -lh` to identify the file. Type `chmod u+x ./`, complete its filename with Tab, and press Enter. Then type `./`, complete the same filename and execute it. Follow the licence, library and service installation prompts. Use the installation’s normal library paths. This separate runtime is for the third-party stack.
3. Check `ldconfig -p | grep sdrplay_api` (use `/sbin/ldconfig` if necessary). Inspect `systemctl list-units --all | grep -i sdrplay` on a systemd host. If the installer provided a service but it is stopped, use `systemctl status UNIT` and `sudo systemctl start UNIT` with its actual unit name. A library listing establishes only that the loader can find it. The device probe below is the next check.
4. Install the Debian build tools. Build the upstream bridge against the installed system Soapy library. The private prefix keeps this module identifiable. Run in the same terminal:

```sh
sudo apt install git cmake build-essential libsoapysdr-dev soapysdr-tools
mkdir -p ~/shortwave-lab/src
cd ~/shortwave-lab/src || exit
git clone https://github.com/pothosware/SoapySDRPlay3.git
cd SoapySDRPlay3 || exit
git checkout --detach f8cbb81a5215e16da2334bd5215f8d95d50675f1
cmake -S . -B build -DCMAKE_INSTALL_PREFIX="$HOME/shortwave-lab/soapy"
cmake --build build -j2
cmake --install build
```

5. If configuration cannot find the vendor header or shared library, resolve the runtime installation before continuing. Locate the built module and expose its directory to applications started **from this terminal**:

```sh
module=$(find "$HOME/shortwave-lab/soapy" -type f -name '*sdrPlaySupport*.so' -print -quit)
if [ -n "$module" ]; then
  export SOAPY_SDR_PLUGIN_PATH="$(dirname "$module")${SOAPY_SDR_PLUGIN_PATH:+:$SOAPY_SDR_PLUGIN_PATH}"
  SoapySDRUtil --info
  SoapySDRUtil --find="driver=sdrplay"
  SoapySDRUtil --probe="driver=sdrplay"
else
  echo "Module missing; inspect the cmake install output."
fi
```

6. Look for the **sdrplay** factory, your device model or serial and an RX channel with supported rates. If another Soapy installation appears in the search path, compare the ABI and module directory printed by `--info`. If discovery works but opening fails, check which application owns the device. Open an alternative receiver below **only after the probe has exited**. Save the module path to your station notes and repeat the export in a new terminal. [SoapySDRPlay3 source and requirements](https://github.com/pothosware/SoapySDRPlay3) · [SoapySDR project](https://github.com/pothosware/SoapySDR)

> [!NOTE]
> **RSP1B detection at each software interface** <!-- note-discovery-is-a-chain-of-agreements -->
>
> The USB device, vendor runtime, Soapy module and application each provide a different interface. A successful Soapy probe verifies more of this chain than a USB listing, but still leaves the application’s stream settings to test. Save both outputs from the same session so a later failure can be located before or after the bridge.

**If the bridge loads but the receiver will not open.** The v3 runtime includes a background service and a client shared library. Page 40 of the specification requires matching versions. After an upgrade, inspect the library path reported by `ldconfig -p` and the status of the installed service. If an old local library is taking precedence, identify which installation supplied it before changing any paths. Close other device owners, use the vendor installer to restore matching components, then repeat discovery and the device probe. A successful probe lists capabilities. Start a live stream to test sample delivery. [Hardware API installation](https://sdrplay.com/hardware-api/) · [API 3.15 specification](https://sdrplay.com/wp-content/uploads/2026/04/SDRplay_API_Specification_v3.15.pdf)

**Key points · Install the SDRplay runtime and SoapySDRPlay3 bridge**

- Finding the `.so` file confirms installation at that path. Check that `SoapySDRUtil --info` lists the `sdrplay` factory to verify loading.
- A successful probe adds evidence that the hardware opens and reports receive capabilities.

## Gqrx: tune the same AM broadcast through a different frontend

**Section summary.** Use one known AM carrier to compare Gqrx with the vendor frontend.

1. From the terminal containing the Soapy environment, install `sudo apt install gqrx-sdr gr-osmosdr` and start `gqrx`. Open device configuration. Select the discovered SDRplay/Soapy source, or use the gr-osmosdr device string `soapy=0,driver=sdrplay` for a single matching receiver. With multiple receivers select your own serial. Choose a sample rate reported by the probe, for example **2,400,000 samples/s** if offered.
2. Confirm the source opens and **bias-T is disabled**. Start DSP, set the RF frequency to the same public AM service you verified in SDRconnect and choose AM. Centre the channel filter on the carrier at about 6 kHz total width. Select the normal desktop audio output.
3. Tune across the carrier and return. The waterfall should move continuously and the programme should regain clarity. Use the same receiver in each application in turn. Keep the frequency and filter width fixed and record the UTC of each trial. If Gqrx reports no source but the probe works, inspect the backend selection and ensure Gqrx inherited the module path. [Gqrx project](https://gqrx.dk/) · [Debian package](https://packages.debian.org/trixie/gqrx-sdr)

> [!NOTE]
> **Tuning centre and demodulated channel frequency** <!-- note-two-frontends-can-disagree-while-both-are-right -->
>
> One application may display the hardware centre while another prominently displays the demodulated channel frequency. Compare the position of a recognisable carrier relative to both markers before concluding there is a tuning discrepancy. Two screenshots of the same programme can contain different large numbers for entirely valid reasons.

**Key points · Gqrx: tune the same AM broadcast through a different frontend**

- Launch from the environment that exposes the installed backend.
- Keep the receiver exclusive to one application during each trial.

## GNU Radio Companion: capture a channel as portable IQ

**Section summary.** Build the channel in stages: source, frequency translation, anti-alias filter, decimation and file output.

This graph makes a **48 ksample/s complex baseband file** centred on one station. That same file can feed the SDRangel, Dream and SigMF exercises. A frequency shift at source keeps the station away from a possible DC spike.

1. Run `sudo apt install gnuradio gr-osmosdr python3-numpy`. In the terminal where the [Soapy device probe](#section-1) found the RSP1B, run `mkdir -p ~/shortwave-lab/recordings` and launch `gnuradio-companion`. In a new graph set **Generate Options** to **No GUI** and the sample-rate variable `samp_rate` to `2400000`. Use this example only if that rate is available in the device probe.
2. Add **Osmocom Source**. Enter device arguments `soapy=0,driver=sdrplay`, output complex, sample rate `samp_rate`. For a 7.375 MHz broadcast set channel 0 centre frequency to **7350000 Hz**. The station is now **+25000 Hz** within the acquired band. Choose a conservative supported gain and confirm bias-T off. For a different station set hardware centre to its frequency minus 25000 Hz.
3. Connect the source to a **Frequency Xlating FIR Filter** set to complex input, complex output, real taps. Set centre frequency to `25000`, sampling frequency to `samp_rate`, decimation to `50` and taps to `firdes.low_pass(1.0, samp_rate, 8000, 4000)`. Add an **Import** block containing `from gnuradio.filter import firdes` if the expression is unresolved. This shifts the station to zero, limits its band and produces 48,000 pairs/s.
4. Connect filter → **Head** (complex, **2880000** items) → **File Sink** (complex, append off). In a terminal run `realpath ~/shortwave-lab/recordings`. In File Sink, select that directory and enter `channel.cf32` as the filename. If it already exists, use a new directory to preserve the earlier capture. Save the graph, generate and execute. After about 60 seconds of acquired data the Head block finishes. The hardware clocks the graph; there is no Throttle block in this live path.
5. In the recording directory run `stat -c '%s bytes' channel.cf32`. Expect **23,040,000 bytes**: 60 × 48000 × 8. Check the console for overflows and save the actual UTC, station centre, channel rate and gain. For this headerless complex float32 output, the expected length corresponds to 2,880,000 I/Q pairs. An overflow can still leave a gap in represented time. For a spectrum check, branch the filter output to a **QT GUI Frequency Sink** (complex, bandwidth 48000, centre displayed as zero) and switch Generate Options to **QT GUI**. A tuned AM carrier should be near zero with modulation on either side. [Frequency-translating FIR filter](https://wiki.gnuradio.org/index.php/Frequency_Xlating_FIR_Filter) · [GNU Radio Companion](https://wiki.gnuradio.org/index.php/GNURadioCompanion)

**Rehearse without the radio.** For this file-only test, install `python3-numpy` with APT if it is missing. In an empty directory, save the [two-carrier recording](../docs/assets/two-carriers-iq.wav) as `two-carriers-iq.wav`. Open a terminal in that directory and run the block below. It writes `practice.cf32`, one second of generated samples with tones at +1000 and +1040 Hz. The receiver capture uses a different name, `channel.cf32`.

```sh
python3 - <<'PY'
import wave
import numpy as np
with wave.open("two-carriers-iq.wav", "rb") as f:
    assert (f.getnchannels(), f.getsampwidth(), f.getframerate()) == (2, 2, 48000)
    iq = np.frombuffer(f.readframes(f.getnframes()), dtype="<i2")
with open("practice.cf32", "xb") as output:
    (iq.astype("<f4") / 32768).tofile(output)
PY
```

**Make the portable WAV.** For the two-tone exercise, run this block beside `practice.cf32`. For an on-air capture, run it beside `channel.cf32` and change the `source` line to that name. Both inputs are little-endian float32, I then Q, at 48,000 pairs/s. The output is a stereo 16-bit PCM WAV with the same sample rate and channel order.

```sh
python3 - <<'PY'
from pathlib import Path
import wave
import numpy as np
source = Path("practice.cf32")
size = source.stat().st_size
if size == 0 or size % 8:
    raise ValueError("Expected complete complex float32 pairs")
samples = np.memmap(source, dtype="<f4", mode="r")
if not np.isfinite(samples).all():
    raise ValueError("Non-finite sample in capture")
peak = float(np.max(np.abs(samples)))
if peak == 0:
    raise ValueError("Capture is all zero")
scale = 30000 / peak
with source.with_name(source.stem + "-iq.wav").open("xb") as output:
    with wave.open(output, "wb") as wav:
        wav.setparams((2, 2, 48000, 0, "NONE", "PCM"))
        for start in range(0, len(samples), 96000):
            chunk = samples[start:start + 96000] * scale
            wav.writeframesraw(np.rint(chunk).astype("<i2").tobytes())
print("seconds:", size / (8 * 48000), "PCM units per input unit:", scale)
PY
```

The converter writes `practice-iq.wav` for the tones or `channel-iq.wav` for the receiver capture. It stops if the output already exists. The conversion applies one gain to both components. It preserves relative phase and amplitude but changes the absolute scale. **Keep the raw original** for quantitative measurements.

**Write the frequency ledger beside the graph.** A hardware centre of 7.350 MHz and a wanted channel at 7.375 MHz put the channel at +25 kHz in the input samples. Select that offset in the translating filter, then describe the output near zero as centred on 7.375 MHz. Recording 7.350 MHz as the output metadata would introduce a 25 kHz error even if every stored sample were perfect. [SigMF capture metadata](https://sigmf.org/)

> [!NOTE]
> **Decimation and recording size** <!-- note-what-decimation-buys-in-disk-space -->
>
> In the worked graph, decimation by 50 turns 2.4 million complex pairs/s into 48,000 pairs/s. For the same complex float32 encoding, the output payload per second is one fiftieth of the input. The filter ahead of that reduction matters because frequencies outside the new useful band could otherwise fold into the recording. [PySDR on complex samples](https://pysdr.org/content/sampling)

### Follow the 7.375 MHz station into the IQ file

**Section summary.** Keep track of RF centre, channel offset and sample rate at the three places you can verify them.

![The example GNU Radio graph shifts a station from +25 kHz to zero, reduces the complex sample rate from 2.4 million to 48,000 pairs per second, and writes a bounded file.](../docs/assets/channel-iq-route.svg)

**Figure reading.** At the top, subtract the hardware centre from the station frequency to get +25 kHz. After translation, a frequency display connected to the filter should put the carrier near zero. At the file sink, 60 seconds of complex float32 at the reduced rate should occupy 23,040,000 bytes.

If the carrier is near zero but playback runs at the wrong speed, check the replay sample rate against the *output* of the filter. The file contains 48,000 pairs per second. Preserve 7.375 MHz as the RF centre of that narrow recording in the accompanying note.

**Key points · Follow the 7.375 MHz station into the IQ file**

- Verify the shift on the frequency display and the decimation from the pair rate.
- Check the byte count and review overflow messages separately when assessing continuity.

**Key points · GNU Radio Companion: capture a channel as portable IQ**

- Confirm the resulting sample rate from the decimation ratio.
- Store the translated RF centre with the recording.

## SDRangel: install a desktop build and play the RSP1B recording

**Section summary.** Start with a known IQ file so the spectrum display can be tested without a hardware plugin.

1. On sid, run `sudo apt install sdrangel` and launch `sdrangel` as your normal user, then continue at step 2. As an alternative, the upstream Flatpak offers a file-input route on Debian even when its native SDRplay v3 input is unavailable. Install `sudo apt install flatpak`. If needed add Flathub for your own user, then install and run:

```sh
flatpak remote-add --user --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
flatpak install --user flathub org.sdrangel.SDRangel
flatpak run org.sdrangel.SDRangel
```

2. Add a receive device set if one is not open. In its sampling-device selector choose **File Input**. While playback is stopped, use the file chooser to open the [two-carrier IQ WAV](../docs/assets/two-carriers-iq.wav). Start the receive device and replay or loop the file. The supplied WAV contains signed 16-bit PCM, with I in the left channel and Q in the right. The file-input panel should report **48 kS/s**. The two positive offsets are close enough to merge at coarse FFT resolution.
3. Stop playback, open the RSP-derived `channel-iq.wav` from the previous exercise, add an **AM Demodulator** receive channel and place its marker on the captured carrier (zero offset in this file). Set about 6 kHz bandwidth and start playback. Hearing the same programme and seeing the playback position advance checks both the sample path and detector. A plain WAV has no reliable RF-centre tag, so use **offset from centre** and your note.
4. For a native Linux build that exposes a compatible SDRplay source, stop other receiver software, select the v3 or Soapy input that identifies your device, set centre/rate, then reuse the AM channel check. The file recipe also works on the upstream Flatpak without exposing the host’s vendor service to it. [Upstream install and Flatpak hardware limitations](https://github.com/f4exb/sdrangel/wiki/Quick-start) · [Supported File Input formats](https://github.com/f4exb/sdrangel/blob/master/plugins/samplesource/fileinput/readme.md)

> [!NOTE]
> **Using a recorded IQ band as the signal source** <!-- note-the-file-supplies-its-own-radio-environment -->
>
> In IQ file playback, moving the antenna should have no effect on the programme. Tune to a feature at a known offset and replay the same interval. The feature should recur at the same file position. If the signal responds to the loop, check whether the application selected the live receiver.

**Key points · SDRangel: install a desktop build and play the RSP1B recording**

- Confirm the indicated file sample rate before reading peak offsets.
- Select the local RSP1B, start acquisition and retune a known carrier to check that this build receives live samples.

## SDR++: install and compare file and live sources

**Section summary.** Use file playback to test the SDR++ signal path, then select the hardware source separately.

For the source selector and demodulator controls, consult the [SDR++ user guide](https://www.sdrpp.org/manual.pdf). It covers versions through 1.1. Use the [project README](https://raw.githubusercontent.com/AlexandreRouma/SDRPlusPlus/master/readme.md) for current Linux installation instructions.

1. Check `apt-cache policy sdrpp`. On sid, run `sudo apt install sdrpp` using your normal unstable archive and continue at step 2. **Debian 13 only:** one packaged route is **trixie-backports**. If you use backports, configure the trixie-backports source using [Debian’s repository instructions](https://backports.debian.org/Instructions/), run `sudo apt update`, then `sudo apt install -t trixie-backports sdrpp`. Alternatively download the upstream **trixie** build matching `dpkg --print-architecture` from the [SDR++ releases](https://github.com/AlexandreRouma/SDRPlusPlus/releases/tag/nightly). On amd64, from its download directory run `sudo apt install ./sdrpp_debian_trixie_amd64.deb`. The upstream arm64 filename uses `aarch64`. Use one packaging route.
2. Launch `sdrpp`. Select **File** as source, select the two-carrier WAV, leave Float32 mode off for this PCM16 file, start playback and loop the file. At 48,000 pairs/s, look for the peaks 1000 and 1040 Hz above the file centre. For the receiver test, open `channel-iq.wav` from your AM capture, select AM and centre the filter on the recorded carrier to hear the programme.
3. For live use stop playback, close SDRconnect, and look for the **SDRplay** source or a **SoapySDR** source in the installed build. Select the RSP1B and an advertised rate, check bias-T off, then start. Tune the same AM broadcast. If no compatible source is listed, inspect the module list and the vendor library. Successful file playback establishes the display and demodulator independently of device access. [SDR++ project and source modules](https://github.com/AlexandreRouma/SDRPlusPlus)

> [!NOTE]
> **Frequency and duration errors at the wrong sample rate** <!-- note-a-sample-rate-error-stretches-the-frequency-ruler -->
>
> Give a replay source twice the true sample rate and it will label a known +1 kHz baseband tone near +2 kHz. It also runs through the file twice as quickly when paced at that declared rate. Check the measured offset and playback duration against the file’s known values.

**Set the SDR++ dial, filter and output independently.**

1. Download the [Alder Beacon stereo IQ WAV](../docs/assets/alder-beacon-iq.wav) and start it in **File** and choose the **Radio** VFO. Set AM and a 6 kHz total bandwidth for the practice broadcast. With a zero-centred file source the Alder Beacon carrier is at +8 kHz. With the assigned recording centre of 7367 kHz it reads 7375 kHz.
2. Select **Normal tuning** with the tuning-mode button beside the frequency readout. Click the carrier and check that the VFO band moves to it. **Centre tuning** recentres the spectrum when tuning. If clicking places the marker consistently beside the peak, reduce **Snap interval** in Radio or set the frequency digits directly.
3. In **Sinks**, find the output for that Radio VFO and select the intended audio device. Unmute, raise the volume gradually and listen for the spoken identification. If you see the carrier but hear silence, check the VFO mode, shaded filter, squelch and sink in that order.
4. For a live comparison stop playback, select the installed SDRplay source and confirm bias-T off before starting acquisition. Tune a scheduled analogue service. Controls offered by a source depend on the build. Refer to the current upstream README for installation and the version 1.1 guide for tuning and routing. [Practice recording](practice.html) · [SDR++ guide, pages 25–43](https://www.sdrpp.org/manual.pdf) · [Upstream README](https://raw.githubusercontent.com/AlexandreRouma/SDRPlusPlus/master/readme.md)

**Key points · SDR++: install and compare file and live sources**

- Choose a build appropriate to the Debian suite.
- Check mode and sample encoding before comparing file and live spectra.

## Dream: turn a DRM RF channel into a service label and audio

**Section summary.** Start with a known DRM channel and preserve the complex waveform through capture.

1. The Dream project moved to [Drm-tools/dream](https://github.com/Drm-tools/dream). A package named `dream` was absent from the Debian 13 main/contrib/non-free amd64 indices checked for this guide. The upstream Linux build uses Qt 5 and FDK AAC. On sid and trixie, `libfdk-aac-dev` is in **non-free**. If that component is acceptable for your station, add `non-free` to **Components** in your existing source configuration for your suite, run `sudo apt update` and check `apt-cache policy libfdk-aac-dev`. Proceed when APT shows a candidate.
2. Build the Dream revision named in the checkout command in a working directory. Keep this experimental Debian build separate from system binaries. The upstream [build configuration](https://github.com/Drm-tools/dream/blob/7b38ce59637a588960f7f379ca36f1851f68ce6e/dream.pro) and [Linux CI recipe](https://github.com/Drm-tools/dream/blob/7b38ce59637a588960f7f379ca36f1851f68ce6e/.github/workflows/build_linux.yaml) describe its dependencies.

```sh
sudo apt install git build-essential pkg-config qt5-qmake qtbase5-dev qtbase5-dev-tools libqt5svg5-dev libqt5opengl5-dev libqwt-qt5-dev libfftw3-dev libsndfile1-dev libpulse-dev libpcap-dev libfdk-aac-dev libhamlib-dev libopus-dev libspeexdsp-dev libgps-dev libsoapysdr-dev zlib1g-dev
mkdir -p ~/shortwave-lab/src
cd ~/shortwave-lab/src || exit
git clone https://github.com/Drm-tools/dream.git
cd dream || exit
git checkout --detach 7b38ce59637a588960f7f379ca36f1851f68ce6e
/usr/lib/qt5/bin/qmake dream.pro
make -j2
./dream --help
```

3. For a worked RF input, choose a **DRM-designated** broadcast in the [timetable](21-timetable.md#section-1). For the dated 9720 kHz example set the GNU Radio hardware centre to **9695000 Hz**, keep the translator at **+25000 Hz**, and capture during the published slot. Use the 48 kHz complex output and WAV conversion above. Choose a fresh filename/directory so the earlier AM capture survives.
4. Run Dream from the build directory, using the absolute path of the **new DRM** IQ WAV. Example: `./dream -R 48000 -c 5 -f "$HOME/shortwave-lab/recordings/drm/channel-iq.wav"`. The project manual defines input selection **5** as positive I/Q at zero IF. If the installed version presents a file-open dialogue instead, select the same file, DRM receive mode and positive zero-IF IQ input. Set its output to the normal sound device. [Dream command-line options](https://github.com/Drm-tools/dream/blob/7b38ce59637a588960f7f379ca36f1851f68ce6e/linux/dream.1)
5. Watch acquisition, **FAC**, **SDC**, then the service label and audio. FAC lock indicates that the fast access channel was recovered. A service name indicates further successful decoding. A label with silent audio calls for checking the service type, audio codec, main-channel quality and output route. No lock calls first for checking the scheduled mode, RF centre, capture width and I/Q order. A recording of DRM played through an AM detector has already lost information this decoder needs. The two-carrier test file has no DRM service to decode.

> [!NOTE]
> **Why a service label can precede intelligible audio**
>
> Digital Radio Mondiale carries information that describes the service as well as the encoded programme itself. A receiver may recover enough signalling to name the service before it can sustain audio. Record the order of acquisition and the uninterrupted listening interval. Seeing the label establishes an intermediate result during a marginal reception. [Digital Radio Mondiale](https://www.drm.org/)

**Key points · Dream: turn a DRM RF channel into a service label and audio**

- A service label shows progress beyond simple carrier acquisition.
- If audio remains absent, distinguish channel quality, service type and codec availability.

## SigMF and Python: exchange the same capture with its tuning information

**Section summary.** Store the raw samples alongside their format and sample rate. For a receiver capture, also record which RF frequency is at the centre of the saved channel.

1. Run `sudo apt install python3-venv`. Create a project environment with `python3 -m venv ~/shortwave-lab/sigmf-env` and install the reader with `~/shortwave-lab/sigmf-env/bin/python -m pip install sigmf`.
2. For the file exercise, run this block in the directory containing `practice.cf32`. Leave `centre_hz = None` so the file has no assigned RF frequency. For a receiver capture, run it beside `channel.cf32` and set `centre_hz` to the output channel centre in hertz. In the worked graph that is **7375000** after translation. The script writes a new directory and leaves the raw input untouched.

```sh
~/shortwave-lab/sigmf-env/bin/python - <<'PY'
from pathlib import Path
import json, shutil
from sigmf import sigmffile
centre_hz = None
src = Path("practice.cf32" if centre_hz is None else "channel.cf32")
if not src.stat().st_size or src.stat().st_size % 8:
    raise ValueError("Expected complete complex float32 pairs")
folder = Path(src.stem + "-sigmf")
folder.mkdir()
base = folder / src.stem
shutil.copyfile(src, base.with_suffix(".sigmf-data"))
capture = {"core:sample_start": 0}
description = "Generated two-tone IQ recording"
if centre_hz is not None:
    capture["core:frequency"] = centre_hz
    description = "RSP1B channel after frequency translation"
metadata = {
    "global": {"core:datatype": "cf32_le", "core:sample_rate": 48000,
               "core:version": "1.2.0", "core:description": description},
    "captures": [capture],
    "annotations": []
}
meta = base.with_suffix(".sigmf-meta")
meta.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
record = sigmffile.fromfile(str(meta))
print("pairs:", record.sample_count, "first four:", record.read_samples(0, 4))
PY
```

3. For the one-second exercise, expect **48,000 pairs**. Open `practice-sigmf/practice.sigmf-meta` and check the sample rate, generated-file description and absence of an RF centre. For the 60-second receiver capture, expect **2,880,000 pairs**. Check `channel-sigmf/channel.sigmf-meta` against the frequency you recorded and keep the observation time and antenna settings in your log. [SigMF Python library](https://github.com/sigmf/sigmf-python) · [SigMF capture fields](https://sigmf.org/#captures-array)

> [!NOTE]
> **Locating an event by sample index** <!-- note-a-sample-index-is-a-durable-bookmark -->
>
> In a continuous recording at 48,000 complex pairs/s, index 96,000 lies two seconds from the beginning. A sample index lets someone locate an event without depending on a player’s rounded time display. SigMF uses sample positions to associate metadata with parts of a dataset. The rate and any gaps determine how those positions relate to UTC. [SigMF specification](https://sigmf.org/)

**Key points · SigMF and Python: exchange the same capture with its tuning information**

- Specify datatype, sample rate and the actual translated centre.
- Reopen the dataset and verify sample count as well as metadata.

## SDRconnect server, headless WebSocket and the Windows alternative

**Section summary.** Separate the computer that owns the USB receiver from the client that controls or listens to it.

1. The same SDRconnect installer provides the vendor components. For a private LAN **SDRconnect client** session, stop local desktop acquisition and run `/opt/sdrconnect/SDRconnect --server --help` on the Debian receiver host. Review that build’s device/port options and launch `/opt/sdrconnect/SDRconnect --server` in the foreground. Note its listening port (normally **50000**) and host LAN address. On the listening desktop open SDRconnect, add/select the remote server using that address and port, select its receiver and press **Play**. Tune a known AM carrier, change the VFO and verify the returned spectrum and audio follow. Stop the server with Ctrl+C when finished. [Vendor software and documentation](https://sdrplay.com/sdrconnect/)
2. For **WebSocket** control or sample events, use the SDRconnect WebSocket facility instead. First use the desktop receiver locally with acquisition already running. Enable the WebSocket service in its settings and note the configured port. Alternatively stop the GUI and run `/opt/sdrconnect/SDRconnect_headless --help`, then `/opt/sdrconnect/SDRconnect_headless --websocket_port=5454` if supported by the installed build. Keep the test on your own machine. The headless executable is a separate device owner; a LAN server port speaks a different protocol.
3. Install `sudo apt install python3-websockets`. With SDRconnect already acquiring a known station, run the following local test. It reads the VFO, enables audio and IQ separately, checks the primary stream identifier and counts stereo frames or I/Q pairs in one binary message per subscription, then disables the subscription. Set the port to the one configured on your host. For an idle headless instance with **only your RSP1B attached**, set `headless_start` to True to select device index zero and request acquisition first. This example uses a local endpoint configured for plain WebSocket; installations configured for TLS or login need the matching vendor client settings.

```sh
/usr/bin/python3 - <<'PY'
import json
from time import monotonic
from websockets.sync.client import connect

url = "ws://127.0.0.1:5454"
headless_start = False

def send(ws, event, prop="", value=""):
    ws.send(json.dumps({"event_type": event, "property": prop, "value": value}))

def wait_for(ws, accept):
    deadline = monotonic() + 6
    while monotonic() < deadline:
        message = ws.recv(timeout=max(0.01, deadline - monotonic()))
        result = accept(message)
        if result is not None:
            return result
    raise TimeoutError("No matching response within six seconds")

def vfo(message):
    if isinstance(message, str):
        data = json.loads(message)
        if data.get("event_type") == "get_property_response" and data.get("property") == "device_vfo_frequency":
            return data["value"]

with connect(url, compression=None, open_timeout=6) as ws:
    if headless_start:
        send(ws, "selected_device", value="0")
        send(ws, "device_stream_enable", value="true")
    send(ws, "get_property", "device_vfo_frequency")
    print("VFO (Hz):", wait_for(ws, vfo))
# Use a fresh subscription on each connection so old audio cannot count as IQ.
def sample_count(message, expected_type):
    if not isinstance(message, bytes) or len(message) < 2:
        return None
    if int.from_bytes(message[:2], "little") != expected_type:
        return None
    size = len(message) - 2
    if size % 4:
        raise ValueError("Incomplete stereo frame or I/Q pair")
    return size // 4 if size else None

for event, kind, unit in (("audio_stream_enable", 1, "stereo frames"),
                          ("iq_stream_enable", 2, "I/Q pairs")):
    with connect(url, compression=None, open_timeout=6) as ws:
        send(ws, event, value="true")
        try:
            count = wait_for(ws, lambda msg: sample_count(msg, kind))
            print(event, count, unit)
        finally:
            send(ws, event, value="false")
PY
```

4. Compare the returned frequency with the dial in **Hz**. Non-empty frames while each subscription is enabled are a transport check. For audio playback or IQ analysis, strip the documented binary header and interpret the samples using the encoding and rate specified by your API release. If the VFO reads back but no frames arrive, verify that the device is selected and acquisition is active. Stop the foreground test process when finished. [Vendor WebSocket specification, example clients and releases](https://sdrplay.com/websocket-api/)

5. **SDRuno is a Windows application.** Use SDRconnect for the native Debian workflow. If you also have a Windows station, install the RSP1B-compatible [SDRuno release](https://sdrplay.com/sdruno/) there, attach the receiver to that machine, select it, start acquisition and compare the same broadcast. To bring the result back to Debian, transfer an audio WAV and repeat the VLC check. The GA800 itself needs no software install or USB data connection.

> [!NOTE]
> **Bandwidth requirements for receiver control, audio and IQ** <!-- note-two-network-links-can-carry-very-different-material -->
>
> Remote tuning controls require little data compared with streaming a broad band of IQ. Stereo programme audio is another workload again. Before diagnosing a remote receiver by a smooth control response, identify which stream the client is actually requesting. A responsive dial can coexist with insufficient sustained delivery of the selected signal stream.

**Read the binary stream identifier.** In WebSocket specification 1.0.4 the first two bytes are an unsigned little-endian message type. On the primary receiver, type 1 carries signed 16-bit stereo PCM at 48 kHz (left then right), type 2 carries signed 16-bit I then Q, and type 3 carries unsigned display bins. Exclude the two header bytes before counting samples. Each complete stereo frame or I/Q pair uses four payload bytes. For IQ, read the acquisition settings before interpreting frequency offsets. A spectrum frame uses a different scale tied to the visible range. [WebSocket specification, page 7](https://sdrplay.com/wp-content/uploads/2026/04/SDRconnect_WebSocket_API.pdf) · [Official clients and examples](https://sdrplay.com/websocket-api/)

**Check a Node-RED connection on the local desktop.** Start SDRconnect, select the RSP1B and start reception. Enable the WebSocket server in Preferences and note its port. With Node-RED running, open its local editor (normally port 1880). Configure a WebSocket input to connect to the SDRconnect endpoint (normally port 5454), connect it to a Debug node and deploy. Look for the connected indication. Move the VFO and inspect the property-change messages. Compare the frequency in Hz with the dial. For the vendor’s dashboard, download the example ZIP linked on page 4, extract the JSON and select **Import** in the Node-RED editor menu. Check the endpoint before deploying. The Node-RED server makes the connection, so loopback addresses work when that server and SDRconnect run on the same machine. Its RDS display calls for an FM station carrying RDS. [Node-RED example, pages 2–4](https://sdrplay.com/wp-content/uploads/2026/04/NodeRed_Module_Example.pdf)

**Key points · SDRconnect server, headless WebSocket and the Windows alternative**

- Confirm local acquisition before testing a network session.
- Record the server version and the transport supported by that client.

**Chapter key points**

- A discovered device, an open stream and a correctly demodulated channel are three separate checkpoints.
- Replay the supplied two-tone IQ file. Both peaks should appear above centre. For your own capture, compare its byte count with the sample rate, duration and bytes per pair.
