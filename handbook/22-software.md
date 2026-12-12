# Software directory for the listening desk

**Start here.** For a first broadcast on Debian, [find the SDRconnect download](#section-2). When adding a decoder or recorder, [check whether it takes speaker audio or complex I/Q samples](#section-1) before choosing a driver or an audio connection.

**For your first analogue broadcast**, use the GA800, RSP1B, a working Debian desktop audio output and **SDRconnect**. The GA800 operates from its controller and has no computer application in this setup. SDRconnect handles tuning, the waterfall, AM detection and recording. Start with the [Debian installation walkthrough](02-linux.md). Add a second programme when you know which input it needs and what you want it to do.

On **Debian sid**, start with the [unstable package and maintainer build guide](25-sid.md). For installation commands and a station check, open the [Debian audio setup lab](23-audiodesk.md) or the [Debian IQ setup lab](24-iqdesk.md).

| Go straight to a setup | Go straight to a check |
| --- | --- |
| [SDRconnect and first broadcast](23-audiodesk.md#section-1) · [Record audio or IQ](23-audiodesk.md#section-2) | [PipeWire monitor](23-audiodesk.md#section-3) · [Audacity, VLC and Python](23-audiodesk.md#section-4) |
| [fldigi](23-audiodesk.md#section-5) · [WSJT-X](23-audiodesk.md#section-6) · [Dream](24-iqdesk.md#section-6) | [Raw IQ and WAV conversion](24-iqdesk.md#section-3) · [SigMF round trip](24-iqdesk.md#section-7) |
| [Vendor API and Soapy bridge](24-iqdesk.md#section-1) · [Gqrx](24-iqdesk.md#section-2) · [GNU Radio](24-iqdesk.md#section-3) | [SDRangel](24-iqdesk.md#section-4) · [SDR++](24-iqdesk.md#section-5) · [Headless and WebSocket checks](24-iqdesk.md#section-8) |
| [Browser, Calc and site build tools](23-audiodesk.md#section-7) | [Debian command lookup](22-software.md#section-5) |

## Choose software by what goes into it

**Section summary.** Classify each tool by the signal it accepts before installing its dependencies.

| What you want to do | Input you have | Software to open | First sign it works |
| --- | --- | --- | --- |
| Hear an AM broadcast | RSP1B on USB | [SDRconnect](https://sdrplay.com/sdrconnect/) | A fresh waterfall and intelligible programme audio on an active channel. |
| Revisit an announcement | Demodulated audio file | [Audacity](https://www.audacityteam.org/) or [VLC](https://www.videolan.org/vlc/) | The same words repeat at the same elapsed time. |
| Retune yesterday’s capture | IQ recording with matching format, rate and centre frequency | The recorder’s own replay facility first. For SDRconnect captures start with [SDRconnect](https://sdrplay.com/sdrconnect/). | Moving the playback tuning changes the channel heard within the captured band. |
| Read a public amateur digital transmission | Receiver audio or a supported audio recording | [fldigi](https://w1hkj.org/) for modes such as PSK31 and RTTY, or [WSJT-X](https://wsjt.sourceforge.io/wsjtx.html) for FT8 and related weak-signal modes | A known example decodes with the matching mode. |
| Hear a Digital Radio Mondiale broadcast | A compatible digital IF or IQ feed | [Dream](https://github.com/Drm-tools/dream) | The decoder synchronises and displays service information. Audio also requires codec support. |
| Keep reception notes | UTC, frequency and what you heard | [Handbook operator log](operator-log.html) or [LibreOffice Calc](https://www.libreoffice.org/discover/calc/) | Save a trial entry and reopen it or its exported CSV. |

The RSP1B produces radio samples. Some programmes need those samples; others need sound *after* a receiver has selected and demodulated a channel. This distinction explains why a decoder can show a working audio meter yet decode nothing. [See the recording branch diagram](06-logging.md#field-diagram).

**Choose by the next piece of evidence.** For “was that a station ID?”, take a short demodulated audio clip. For “would another sideband have been clearer?”, save IQ covering both sides. For “does the decoder work?”, start with its known sample and then change only the input source. This order limits how many new components can explain a failure. The [audio lab](23-audiodesk.md) and [IQ lab](24-iqdesk.md) use that division throughout.

> [!NOTE]
> **The file extension is only the outer wrapping**
>
> A stereo WAV might contain left and right programme audio, or it might contain I and Q describing one complex signal. A sound editor can open either. A detector that expects complex samples needs to know which interpretation the writer intended. Choose the next tool by the contents and their meaning before trusting the extension. [Python WAV documentation](https://docs.python.org/3/library/wave.html)

**Key points · Choose software by what goes into it**

- Demodulated audio and complex IQ require different routing.
- Start with a file fixture to test a decoder independently of antenna conditions.

## The reference receiver and vendor software

**Section summary.** Prove reception with the reference application before adding alternative interfaces.

| Software and maintainer | Role | When you need it |
| --- | --- | --- |
| [Debian GNU/Linux](https://www.debian.org/distrib/) | Operating system, package manager, USB and desktop sound environment used throughout the handbook. | Reference host. Record release, architecture and kernel. SDRplay’s [Linux support statement](https://sdrplay.com/sdrconnect/) names tested Ubuntu LTS configurations. Physical RSP1B operation under Debian remains unverified for this handbook. |
| [SDRconnect desktop and release notes](https://sdrplay.com/sdrconnect/) | SDRplay receiver application for local tuning, demodulation, spectrum display, virtual receivers and audio/IQ recording. | Reference application. Use the vendor’s current installer for your architecture. The walkthrough checks device detection, acquisition and sound separately. |
| [SDRconnect headless component](https://sdrplay.com/sdrconnect/) | Runs the receiver side without the desktop UI. Useful for an RSP1B located at a different computer from the listening position. | Optional. First establish a known-good local stream, then verify which process owns the USB device. |
| [SDRplay hardware API](https://sdrplay.com/hardware-api/) | Vendor runtime and developer interface used by supported third-party software to discover, configure and stream from the receiver. | Only for applications that require it. Match the application’s required API version, architecture and model support. The SDRconnect first-broadcast route handles its own receiver support. |
| [SDRconnect WebSocket interface](https://sdrplay.com/websocket-api/) | Documented control interface to a running SDRconnect instance. A client can use supported controls for a repeatable session. | Optional automation. Consult the documentation for your installed release. The handbook website and operator log work independently of this interface. |
| [SDRuno](https://sdrplay.com/sdruno/) | SDRplay’s Windows receiver suite. Older SDRplay tutorials and plug-ins often refer to its panels. | Windows alternative. For the Debian procedures follow SDRconnect’s controls and release notes. |

Download release updates from the product’s own page. Save the old and new version numbers. After an update, repeat a device-open test, a short AM reception and a **record/replay cycle**. [Software updates and support routes](08-reference.md#section-6).

> [!NOTE]
> **A frontend is also a reference instrument**
>
> Keep one known-working receiver application available when trying a second one. If both can acquire the hardware but only one delivers audio, you have already established a shared working USB path. Return to the same frequency, mode, width and output device so the comparison tests the application instead of several settings at once.

**Key points · The reference receiver and vendor software**

- Use the vendor installer matching the host architecture.
- Record the first successfully tuned analogue programme and settings.

## Alternative receivers and the driver chain

**Section summary.** A third-party frontend introduces another boundary between the hardware API and application.

| Project | What it does | RSP1B or Linux dependency to check |
| --- | --- | --- |
| [SoapySDR and SoapySDRUtil](https://github.com/pothosware/SoapySDR) | A common hardware interface and a diagnostic command-line utility for compatible SDR applications. | A frontend, SoapySDR and the correct device module must be compatible. Installing the base library alone does not supply an SDRplay driver. |
| [SoapySDRPlay3](https://github.com/pothosware/SoapySDRPlay3) | Connects SoapySDR applications to the SDRplay v3 runtime. | Upstream [explicitly handles the RSP1B model ID](https://github.com/pothosware/SoapySDRPlay3/blob/master/Settings.cpp). Check the module actually installed on Debian, which may be an earlier build. |
| [Gqrx](https://gqrx.dk/) | Alternative desktop receiver with spectrum display, tuning and audio demodulation. | Confirm that the installed build exposes an input backend that can use your RSP1B. |
| [SDRangel](https://www.sdrangel.org/) | Runs receiver channels and demodulators from a selected sample source. Useful for comparing channels within a single acquisition. | Read the [SDRplay v3 input plug-in notes](https://github.com/f4exb/sdrangel/blob/master/plugins/samplesource/sdrplayv3/readme.md). Its example model list omits the RSP1B. Verify the exact build or a compatible Soapy input before relying on live acquisition. |
| [GNU Radio and GNU Radio Companion](https://www.gnuradio.org/) | Signal-processing toolkit and visual flowgraph editor. Connect sample sources, filters, demodulators and displays. | Start with a generated tone or known IQ file. A live flowgraph additionally needs a source block that supports the installed receiver backend. |
| [SDR++](https://github.com/AlexandreRouma/SDRPlusPlus) | Modular desktop receiver with selectable sources, tuning and demodulation. | Inspect the source modules shipped in the Linux build and their driver requirements. An SDRplay source in another build does not verify the installed one. |

> [!NOTE]
> **The moment a driver bridge becomes relevant**
>
> Stop the application currently streaming from the RSP1B. For a Soapy route, run `SoapySDRUtil --info` to see the installation and module search paths, then `SoapySDRUtil --find` to check discovery. If the module is missing, work on the module/runtime pairing. If the device is discovered, open it in the frontend, start a waterfall and tune the same known broadcast used in SDRconnect. Discovery alone does not test throughput or audio. Keep the working SDRconnect setup recorded while evaluating alternatives.

**Key points · Alternative receivers and the driver chain**

- Probe the backend before opening the frontend.
- Close the previous client before testing exclusive access.

## Decoders, sound routing and recording analysis

**Section summary.** Follow one signal from receiver output to decoder input and back to the normal sound device.

| Programme or component | What to feed it and what it gives back | Operator check |
| --- | --- | --- |
| [Dream DRM receiver](https://github.com/Drm-tools/dream) | A compatible sampled DRM signal goes in. Synchronisation, service labels and, where the build supports the codec, programme audio come out. | Preserve the whole digital channel. AM-demodulated loudspeaker audio is the wrong handoff. Check the selected build’s input rate, format and codec support before a [scheduled DRM slot](21-timetable.md#section-1). |
| [fldigi](https://w1hkj.org/) | Sound-card digital modem. Feed demodulated audio for the selected supported mode to obtain decoded text. | Choose the matching mode and audio input. Use a known public sample before diagnosing weak RF. |
| [WSJT-X and user guide](https://wsjt.sourceforge.io/wsjtx.html) | Decodes time-slotted amateur weak-signal modes from audio. | Use receive-only operation. Try a supplied example WAV, then verify UTC synchronisation and the input route before live FT8 reception. |
| [PipeWire](https://pipewire.org/) and [WirePlumber](https://pipewire.pages.freedesktop.org/wireplumber/) | PipeWire carries desktop audio streams. WirePlumber manages devices and routing policy. [wpctl](https://pipewire.pages.freedesktop.org/wireplumber/man/wpctl.html) inspects them. | On a desktop using this stack, run `wpctl status` during playback. Locate the application stream and intended output. |
| [PulseAudio Volume Control (pavucontrol)](https://freedesktop.org/software/pulseaudio/pavucontrol/) | Optional graphical control for compatible PulseAudio or PipeWire-Pulse sessions. | With the receiver playing and decoder listening, inspect **Playback** and **Recording**. Verify the decoder is receiving receiver audio rather than the laptop microphone. |
| [Audacity](https://www.audacityteam.org/) and [VLC](https://www.videolan.org/vlc/) | Audacity displays and edits audio waveforms or spectrograms. VLC plays supported media files for a quick listening check. | Work on a copy. A stereo WAV can also contain I/Q components. Check the recorder’s metadata before treating its channels as left and right sound. |
| [Python 3 standard library](https://docs.python.org/3/library/) | The two-tone and gap labs use `math`, `cmath`, `struct` and [wave](https://docs.python.org/3/library/wave.html) to generate and inspect known samples. | Only Python 3 is needed for the printed code. Begin with the [two-carrier experiment](09-lab.md#section-12) or the [known-gap exercise](19-waveform.md#section-1). |
| [SigMF specification and tools](https://sigmf.org/) | A documented way to pair RF sample data with metadata such as datatype, sample rate and capture frequency. The [Python implementation](https://github.com/sigmf/sigmf-python) reads and writes SigMF metadata and datasets. | Use when exchanging compatible IQ captures. Renaming a receiver recording cannot supply missing metadata or convert the encoding. |

> [!NOTE]
> **Two successful meters can still hide a routing mistake**
>
> The receiver output meter and a decoder input meter can both move when the decoder is accidentally listening to a room microphone. Temporarily mute only the receiver stream and leave a separate sound on the physical speakers. A decoder meter that follows the other sound reveals a path the two independent moving meters could not distinguish.

**Key points · Decoders, sound routing and recording analysis**

- A playback meter shows what an application emits.
- The selected monitor source establishes what the decoder is receiving.

## Debian command and package index

**Section summary.** Use Debian’s package names to locate software and the installed manual to confirm its options.

These tools appear in the installation, diagnostic and recording procedures. Most are standard system tools or small utilities. Follow the **package link for your Debian release** when a command is missing. [Debian package search](https://packages.debian.org/) · [Debian security updates](https://www.debian.org/security/) · [Package tracker](https://tracker.debian.org/).

| Command or package | Purpose at the listening desk | Maintainer or package documentation |
| --- | --- | --- |
| `apt`, `apt-cache`, `dpkg` | Install Debian packages, inspect candidate versions and identify the userland architecture. | [APT manuals](https://manpages.debian.org/apt) · [dpkg manuals](https://manpages.debian.org/dpkg) |
| `sudo` | Runs the specified administrative package installation with privileges allowed by the host’s policy. Launch the receiver as your ordinary desktop user. | [sudo project](https://www.sudo.ws/) |
| `curl`, `ca-certificates` | Download the installer over HTTPS and supply the Debian trust anchors used to verify the website’s certificate. | [curl manual](https://curl.se/docs/manpage.html) · [Debian CA certificates](https://packages.debian.org/stable/ca-certificates) |
| Bash, `cd`, `exit` and `pwd` | Bash runs the installer and code examples. Its built-ins change directory, leave a shell and report the working path. | [GNU Bash manual](https://www.gnu.org/software/bash/manual/) · [Debian manuals](https://manpages.debian.org/bash) |
| `less` | Page through the downloaded script before execution. | [less project](https://greenwoodsoftware.com/less/) |
| `lsusb` (usbutils) | Compare USB enumeration before and after connection. The tree view helps identify hubs. | [Debian usbutils](https://packages.debian.org/stable/usbutils) |
| `journalctl`, `timedatectl`, udev | systemd’s journal and clock tools expose kernel disconnects and clock status. Device rules help determine access to the receiver. | [journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) · [timedatectl](https://www.freedesktop.org/software/systemd/man/latest/timedatectl.html) · [udev](https://www.freedesktop.org/software/systemd/man/latest/udev.html) |
| `cat`, `uname`, `date`, `mkdir`, `mktemp`, `ls`, `df`, `stat`, `sha256sum` | Read OS details, note kernel and UTC, create working directories, inspect files and free space, measure byte counts and compare checksums. | [GNU Coreutils manual](https://www.gnu.org/software/coreutils/manual/coreutils.html) · [Debian manuals](https://manpages.debian.org/coreutils) |
| `diff` (diffutils) | Compare saved before/after USB listings or station configuration snapshots. | [GNU Diffutils manual](https://www.gnu.org/software/diffutils/manual/) · [Debian manuals](https://manpages.debian.org/unstable/diffutils/diff.1.en.html) |

> [!NOTE]
> **Installed, available and actually launched**
>
> A package query can name an installed version even while your shell launches a locally built copy from an earlier directory on its search path. Compare the executable location with the package record before reporting a version mismatch. This matters particularly on sid stations that retain a maintainer build beside the packaged tool. [*Debian Reference*](https://www.debian.org/doc/manuals/debian-reference/)

**Key points · Debian command and package index**

- Check suite and architecture before interpreting a missing candidate.
- A package can omit an optional receiver module.

## Logging, reading and maintaining the handbook

**Section summary.** Treat local notes, bookmarks and exported data as different forms of storage.

| Task | Software and source | What to keep |
| --- | --- | --- |
| Keep a reception diary | The [operator log](operator-log.html) runs in the browser. [Firefox](https://www.mozilla.org/firefox/) and [Chromium](https://www.chromium.org/) are browser options on Debian. | Saved entries and bookmarks belong to that browser profile. Export CSV for an independent copy. Installable-web-app controls vary by browser and platform. |
| Compare reports and schedules | [LibreOffice Calc](https://www.libreoffice.org/discover/calc/) opens the exported log and monitoring datasets. | Choose the delimiter shown in the file preview. Preserve identifiers and UTC strings when importing. |
| Edit or rebuild the site | [Git](https://git-scm.com/), [Python venv](https://docs.python.org/3/library/venv.html), [pip](https://pip.pypa.io/), [Mistune](https://mistune.lepture.com/), Python’s [http.server](https://docs.python.org/3/library/http.server.html) and [GitHub Pages](https://docs.github.com/en/pages) support the publishing workflow. | Maintainers use the repository’s requirements file and [build instructions](https://github.com/kingbonj/shortwave-intelligence-handbook#publication). Reading the published handbook needs only the browser. |

> [!NOTE]
> **A backup is a reading test**
>
> Export one sample observation and open it outside the handbook. Check a UTC time, an accented station name and a note containing punctuation. A file can exist and still import with the wrong character encoding or split columns. A successful small round trip is a more useful maintenance check than a large backup nobody has tried to read.

**Key points · Logging, reading and maintaining the handbook**

- Export the operator log before clearing browser storage.
- Keep original recordings and metadata together outside the browser.

**Chapter key points**

- Confirm that the chosen input accepts demodulated audio or complex samples as appropriate.
- Test an offline file first when the application offers a file input.
