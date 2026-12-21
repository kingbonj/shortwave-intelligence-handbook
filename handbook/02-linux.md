# Debian Linux setup

**Start here.** On a fresh Debian installation, [check the processor architecture and desktop audio](#section-1) before downloading SDRconnect. If Debian already lists the RSP1B in `lsusb`, [check whether SDRconnect can open it and start the waterfall](#section-3).

Use the [software directory](22-software.md) to distinguish the first-install packages from optional receivers, drivers and decoders.

This is the installation route for SDRconnect on Debian, including sid. If a sid dependency is unavailable, follow the [package diagnostic](25-sid.md#section-1) for that component. With a working installation, pick up at [first tune](00-first.md#section-3), [audio routing](23-audiodesk.md#section-3) or [IQ and alternative receivers](24-iqdesk.md#section-1).

## 2.1 Check the host

**Section summary.** Identify the machine and audio session before choosing a binary or attaching the receiver.

SDRplay lists Ubuntu LTS releases through 24.04 as its tested Linux platforms. Debian is the target of this walkthrough and has not been hardware-tested for this edition. If you are setting up a new computer, use Debian’s installation guide for your architecture and get desktop sound working before adding the radio. [Debian installation media and guides](https://www.debian.org/distrib/) · [SDRplay platform requirements](https://sdrplay.com/sdrconnect/)

```sh
cat /etc/os-release
dpkg --print-architecture
uname -m
uname -r
```

Use the release name and **package architecture** in your log. The vendor installer distinguishes x86-64 and AArch64. A 64-bit processor running a 32-bit userland needs a matching 64-bit operating system for this application. Play a local sound file and check the desktop output device.

> [!NOTE]
> **Debian package architecture** <!-- note-which-architecture-is-the-installer-asking-about -->
>
> On Debian, run `dpkg --print-architecture` to identify the architecture used for native packages. A download labelled “Linux” may target a different architecture. Record the command output and the full installer filename when investigating an installation failure. [*Debian Reference*](https://www.debian.org/doc/manuals/debian-reference/)

**Key points · 2.1 Check the host**

- Record Debian release, CPU architecture and kernel separately.
- A vendor-supported Ubuntu version does not establish support on sid.

## 2.2 Install the desktop software

**Section summary.** Read the installer’s dependency checks before deciding how to handle a Debian-specific failure.

**Leave the RSP1B disconnected** during installation. The commands below describe the Linux installer linked by SDRplay at the December 2026 source check. Recheck its download page when using a later release. Work in your own terminal on the Debian desktop. If the machine uses sudo, install these Debian utilities as follows. With a separate administrator account, ask that administrator to install the packages.

```sh
sudo apt update
sudo apt install curl ca-certificates usbutils less
```

Download the vendor installer to a newly created directory. Keeping a copy lets you read the licence and installation steps and identify the exact script used.

```sh
workdir=$(mktemp -d)
cd "$workdir" || exit
curl --fail --location --show-error --output install.sh https://www.sdrplay.com/software/install.sh
```

After a successful download, use `less install.sh` to inspect the script (press **q** to leave the viewer), then run it interactively. The installer revision checked in December 2026 recognises Debian. Run it with its default options first so it can report missing packages. Read the licence prompt and any package changes. The script requests administrator access for system installation.

```sh
bash install.sh
```

**If a dependency check stops the installation**, record the exact library or package and your Debian release. Check availability with `apt-cache policy PACKAGE`, replacing `PACKAGE` with the name in the diagnostic. Review the release-specific package in the Debian archive. SDRplay documents the environment setting `NOTSUPPORTED=1` for other Linux configurations. This skips the dependency check, so resolve the runtime libraries first. If you have verified them and choose this route, run `NOTSUPPORTED=1 bash install.sh` from the same directory. Mixing Ubuntu packages into Debian can break dependency resolution. [Vendor installer and release notes](https://sdrplay.com/sdrconnect/) · [Debian Reference, package management](https://www.debian.org/doc/manuals/debian-reference/)

> [!NOTE]
> **Application and library versions** <!-- note-a-package-has-two-version-histories -->
>
> The radio application and the Debian libraries it uses have separate release schedules. Record the application build and the distribution release. If a working application stops launching after an update, start it from a terminal and check for a missing-library error before investigating USB detection.

**Install on a machine without a network connection.**

1. On the target run `dpkg --print-architecture`. For amd64 choose SDRplay’s x64 Linux files. For arm64 choose its ARM64 files. On a connected computer download the installer script and matching offline archive from the same release.
2. Copy both to a new directory on the Debian machine. Extract the archive alongside `install.sh` as the download page directs. Open a terminal in that directory, inspect the script with `less install.sh`, then run `DONOTDOWNLOAD=1 bash install.sh`. This selects the local payload. Debian dependencies still need to be installed.
3. Read the installer result before connecting the RSP1B. If a payload is missing, check the extracted filenames and architecture. If a shared library is missing, resolve that package on the target. Start SDRconnect as your desktop user and check its release in the title bar. The vendor lists Ubuntu LTS as its tested Linux configuration. [SDRconnect installation and offline files](https://sdrplay.com/sdrconnect/)

**Key points · 2.2 Install the desktop software**

- Keep the downloaded script and note the release it installed.
- Skipping a check cannot supply a missing shared library.

## 2.3 Check USB detection, acquisition and playback

**Section summary.** Move from the kernel’s device list to the application and finally to the speaker.

1. Run `lsusb` with the receiver disconnected. Plug the RSP1B into the computer, run it again and look for the new device. `lsusb -t` shows the USB tree if a hub is involved.
2. Launch SDRconnect from the desktop application menu **as the normal user**. For the installer inspected here, running `/opt/sdrconnect/SDRconnect` from a desktop terminal also exposes startup diagnostics. Save the first specific error if the application exits.
3. Select the local RSP1B and press **Play**. Fresh waterfall lines show that samples are arriving. Stop and start once more to check that the application can release and reopen the receiver.
4. Record Debian release, architecture, kernel, software build, hardware revision, date and the result of each check. Continue with the [first-broadcast walkthrough](00-first.md).

### USB, sample-stream and audio checks

**Section summary.** Distinguish four layers of discovery before interpreting an error.

![USB enumeration, a moving waterfall and known-file audio playback test three different layers.](../docs/assets/02-linux.svg)

**Figure reading.** A new lsusb entry confirms USB enumeration. Fresh waterfall rows after pressing Play confirm acquisition. A familiar WAV file heard through the headphones confirms desktop playback. An old spectrum trace can remain visible after acquisition stops.

Run the USB comparison with the same terminal open so both lists remain visible. An added entry means the kernel could read a device descriptor. It still leaves open whether your desktop user can start a sample stream. Press Play and watch for **new** waterfall rows. A stationary trace can be the last frame from an earlier run. Finally, play a familiar local audio file through the intended output. If that succeeds while the receiver display moves silently, move on to SDRconnect’s mute, squelch and demodulation settings. The [*Debian Reference*](https://www.debian.org/doc/manuals/debian-reference/) covers the host, and the [fault-bench procedure](17-debian.md#section-2) follows a reconnect.

> [!NOTE]
> **USB device numbers after reconnection** <!-- note-what-a-usb-device-number-remembers -->
>
> The bus and device numbers printed by lsusb describe the current enumeration. Unplugging and reconnecting can give the same physical receiver a new device number. A comparison that relies on that last number alone can appear to find a different radio. Compare the device description and vendor/product identifiers as well as the before-and-after lists.

**Key points · USB, sample-stream and audio checks**

- The kernel can list a device that a client cannot open.
- Audio routing is downstream of successful sample acquisition.

**Key points · 2.3 Check USB detection, acquisition and playback**

- A USB entry does not grant an application exclusive access.
- A moving waterfall with quiet speakers shifts attention towards the audio path.

## 2.4 Isolate a Linux problem

**Section summary.** Check whether Debian lists the receiver, whether SDRconnect can start it and whether audio reaches the selected output. Start troubleshooting at the first check that fails.

| Observation | Diagnostic and interpretation |
| --- | --- |
| USB entry appears and disappears | Watch the kernel log during one reconnect with `journalctl -kf` on a systemd host. Use an account with journal access. Repeated disconnects point to the USB path. Press Ctrl+C to finish. |
| USB stays present, application cannot open device | Close other receiver software. Check the vendor installer finished installing its device-access rules and reconnect the receiver. Save the access error before changing permissions. |
| Graphical application exits at startup | Launch from a desktop terminal. Check the reported missing library against packages for your Debian release. A terminal on a headless host needs a different workflow. |
| Waterfall moves but sound is silent | While streaming, select the intended output in the desktop sound controls. Verify another application plays there. Then check the radio’s own mute, squelch and demodulation settings. |
| Trouble begins after an upgrade | Record the previous working versions and the new kernel/application versions. Repeat USB detection, streaming and sound checks separately. |

SDRconnect includes the receiver support required for its own workflow. Third-party front ends can require a particular SDRplay hardware API and backend. Check that application’s RSP1B and API compatibility before installing extra components. [SDRplay hardware API](https://sdrplay.com/hardware-api/) · [Debian usbutils](https://packages.debian.org/trixie/usbutils)

> [!NOTE]
> **Checking for another application using the RSP1B** <!-- note-why-stopping-an-application-is-a-hardware-test -->
>
> A receiver stream uses a device that another application may already have opened. Closing the first frontend can release that handle while every cable and package stays exactly as it was. If the next frontend can now acquire samples, record the launch order. It is valuable evidence when an intermittent discovery problem returns.

**Key points · 2.4 Isolate a Linux problem**

- Repeat the USB comparison after reconnecting.
- Save the exact error before changing packages or device permissions.

## 2.5 Keep a known-good desktop configuration

**Section summary.** Write down the smallest working configuration while it is still available to inspect.

After the first successful stream, record the desktop output device, the selected local RSP1B and the SDRconnect build. Close the application normally and reopen it while the reference programme is still on air. Verify which settings persist. A saved frequency, a remembered sound sink and an automatically selected receiver are separate pieces of state.

Before changing kernel or receiver software, note the current date and versions in your equipment log. After the change, repeat USB detection, stream start, AM audio and a short authorised recording replay. When testing two USB ports, use the same cable. When testing two cables, use the same port. These small controls often save more time than reinstalling software.

If the computer will later be used without a monitor, first verify the desktop workflow in full. Headless acquisition changes the audio path and can leave another process holding the receiver. Record which process is meant to own the device and how you will confirm a completed file. [Streaming and recording diagnostics](07-troubleshooting.md) · [SDRplay support FAQ](https://sdrplay.com/support/)

> [!NOTE]
> **Per-application audio output on Debian** <!-- note-silence-has-a-desktop-address -->
>
> A desktop can remember an output choice for an individual application. After headphones are unplugged, a familiar player may use the speakers while the receiver stream remains assigned elsewhere. Start playback before inspecting the routing panel. A stream that is actively producing samples is much easier to identify and move than an idle application.

**Key points · 2.5 Keep a known-good desktop configuration**

- Keep a known-good USB port and sound output in the record.
- Check the same reference channel after a change.

## 2.6 Build a baseline you can read after an update

**Section summary.** A baseline is most useful when both captures use the same commands and workload.

Run these read-only checks in a desktop terminal with the receiver connected. Save the output in your private station notebook. On a systemd installation, the final command shows the local clock, UTC and synchronisation status. If that facility is unavailable, record how you checked the time independently.

```sh
date -u
cat /etc/os-release
dpkg --print-architecture
uname -r
lsusb -t
timedatectl status
```

Add three observations by hand: the SDRconnect version shown by the installed application, the name of the selected sound output, and whether pressing **Play** produced new waterfall lines. Run the same checklist after a change. For example, the same kernel, USB tree and moving waterfall with a newly selected HDMI audio sink makes the output route a better first suspect than the antenna. A changed kernel alongside a disappearing USB entry calls for the kernel journal around the disconnect. [Clock status fields](https://www.freedesktop.org/software/systemd/man/latest/timedatectl.html) · [Fault diagnosis](07-troubleshooting.md)

For a dated USB baseline and a repeatable suspend or recording fault, use [USB, audio and recording faults on Debian](17-debian.md).

> [!NOTE]
> **SDRconnect settings saved by mode** <!-- note-the-application-version-behind-a-control-label -->
>
> The SDRconnect 1.0.9 release notes describe saving filter width and tuning step by mode. When comparing AM and USB, write down the values *after* selecting each mode. On returning to AM, check its restored width. A recalled narrower passband may reduce noise when the propagation conditions have stayed the same. The build number in a release note identifies that document’s example; record what your own application reports. [SDRconnect release history](https://api.sdrplay.com/docs/SDRconnect_Release_Notes.pdf)

**Key points · 2.6 Build a baseline you can read after an update**

- Keep dated files from before and after the update.
- Identify the first difference that can explain the symptom.

**Chapter key points**

- Keep the OS, architecture, kernel and application build with the working configuration.
- A successful sample stream is the starting condition for [learning the receiver controls](03-operation.md).
