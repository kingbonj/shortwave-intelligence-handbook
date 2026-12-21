# Run the listening station on Debian sid

**Start here.** If APT cannot find a package, [check the sid archive for your architecture](#section-1) before [building the missing component from its maintainer’s source](#section-3). If a working receiver broke after an upgrade, [check for a library transition](#section-5).

Start with the receiver you want to use. To hear a first broadcast in SDRconnect, follow the [vendor desktop installation in chapter 02](02-linux.md#section-2). Return here if a package or backend is missing. To open the same receiver in a Soapy application, you also need the vendor API and a bridge built for your installed Soapy ABI. To decode audio from an already working receiver, you can go straight to the [audio routing lab](23-audiodesk.md#section-3).

## Check what your sid machine can install today

**Section summary.** Read the local APT policy before treating a rolling archive snapshot as an installation instruction.

1. Run the following in a terminal. Read the output of the update before relying on any package lookup. A failed mirror refresh can leave yesterday’s package lists in place.

```sh
dpkg --print-architecture
sudo apt update
apt-cache policy
apt-cache policy sdrpp sdrangel gqrx-sdr gnuradio fldigi wsjtx
apt-cache policy soapysdr-tools libsoapysdr-dev libfdk-aac-dev dream python3-sigmf
apt-get -s install sdrpp
```

2. In the policy output, find the Debian archive entry with `a=unstable,n=sid` and your architecture. Under each package, read **Candidate** and the suite beside the version. The simulation on the last line shows what installing one receiver would change. Replace `sdrpp` with the package you intend to install. If APT proposes removing working receiver packages, keep the current station configuration while you investigate the transition.
3. For a missing candidate, check architecture, enabled components and pin priorities. A completely unknown package may produce no policy entry. Compare your result with the [Debian package search](https://packages.debian.org/) and the [unstable archive](https://deb.debian.org/debian/dists/sid/). A package that exists but has temporarily unsatisfiable dependencies often appears on its [Debian Package Tracker](https://tracker.debian.org/) page with migration or build information. **Use repositories for your own suite**. Mixing a stable receiver binary with sid’s Qt, GNU Radio or audio libraries makes failures harder to reproduce.

> [!NOTE]
> **Why Debian unstable keeps the name sid** <!-- note-why-sid-never-graduates -->
>
> Debian codenames come from Toy Story. Sid, the neighbour who breaks toys, lends his name permanently to unstable. Packages move onward towards testing under the project’s migration rules, while the name sid continues to identify the rolling development distribution. Your radio installation notes therefore need a date and actual package versions. “Built on sid” alone cannot reproduce yesterday’s library interfaces. [Debian’s unstable distribution](https://www.debian.org/releases/sid/) · [Debian release names](https://wiki.debian.org/DebianReleases)

**Key points · Check what your sid machine can install today**

- Update the indexes and confirm the sid candidate for your architecture.
- Simulate the proposed install and inspect removals during transitions.

## Choose the installation route by signal path

**Section summary.** Choose the shortest package or vendor route that can accept your signal.

Archive snapshot checked **12 December 2026**, on **amd64 and arm64**. Run the live checks above after a distribution upgrade. An archive entry establishes availability. Installed source modules and an actual device-open test establish hardware support.

| Station job | Sid installation route | First useful observation |
|---|---|---|
| First AM broadcast | Download the matching Linux **SDRconnect** binary from [SDRplay](https://www.sdrplay.com/sdrconnect/). Follow the [vendor install walkthrough](23-audiodesk.md#section-1). | RSP1B is selectable and a tuned AM carrier yields intelligible speech or music. |
| Feed a Soapy receiver | Install `soapysdr-tools libsoapysdr-dev` with APT. Install the [vendor hardware API](https://www.sdrplay.com/hardware-api/), then compile the [upstream bridge](24-iqdesk.md#section-1). Neither SDRplay component was indexed under an SDRplay package name. | A Soapy probe opens the RSP1B and reports an RX channel and supported rates. |
| Gqrx and GNU Radio Companion | `sudo apt install gqrx-sdr gnuradio gr-osmosdr`. Follow [Gqrx tuning](24-iqdesk.md#section-2) or the [GNU Radio recording graph](24-iqdesk.md#section-3). | Hear the reference carrier in Gqrx or see the IQ file grow while the graph runs. |
| SDR++ and SDRangel | `sudo apt install sdrpp sdrangel`. Sid main carried SDR++ revision f10fb98 and SDRangel 8.2.0. Use the [SDR++](24-iqdesk.md#section-5) or [SDRangel](24-iqdesk.md#section-4) file input first. | Loop the supplied 48 kS/s two-tone IQ recording, then demodulate your own captured AM station. Check the source selector separately for live hardware support. |
| Route and inspect audio | On a PipeWire desktop use `pavucontrol`, `pulseaudio-utils`, `wireplumber` and `pipewire-pulse`. Install `audacity` or `vlc` as needed. See the [routing procedure](23-audiodesk.md#section-3). | The receiver’s playback meter and the selected monitor’s recording meter move together. |
| Decode audio modes | `sudo apt install fldigi wsjtx wsjtx-data`. Run the [RTTY test](23-audiodesk.md#section-5) or [FT8 sample decode](23-audiodesk.md#section-6) before switching the decoder to live receiver audio. | Recognisable sample text or decoded FT8 rows before you attempt a weak signal. |
| Decode Digital Radio Mondiale | Standalone Dream was absent. Build [Drm-tools/dream](24-iqdesk.md#section-6) with Qt 5. On sid the FDK AAC development package is in **non-free**. | Dream opens a recorded DRM IQ channel. On a usable broadcast it locks FAC, then displays a service label. |
| Preserve IQ with SigMF metadata | The Python package was absent under `python3-sigmf`. Install in a venv from the maintainer tag as below. | Reopen the recording and recover the expected sample count, rate and RF centre. |

**Dated package cross-check.** On 12 December 2026 the sid amd64 and arm64 indexes both listed fldigi 4.2.13-1, WSJT-X 3.3.0~beta8+dfsg-2 and SDRangel 8.2.0+dfsg-1. Gqrx had the same 2.17.7 upstream version but different binary rebuild suffixes on the two architectures. This is why a build note should include the whole Debian version and architecture. Check the candidate again on the host before installing. [Debian unstable archive](https://deb.debian.org/debian/dists/sid/)

> [!NOTE]
> **Identifying the component that needs rebuilding** <!-- note-the-smallest-build-follows-the-broken-link -->
>
> If the vendor frontend acquires samples and only the Soapy probe fails, rebuilding an audio editor exercises a different path. Draw the working chain and mark the first missing interface. The smallest useful maintainer build is often a module between two already working components. A known file can still exercise the decoder while that interface is repaired.

**Key points · Choose the installation route by signal path**

- Archive availability does not prove a particular optional plugin was built.
- Test file playback, backend enumeration and live tuning as separate stages.

## Build a missing receiver module or decoder

**Section summary.** Build only the missing component against the libraries actually installed on the station.

**SoapySDRPlay3.** Work through the [six bridge steps](24-iqdesk.md#section-1) in order, starting with the vendor runtime and finishing in the terminal where you exported the plugin path. On sid, record the output of `SoapySDRUtil --info` before building. After installation, run it again and find the **sdrplay** factory. Next run `SoapySDRUtil --probe="driver=sdrplay"` with SDRconnect closed. A missing factory points to the module or its shared libraries. A listed factory with no usable device moves the investigation to USB visibility, the API service and receiver ownership. SDRconnect and the hardware API have vendor binary installers. A successful bridge compile still requires a working vendor runtime.

**Dream.** In the active sid source definition, check whether `Components:` includes `non-free` if you choose to use that component. With traditional one-line sources the component belongs on the existing sid repository line. Refresh with `sudo apt update` and confirm `apt-cache policy libfdk-aac-dev` lists a sid candidate. Use the [Dream dependency list, pinned checkout and qmake commands](24-iqdesk.md#section-6). Run the resulting executable from the build directory with its help option first. For reception, feed it a 48 kS/s complex recording of a scheduled DRM broadcast. Speech recorded through the AM audio output cannot recover the original DRM carriers.

**SigMF for Python.** The following builds a wheel from a fixed [maintainer release](https://github.com/sigmf/sigmf-python/tree/v1.14.0). Run the commands together in one shell. The private environment below is the one used by the IQ lab.

```sh
sudo apt install git python3-venv
mkdir -p "$HOME/shortwave-lab"
work=$(mktemp -d "$HOME/shortwave-lab/sigmf-build.XXXXXX")
python3 -m venv "$HOME/shortwave-lab/sigmf-env"
py="$HOME/shortwave-lab/sigmf-env/bin/python"
git clone --branch v1.14.0 --depth 1 https://github.com/sigmf/sigmf-python.git "$work/src" &&
git -C "$work/src" rev-parse HEAD &&
"$py" -m pip wheel --no-deps --wheel-dir "$work/wheels" "$work/src" &&
"$py" -m pip install "$work"/wheels/sigmf-*.whl &&
"$py" -c 'from importlib.metadata import version; import sigmf; print(version("sigmf"))'
```

Expect **1.14.0**. The build and dependency installation need network access. Finish with the [SigMF round trip](24-iqdesk.md#section-7) using your own raw IQ recording. Importing the library verifies installation. **Reading the data back** verifies the file pairing, format and capture metadata.

> [!NOTE]
> **Identifying a source build by its commit** <!-- note-a-branch-name-is-a-moving-target -->
>
> Two builds described as “from main” can contain different source. A release tag gives a useful human name and a commit identifier pins the exact revision. Save both with the compiler and dependency versions. If the build later needs a patch, keep that change alongside the identifier so the actual source remains reconstructable.

**SDR++ starts but the SDRplay source is absent.** First check whether File playback works, then inspect the available source modules. The upstream build table identifies the native module as `sdrplay_source`, its dependency as the SDRplay API and its CMake switch as `OPT_BUILD_SDRPLAY_SOURCE`. A Soapy probe exercises a different backend. If building SDR++ from source, install the vendor runtime and headers for your architecture before configuring. Add `-DOPT_BUILD_SDRPLAY_SOURCE=ON` to the maintainer’s CMake configuration command for the checkout. Read the configure output for missing API files. After building, launch the new binary with its matching modules, stop other receiver clients and check whether SDRplay appears in Source. Start the RSP1B and tune a known broadcast to confirm the module delivers samples. [SDR++ module dependency and build table](https://raw.githubusercontent.com/AlexandreRouma/SDRPlusPlus/master/readme.md) · [Vendor Linux API installer](https://sdrplay.com/hardware-api/)

**Key points · Build a missing receiver module or decoder**

- Keep source revisions and private installation paths with the test log.
- Confirm the device factory or decoder function after compilation.

## Build Gqrx from the maintainer and keep the packaged receiver available

**Section summary.** A private Gqrx build lets you compare maintainer code with the packaged executable under the same conditions.

Use this example when comparing a maintainer release with a packaged build. APT can supply build dependencies even when the receiver binary is temporarily missing for your architecture, provided sid still contains its source package. In a deb822 Debian source definition enable `Types: deb deb-src` on the existing sid stanza. For traditional sources, add the corresponding `deb-src` line using the same mirror, sid suite and components. [Debian source packages and APT](https://www.debian.org/doc/manuals/debian-reference/ch02.en.html)

1. Refresh the source indexes and **simulate the dependency install**. If it resolves cleanly, install the build dependencies.

```sh
sudo apt update
apt-cache showsrc gqrx-sdr
apt-get -s build-dep gqrx-sdr
sudo apt-get build-dep gqrx-sdr
sudo apt install git cmake build-essential
```

2. Build the [maintainer’s Gqrx 2.17.7 source](https://github.com/gqrx-sdr/gqrx/tree/v2.17.7) in a fresh directory. Installing under your home directory lets you choose exactly which executable to launch.

```sh
mkdir -p "$HOME/shortwave-lab"
work=$(mktemp -d "$HOME/shortwave-lab/gqrx-build.XXXXXX")
prefix="$work/install"
git clone --depth 1 --branch v2.17.7 https://github.com/gqrx-sdr/gqrx.git "$work/src" &&
git -C "$work/src" rev-parse HEAD &&
cmake -S "$work/src" -B "$work/build" -DCMAKE_INSTALL_PREFIX="$prefix" &&
cmake --build "$work/build" --parallel 2 &&
cmake --install "$work/build" &&
"$prefix/bin/gqrx"
```

3. Launch from the shell containing your Soapy module path. Use the [Gqrx source selection and AM test](24-iqdesk.md#section-2). Use the same RF frequency, filter and antenna as for SDRconnect, **closing each receiver before opening the other**. Save the private executable’s full path and the printed Git revision with your reception log. Use `/usr/bin/gqrx` to repeat the comparison with the Debian package when installed.
4. For the exact Debian-patched source instead, run `apt-get source gqrx-sdr` as your ordinary user in an empty directory. Inspect `debian/patches/series` if present and `debian/changelog` in the extracted tree. Run `dpkg-buildpackage -b -uc -us` inside that tree to produce local packages in its parent. The [Gqrx package tracker](https://tracker.debian.org/pkg/gqrx-sdr) links Debian revisions, build logs and reported bugs.

> [!NOTE]
> **Two executable files can share one command name**
>
> A local installation can coexist with the packaged Gqrx binary. Which one opens depends on the launcher or shell search path. Start each by its full path for a comparison and record what it reports. This keeps a successful launch of the old receiver from being mistaken for proof that the new build works.

**Key points · Build Gqrx from the maintainer and keep the packaged receiver available**

- Install build dependencies from the matching suite.
- Record which binary launched and retune the same signal for the comparison.

## Recover after a sid library transition

**Section summary.** After a transition, identify the broken library boundary before reinstalling the whole stack.

| Observation | Check | Recovery and proof |
|---|---|---|
| CMake stops at a missing dependency | Read the first missing library or header in the configure output. Check its development package with `apt-cache policy`. | Install the matching sid development package or wait for the dependency transition. Reconfigure in a fresh build directory. |
| Soapy finds other receivers but the SDRplay factory disappeared | Compare the ABI and module paths in `SoapySDRUtil --info` with your last working log. Check the private module path in the current terminal. | Rebuild the bridge against the installed Soapy development library if the ABI changed, export the new module directory, then repeat discovery and probe. |
| A locally built receiver stops launching | Run `ldd` on the trusted local executable and look for **not found**. Check the relevant package and recent upgrades in `/var/log/apt/history.log`. | Start the packaged receiver if installed. Rebuild the private version against current libraries, then repeat file playback and live tuning. |
| Sample file works but live RSP input is missing | Check the app’s source list, then run the independent device probe. A packaged app may omit an optional source plugin. | Use the working IQ file path for playback. For live input, choose an installed frontend with the required backend and verify reception by tuning the same AM programme. |

Keep the OS architecture, package candidates, vendor API version, source commits, Soapy ABI and test recording name with a successful setup. Those details give you a comparison point when an upgrade changes one layer. [Debian unstable release notes and resources](https://www.debian.org/releases/sid/index.en.html) · [SDR++ package](https://packages.debian.org/sid/sdrpp) · [SDRangel package](https://packages.debian.org/sid/sdrangel)

> [!NOTE]
> **Why the rebuild can be smaller than the update**
>
> A library transition can change the interface a locally built module expects while the receiver hardware and saved files remain sound. Recheck the packaged tools and the device probe separately. If the break is confined to one local module, rebuilding that component against the installed headers gives a more informative test than reinstalling the entire station.

**Key points · Recover after a sid library transition**

- Compare the installed ABI and module path with the last working log.
- Retest the original file and hardware workload after rebuilding.

**Chapter key points**

- Record the complete package revision or source commit, local prefix and runtime version.
- After a sid upgrade, retry the same known-good input before rebuilding components.
