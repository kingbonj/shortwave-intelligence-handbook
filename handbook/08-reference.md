# Official documents and glossary

For a package-by-package lookup, open the [software directory and official project links](22-software.md).

## 8.1 GA800 antenna and controller

| When you need to… | Open this source | What to check |
| --- | --- | --- |
| Identify the loop, controller and leads | [Chelegance DESHIBO GA800 product record](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/) | Compare the model, product photographs, advertised coverage and packing list with your own unit. |
| Assemble the loop and controller | [Passion Radio illustrated GA800 guide (PDF)](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608) | Compare your loop base and control box with the assembly drawing. Use your unit’s leaflet for its charge indicator. |
| Identify the coax leads before connecting | [Chelegance controller and cable photograph](https://chelegance.com/wp-content/uploads/2022/06/deshibo-ga800-active-loop-antenna-controller-and-cables.webp) | Look for the bayonet collar on the BNC lead and distinguish it from the 3.5 mm plug. Check the adaptor in your own kit. |
| Check controller power and impedance | [Chelegance controller specification photograph](https://chelegance.com/wp-content/uploads/2022/06/deshibo-ga800-active-loop-antenna-controller-interface-e1793159944835.webp) | The pictured version specifies a 50 Ω interface, internal rechargeable cell and USB-C charging. Its maximum gain figure is a supplier specification. |
| Set the loop away from the desk | [Chelegance remote-placement illustration](https://chelegance.com/wp-content/uploads/2022/06/deshibo-ga800-active-loop-antenna-remote-placement.webp) | Compare the separated loop and controller arrangement with the direct-mount option. |

The official GA800 materials located for this edition are the product record and manufacturer illustrations. A separately downloadable manufacturer-issued GA800 instruction manual could not be verified. Use the leaflet supplied with your revision for switch markings and charging indications. The GA450 is a different model. For kit variations, [K-PO’s listing](https://www.k-po.com/product/deshibo-ga-800/) and [WiMo’s listing](https://www.wimo.com/en/ga-800-active-receiving-loop-antenna) are distributor references.

## 8.2 RSP1B and SDRconnect

| Document | Operator’s use |
| --- | --- |
| [SDRplay RSP1B product and getting-started instructions](https://sdrplay.com/product/rsp1b/) | Identify the SMA antenna input, USB connection and first-launch sequence. |
| [RSP1B datasheet, PDF, January 2024 v1.0](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf) | Read page 1 for operating features and page 2 for receiver specifications. Refer here for input limits, power and filter details before attaching other equipment. |
| [SDRconnect downloads and platform requirements](https://sdrplay.com/sdrconnect/) | Select Linux, check supported distributions and follow the current installation method. |
| [SDRconnect release notes, PDF](https://sdrplay.com/wp-content/uploads/2026/04/SDRconnect_Release_Notes-1.pdf) | Search for your build, RSP1B, Linux and the feature or symptom in question. The download page links the current revision. |
| [SDRconnect Linux installer source](https://www.sdrplay.com/software/install.sh) | Inspect supported architectures, dependency handling, installation paths and device-access rules. |
| [Noise blanking and noise reduction application note, PDF](https://api.sdrplay.com/docs/SDRconnectNBNRappnote.pdf) | Compare the tools for short impulses and background noise. Listen for speech distortion as processing increases. |
| [Hardware API](https://sdrplay.com/hardware-api/) and [SDRconnect WebSocket API](https://sdrplay.com/websocket-api/) | Choose between direct receiver integration and control of an SDRconnect session. Check the documentation for the installed version. |

## 8.3 Debian Linux

| Official resource | When to use it |
| --- | --- |
| [Debian downloads and installation manuals](https://www.debian.org/distrib/) | Choose the image and installation guide for the host architecture, and verify installation media. |
| [Debian Reference](https://www.debian.org/doc/manuals/debian-reference/) | Look up shell basics, administrator access, package management and diagnostic commands. |
| [Debian package search](https://packages.debian.org/) | Look up a dependency for your release and architecture after an installer error. |
| [Debian usbutils package](https://packages.debian.org/trixie/usbutils) | Identifies the package that supplies the USB enumeration tool used in this handbook. The linked entry is for Debian 13 (trixie). |

## 8.4 Broadcast schedules and UK references

A schedule identifies a planned transmission. Use the edition covering the listening date and check your UTC clock. The [Radio Romania International winter 2026–27 schedule](https://www.rri.ro/fr/info-utiles/frequences/horaires-et-frequences-de-rri-pour-lhiver-2026-2027-id1073365.html) supplies the French-service example in the walkthrough. For the historical material, [Priyom](https://priyom.org/number-stations/station-schedule) is an independent research source.

For UK reception rules consult [Ofcom’s radio equipment guidance](https://www.ofcom.org.uk/spectrum/radio-equipment/radio-spectrum-and-the-law) and [section 48 of the Wireless Telegraphy Act 2006](https://www.legislation.gov.uk/ukpga/2006/36/section/48). For other countries use the local regulator.

## 8.5 Glossary

| Term | Meaning at the receiver |
| --- | --- |
| ADC | Analogue-to-digital converter. Its sampling and input range constrain what the software can recover. |
| AGC | Automatic gain control. It reduces level changes and can mask differences in loudness during comparisons. |
| AM / SAM | Amplitude modulation / synchronous AM detection. SAM uses a locally recovered carrier reference. |
| Bandwidth | Width of a frequency interval. State whether it is capture bandwidth, demodulator width or audio bandwidth. |
| Bias-T | Adds DC to the RF coax. Leave it off when connecting the battery-powered GA800 output. |
| Carrier | The central RF component of a conventional AM broadcast. Programme information occupies sidebands. |
| CW | Continuous wave. Keying a carrier produces Morse signals which a receiver can render as an audible tone. |
| dB / dBFS | A ratio on a logarithmic scale / level referenced to digital full scale. |
| DRM | Digital Radio Mondiale. Digital broadcast modulation requiring a compatible decoder. |
| FFT | Fast Fourier transform, used to estimate the frequency content of a block of samples. |
| HF / RF | High frequency (3–30 MHz) / radio frequency. |
| IQ | In-phase and quadrature sample pairs representing a captured frequency span. |
| LSB / USB | Lower / upper sideband. In cabling instructions USB means Universal Serial Bus. |
| Notch / passband | A rejected frequency region / the region a filter passes. |
| SNR | Signal-to-noise ratio, meaningful when its measurement bandwidth is known. |
| SDR | Software-defined radio. Here the computer selects and demodulates signals from the receiver’s samples. |
| Squelch | Mutes audio below a threshold. Disable it when looking for a weak first broadcast. |
| UTC | Coordinated Universal Time. Record the UTC date as well as the hour near midnight. |
| VFO | Variable frequency oscillator. In the application its tuned frequency identifies the channel you are listening to. |
| Waterfall | Successive spectra arranged in time. Each new line shows that another display interval has elapsed. |

Sources reviewed 11 December 2026. Hardware specifications and package lists describe the linked versions. The worked exercises are operating procedures awaiting a local station log.

## 8.6 Manuals, repairs and software updates

| Component | Official maintainer material | How to use it |
| --- | --- | --- |
| DESHIBO GA800 controller and loop | [Chelegance GA800 resources](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/) · [support](https://chelegance.com/support/) · [contact](https://chelegance.com/contact/) | Chelegance’s resources listing describes the user manual as under development. For a revision-specific leaflet or service query, supply the model, seller and controller markings to Chelegance. The manufacturer’s product photographs above help identify the leads. |
| RSP1B hardware | [RSP1B datasheet](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf) · [manufacturer FAQ](https://sdrplay.com/support/) · [repair centres](https://sdrplay.com/device-repairs/) | Use the datasheet for electrical limits and the FAQ for device detection. For suspected hardware damage follow the manufacturer’s repair route. A component-level service manual could not be verified. |
| SDRconnect desktop | [Current Linux release and installer](https://sdrplay.com/sdrconnect/) · [release notes](https://sdrplay.com/wp-content/uploads/2026/04/SDRconnect_Release_Notes-1.pdf) | Compare your installed build with the release page and search the notes for the symptom. Record both the version and the build where supplied. Use the release page to find newer notes if the PDF moves. |
| Third-party applications using the hardware API | [Current hardware API downloads](https://sdrplay.com/hardware-api/) · [API specification v3.15, PDF](https://sdrplay.com/wp-content/uploads/2026/04/SDRplay_API_Specification_v3.15.pdf) | Match the application’s required API version and processor architecture. The specification is versioned, while the downloads page tracks later releases. |
| Debian system packages | [Security advisories](https://www.debian.org/security/) · [stable errata and point releases](https://www.debian.org/releases/stable/errata) · [package tracker](https://tracker.debian.org/) | Match the advisory to the installed Debian release and package version. Follow a package’s changelog to see which fix entered which release. |
| Warranty or repeatable receiver fault | [SDRplay support](https://sdrplay.com/support/) · [ticket portal](https://sdrplay.com/tickets) | Include model, OS, architecture, software build, exact symptom and results of a USB cable/port comparison. Keep serial numbers out of public logs. |

**After an update.** Save the old working settings and version first. Restart the same local receiver, confirm bias-T off, tune a familiar public AM broadcast and check both stream and sound. If recording matters, save and replay a brief authorised clip. Record which test failed before changing another component. [Debian setup and diagnostics](02-linux.md) · [First-broadcast test](00-first.md)

For dated monitoring reports, archives and current signal schedules, use the [numbers-station and clandestine-radio directory](05-signals.md).

## 8.7 Dial-side conversions

| At the desk | Calculation | Worked result |
| --- | --- | --- |
| A broadcaster lists 7375 kHz, but the dial shows Hz | Multiply kHz by 1000 | 7,375,000 Hz, or 7.375 MHz |
| A band is named in metres | Approximate wavelength in metres = 300 / frequency in MHz | 6 MHz corresponds to about 50 m |
| A symmetric AM width is marked 6 kHz | Place half the total width each side of the carrier | At 7375 kHz the nominal edges are 7372 and 7378 kHz |
| The two FFT peaks are several bins apart | Bin spacing = effective complex sample rate / FFT length | 48,000 / 8192 ≈ 5.86 Hz per bin |
| A calibrated 10 MHz reference appears 20 Hz high | Apparent ppm = offset in Hz × 1,000,000 / nominal Hz | +2 ppm before allowing for uncertainty |
| The recorder reports pairs/s | Bytes/s = pairs/s × bytes per I/Q pair | 2 million pairs/s × 4 bytes = 8 MB/s |
| A listening slot is 01:00 on Saturday in Japan | Subtract nine hours and adjust the date | 16:00 UTC on Friday |

**Reading a level.** dBm expresses power relative to one milliwatt; 0 dBm is 1 mW. dBFS expresses level relative to a digital full-scale reference. A dB value on its own expresses a ratio. Record the unit shown on the actual display. A numerical conversion from dBFS to antenna-input dBm requires the applicable calibration and receiver settings. [RSP1B datasheet](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf) · [Measurement procedures](09-lab.md)

### One dial reading in three units

![The same frequency reads 7.375 MHz, 7 375 kHz or 7 375 000 Hz.](../docs/assets/08-reference.svg)

Read the unit printed **beside** the digits before moving the dial. In a schedule expressed in kHz, the entry 7375 calls for 7.375 MHz on a MHz display. A 5 kHz step from there goes to 7.380 MHz. If you moved to 7.425 MHz instead, you changed by 50 kHz and may have crossed several channels. This is a convenient scale check on an unfamiliar tuning control. Keep the source’s original unit in your log and enter the [detector width separately](13-passband.md#field-diagram). Both fields can be written in kHz but describe different quantities.
