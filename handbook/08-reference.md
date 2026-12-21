# Official documents and glossary

**Start here.** To identify a lead for the loop, [check the GA800 product documents](#section-1). After a receiver update, [find the maintainer’s release notes](#section-6). For an unfamiliar term at the dial, [open the glossary](#section-5).

For a package-by-package lookup, open the [software directory and official project links](22-software.md).

## 8.1 GA800 antenna and controller

**Section summary.** Use the GA800 photographs and leaflet to match ports and controls to your revision.

| When you need to… | Open this source | What to check |
| --- | --- | --- |
| Identify the loop, controller and leads | [Chelegance DESHIBO GA800 product record](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/) | Compare the model, product photographs, advertised coverage and packing list with your own unit. |
| Assemble the loop and controller | [Passion Radio illustrated GA800 guide (PDF)](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608) | This leaflet specifies 2–30 MHz. Chelegance advertises 10 kHz–159 MHz. Match the controller and battery instructions to the leaflet supplied with your unit. |
| Identify the coax leads before connecting | [Chelegance controller and cable photograph](https://chelegance.com/wp-content/uploads/2022/06/deshibo-ga800-active-loop-antenna-controller-and-cables.webp) | Look for the bayonet collar on the BNC lead and distinguish it from the 3.5 mm plug. Check the adaptor in your own kit. |
| Check controller power and impedance | [Chelegance controller specification photograph](https://chelegance.com/wp-content/uploads/2022/06/deshibo-ga800-active-loop-antenna-controller-interface-e1793159944835.webp) | The pictured version specifies a 50 Ω interface, internal rechargeable cell and USB-C charging. Its maximum gain figure is a supplier specification. |
| Set the loop away from the desk | [Chelegance remote-placement illustration](https://chelegance.com/wp-content/uploads/2022/06/deshibo-ga800-active-loop-antenna-remote-placement.webp) | Compare the separated loop and controller arrangement with the direct-mount option. |

Chelegance provides a GA800 product page and assembly illustrations. A separate manufacturer-issued GA800 manual could not be verified. Use the **leaflet supplied with your revision** for switch markings and charging indications. The GA450 is a different model. For kit variations, [K-PO’s listing](https://www.k-po.com/product/deshibo-ga-800/) and [WiMo’s listing](https://www.wimo.com/en/ga-800-active-receiving-loop-antenna) are distributor references.

> [!NOTE]
> **Models can share a product photograph**
>
> A single sales page may show several cables or mounting arrangements together. The useful comparison begins with your actual controller markings and the supplied leaflet. Photograph the labelled connector face before fitting the leads. A later owner can use that view to match the correct drawing even if the product page or supplied accessories change. [GA800 illustrated guide](https://www.passion-radio.com/index.php?controller=attachment&id_attachment=1608)

**Key points · 8.1 GA800 antenna and controller**

- Verify the radio output by marking, not connector appearance.
- Charge according to the supplied leaflet and compare the distributor assembly drawing.

## 8.2 RSP1B and SDRconnect

**Section summary.** Start with the RSP1B datasheet for limits and the SDRconnect release notes for controls.

| Document | Operator’s use |
| --- | --- |
| [SDRplay RSP1B product and getting-started instructions](https://sdrplay.com/product/rsp1b/) | Identify the SMA antenna input, USB connection and first-launch sequence. |
| [RSP1B datasheet, PDF, January 2024 v1.0](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf) | Read page 1 for operating features and page 2 for receiver specifications. Refer here for input limits, power and filter details before attaching other equipment. |
| [SDRconnect downloads and platform requirements](https://sdrplay.com/sdrconnect/) | Select Linux, check supported distributions and follow the current installation method. |
| [SDRconnect release notes, PDF](https://sdrplay.com/wp-content/uploads/2026/04/SDRconnect_Release_Notes-1.pdf) | The receiver map uses 1.0.12 build 136f71c1e. Compare your title bar with the release heading. The download page links the current revision. |
| [SDRconnect Linux installer source](https://www.sdrplay.com/software/install.sh) | Inspect supported architectures, dependency handling, installation paths and device-access rules. |
| [Noise blanking and noise reduction application note, PDF](https://api.sdrplay.com/docs/SDRconnectNBNRappnote.pdf) | Compare the tools for short impulses and background noise. Listen for speech distortion as processing increases. |
| [Hardware API](https://sdrplay.com/hardware-api/) and [SDRconnect WebSocket API](https://sdrplay.com/websocket-api/) | Choose between direct receiver integration and control of an SDRconnect session. Check the documentation for the installed version. |

> [!NOTE]
> **Matching SDRplay documentation to the receiver model** <!-- note-the-model-suffix-earns-its-place-in-a-citation -->
>
> An SDRplay software guide may cover several receiver models and illustrate connectors from only one. Use the RSP1B datasheet for connector locations and the guide for your software release for control settings. Check the model printed on a drawing before using it to identify a socket. [SDRplay RSP1B documentation](https://sdrplay.com/product/rsp1b/)

**Key points · 8.2 RSP1B and SDRconnect**

- A datasheet describes the receiver; application menus depend on the installed build.
- Check bias-T again when switching frontends.

## 8.3 Debian Linux

**Section summary.** Match Debian references to your suite, architecture and installed package version.

| Official resource | When to use it |
| --- | --- |
| [Debian downloads and installation manuals](https://www.debian.org/distrib/) | Choose the image and installation guide for the host architecture, and verify installation media. |
| [*Debian Reference*](https://www.debian.org/doc/manuals/debian-reference/) | Look up shell basics, administrator access, package management and diagnostic commands. |
| [Debian package search](https://packages.debian.org/) | Look up a dependency for your release and architecture after an installer error. |
| [Debian usbutils package](https://packages.debian.org/trixie/usbutils) | Identifies the package that supplies the USB enumeration tool used in this handbook. The linked entry is for Debian 13 (trixie). |

> [!NOTE]
> **Matching a command option to the installed version** <!-- note-the-manual-on-the-machine-has-a-date -->
>
> A web manual often follows the latest software. The local man page usually belongs to the package installed on the machine. Compare the package version first when an option in an online example is rejected. The local page describes what you can try today, while the release history can explain when the newer option appeared. [*Debian Reference*](https://www.debian.org/doc/manuals/debian-reference/)

**Key points · 8.3 Debian Linux**

- Use the package tracker for source history and the local man page for installed options.
- Record whether the software came from APT, a vendor binary or source.

## 8.4 Broadcast schedules and UK references

**Section summary.** Use the broadcaster’s schedule for time, frequency and mode. For UK reception and disclosure rules, consult the linked legislation and Ofcom guidance.

A schedule identifies a *planned transmission*. Use the edition covering the listening date and check your UTC clock. The [Radio Romania International winter 2026–27 schedule](https://www.rri.ro/fr/info-utiles/frequences/horaires-et-frequences-de-rri-pour-lhiver-2026-2027-id1073365.html) supplies the French-service example in the walkthrough. For the historical material, [Priyom](https://priyom.org/number-stations/station-schedule) is an independent research source.

For UK reception rules consult [Ofcom’s radio equipment guidance](https://www.ofcom.org.uk/spectrum/radio-equipment/radio-spectrum-and-the-law) and [section 48 of the Wireless Telegraphy Act 2006](https://www.legislation.gov.uk/ukpga/2006/36/section/48). For other countries use the local regulator.

> [!NOTE]
> **Sources for schedules, reception reports and regulations** <!-- note-two-kinds-of-authority-on-the-same-desk -->
>
> A broadcaster is a good source for its intended programme and time. A regulator is the appropriate source for a legal question in its jurisdiction. A listener’s log contributes a third kind of evidence, the sound received at one place. Write which kind of question you were answering beside a saved link so a future reader can follow it.

**Key points · 8.4 Broadcast schedules and UK references**

- Use the broadcaster to check the scheduled slot and mode.
- Check reception and disclosure rules separately for your jurisdiction.

## 8.5 Glossary

**Section summary.** Translate each new term into something you can identify in the receive chain.

| Term | Meaning at the receiver |
| --- | --- |
| **ADC** | Analogue-to-digital converter. Its sampling and input range constrain what the software can recover. |
| **AGC** | Automatic gain control. It reduces level changes and can mask differences in loudness during comparisons. |
| **AM / SAM** | Amplitude modulation / synchronous AM detection. SAM uses a locally recovered carrier reference. |
| **Bandwidth** | Width of a frequency interval. State whether it is capture bandwidth, demodulator width or audio bandwidth. |
| **Bias-T** | Adds DC to the RF coax. **Leave it off** when connecting the battery-powered GA800 output. |
| **Carrier** | The central RF component of a conventional AM broadcast. Programme information occupies sidebands. |
| **CW** | Continuous wave. Keying a carrier produces Morse signals which a receiver can render as an audible tone. |
| **dB / dBFS** | A ratio on a logarithmic scale / level referenced to digital full scale. |
| **DRM** | Digital Radio Mondiale. Digital broadcast modulation requiring a compatible decoder. |
| **FFT** | Fast Fourier transform, used to estimate the frequency content of a block of samples. |
| **HF / RF** | High frequency (3–30 MHz) / radio frequency. |
| **IQ** | In-phase and quadrature sample pairs representing a captured frequency span. |
| **LSB / USB** | Lower / upper sideband. In cabling instructions USB means Universal Serial Bus. |
| **Notch / passband** | A rejected frequency region / the region a filter passes. |
| **SNR** | Signal-to-noise ratio, meaningful when its measurement bandwidth is known. |
| **SDR** | Software-defined radio. Here the computer selects and demodulates signals from the receiver’s samples. |
| **Squelch** | Mutes audio below a threshold. Disable it when looking for a weak first broadcast. |
| **UTC** | Coordinated Universal Time. Record the UTC date as well as the hour near midnight. |
| **VFO** | Variable frequency oscillator. In the application its tuned frequency identifies the channel you are listening to. |
| **Waterfall** | Successive spectra arranged in time. Each new line shows that another display interval has elapsed. |

**Checking the documents against your station.** Match the GA800 markings to the leaflet supplied with your kit. For the RSP1B on Debian sid, note your kernel, API and receiver application versions when you first tune, record and replay a programme. That record tells you which combination worked on your hardware. The Debian procedures in this handbook have not been tested on a physical GA800/RSP1B station.

> [!NOTE]
> **A decibel needs a reference**
>
> A 6 dB change describes a ratio, whereas a reading in dBm refers power to one milliwatt. A graph normalised to its own highest peak can label that peak 0 dB even when the absolute input power is unknown. The small print on the vertical axis determines which comparisons survive between two screenshots. [PySDR on the frequency domain](https://pysdr.org/content/frequency_domain)

**Key points · 8.5 Glossary**

- Distinguish RF frequency, sampled bandwidth and demodulated audio.
- Keep DC supply, gain and listening volume as separate concepts.

## 8.6 Manuals, repairs and software updates

**Section summary.** Use release notes to decide what a patch can change and a baseline to check the result.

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

> [!NOTE]
> **Sources for connector limits, software changes and schedules** <!-- note-an-old-guide-can-explain-a-new-problem -->
>
> For connector limits use the model-specific datasheet. For software behaviour use release notes matching the installed build. For a broadcast use the current broadcaster notice; use a monitoring log for evidence of what someone actually heard. Keep the page title, revision or season and retrieval date. A retailer’s packing list can settle whether an adaptor was advertised in a particular bundle but cannot establish a receiver’s safe input level.

**Key points · 8.6 Manuals, repairs and software updates**

- Record the working configuration before an update.
- Test one previously successful reception or replay afterwards.

## 8.7 Dial-side conversions

**Section summary.** Changing units should leave the physical signal unchanged.

| At the desk | Calculation | Worked result |
| --- | --- | --- |
| A broadcaster lists 7375 kHz, but the dial shows Hz | Multiply kHz by 1000 | 7,375,000 Hz, or 7.375 MHz |
| A band is named in metres | Approximate wavelength in metres = 300 / frequency in MHz | 6 MHz corresponds to about 50 m |
| A symmetric AM width is marked 6 kHz | Place half the total width each side of the carrier | At 7375 kHz the nominal edges are 7372 and 7378 kHz |
| The two FFT peaks are several bins apart | Bin spacing = effective complex sample rate / FFT length | 48,000 / 8192 ≈ 5.86 Hz per bin |
| A calibrated 10 MHz reference appears 20 Hz high | Apparent ppm = offset in Hz × 1,000,000 / nominal Hz | +2 ppm before allowing for uncertainty |
| The recorder reports pairs/s | Bytes/s = pairs/s × bytes per I/Q pair | 2 million pairs/s × 4 bytes = 8 MB/s |
| A listening slot is 01:00 on Saturday in Japan | Subtract nine hours and adjust the date | 16:00 UTC on Friday |

**Reading a level.** dBm expresses power relative to *one milliwatt*; 0 dBm is 1 mW. dBFS expresses level relative to a *digital full-scale reference*. A dB value on its own expresses a *ratio*. Record the unit shown on the actual display. A numerical conversion from dBFS to antenna-input dBm requires the applicable calibration and receiver settings. [RSP1B datasheet](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf) · [Measurement procedures](09-lab.md)

> [!NOTE]
> **Converting MHz to kHz** <!-- note-a-factor-of-a-thousand-hiding-in-plain-sight -->
>
> An entry of 7.375 in a field expecting kilohertz describes a frequency a thousand times lower than 7.375 MHz. The decimal point looks reasonable in both places. Keep the written source unit next to the original value and make the conversion once when transferring it to the control or log.

### One dial reading in three units

**Section summary.** Check that the written unit and the receiver display describe the same channel.

![The same frequency reads 7.375 MHz, 7 375 kHz or 7 375 000 Hz.](../docs/assets/08-reference.svg)

**Figure reading.** Read down from 7.375 MHz to 7,375 kHz to 7,375,000 Hz. All three entries name the same dial setting. Before entering a schedule frequency, match its unit to the unit beside the receiver control.

Read the unit printed *beside* the digits before moving the dial. In a schedule expressed in kHz, the entry 7375 calls for 7.375 MHz on a MHz display. A 5 kHz step from there goes to 7.380 MHz. If you moved to 7.425 MHz instead, you changed by 50 kHz and may have crossed several channels. This is a convenient scale check on an unfamiliar tuning control. Keep the source’s original unit in your log and enter the [detector width separately](13-passband.md#field-diagram). Both fields can be written in kHz but describe different quantities.

**Key points · One dial reading in three units**

- 1000 Hz equals 1 kHz.
- 7.375 MHz and 7375 kHz identify the same RF frequency.

**Key points · 8.7 Dial-side conversions**

- Divide kHz by 1000 to get MHz.
- A filter specified as total width extends half that distance either side when centred.

## 8.8 Choose a reference for a receiver or propagation question

**Section summary.** Pick a question you can test at the desk. Each reading below gives you a particular page, observation or catalogue entry to bring back to the receiver.

| At the desk | Read next | Bring back to the log |
| --- | --- | --- |
| Why did a wider waterfall make a weak station harder to resolve? | [SDRplay’s RSP1B datasheet, page 2](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf#page=2). Compare the converter specification with the [two-carrier experiment](09-lab.md). | Record sample rate and FFT length. Predict the change in bin spacing before changing either. |
| Why did yesterday’s frequency fall silent at noon? | [NOAA’s radio blackout explanation](https://www.spaceweather.gov/phenomena/solar-flares-radio-blackouts). Locate the sunlit portion of the path and compare the event timing with your [path log](12-paths.md). | Keep the UTC interval and the result on a second band. An event on the same day is weak evidence by itself. |
| How can two stations announce UTC on the same channel? | [NIST broadcast FAQ](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv/nist-radio-broadcasts-frequently). Look up the order of the voice announcements. | Sketch the last seconds of a minute and mark which voice, if any, you recognised. |
| What can a recording tell me about a clandestine broadcaster? | [Radio Venceremos collection guide, University of Texas](https://archives.lib.utexas.edu/repositories/5/resources/263). Read the scope and provenance, then compare the [archive exercise](20-archives.md). | Record the collection identifier and the source of the date. Keep an audible cue alongside the catalogue attribution. |
| Which change in sid could explain a new failure? | [Debian Package Tracker](https://tracker.debian.org/). Search for the source package and open its changelog. Compare the version with your [host record](25-sid.md). | Write down the installed version, the last working one, and a test that exercises the affected component. |

> [!NOTE]
> **Timekeeping and distribution of the Greenwich pips** <!-- note-why-a-time-service-diagram-belongs-in-a-radio-library -->
>
> The Greenwich six-pip broadcast began in February 1924. The Observatory’s contemporary account distinguishes the equipment that established time from the circuits that distributed it to the BBC. Read that distinction into a present-day timing diagram. A station can keep excellent time while a particular route to a listener adds delay. Record the timing standard and the delays along the distribution path separately. [Greenwich Time Department account](https://www.royalobservatorygreenwich.org/articles.php?article=1286)

**Key points · Choose a reference for a receiver or propagation question**

- Use a model specification for electrical limits, a dated schedule for plans and an observation log for reception.
- Keep the document version or archive identifier with the observation so another reader can retrace it.

## 8.9 Hardware manuals and software guides

**Section summary.** Choose the document for the equipment model, application and interface you are using. PDF version labels identify the edition linked here.

**SDRplay RSP1B**

| Document | When to use it |
| --- | --- |
| [RSP1B datasheet](https://sdrplay.com/wp-content/uploads/2026/06/RSP1B_Datasheet.pdf) | Check input limits, preselector ranges and ADC resolution for the selected sample rate. |
| [RSP1B getting started](https://sdrplay.com/product/rsp1b/) | Identify the SMA antenna socket and USB connection before starting acquisition. |
| [RSP1B product flyer](https://sdrplay.com/wp-content/uploads/2026/03/SDRplay-nRSP1b-Marketing-Flier-R1P2.pdf) | Use the photographs to identify the receiver and its USB port. |
| [RSP1B declaration of conformity](https://sdrplay.com/wp-content/uploads/2026/03/SDRplay-RSP1B-Declaration-of-Conformity.pdf) | Consult the manufacturer’s signed declaration for this model. |
| [RSP1A and SDRuno newcomers guide](https://api.sdrplay.com/wp-content/uploads/2019/01/NewcomersGuideto-SDRplay.pdf) | Historical Windows walkthrough for the earlier RSP1A. Use the RSP1B setup procedure for this station. |

**DESHIBO GA800**

| Document | When to use it |
| --- | --- |
| [DESHIBO GA800 instruction sheet · Deltron copy](https://www.deltron.nl/cdn/shop/files/Deshibo_GA-800.pdf?v=12549481100541645324) | Page 1 shows direct and feeder connections. Page 2 identifies the 260 mm loop, USB-C charging and the specified 5 V / 1 A supply. Match the controller to the drawing. |
| [Chelegance GA800 description and FAQ](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/) | Compare the parts supplied, placement options and frequency range with the instruction sheet. |
| [GOOZEEZOO GA800 operating guidance](https://www.goozeezoo.net/products/goozeezoo-ga800-active-loop-antenna-10khz-159mhz-no-tuning-shortwave-radio-receiving-antenna) | Compare the illustrated controller with your unit before following its operating guidance. |
| [Distributor GA800 product sheet](https://shopwired-business-files.s3.eu-west-1.amazonaws.com/7/226987/product-pdfs/product-13838069.pdf?v=1741960191) | Use the seller’s equipment description to identify the advertised kit. |

**SDRconnect**

| Document | When to use it |
| --- | --- |
| [SDRconnect installation](https://sdrplay.com/sdrconnect/) | Select the Linux build for your processor and check the vendor’s setup instructions. |
| [SDRconnect 1.0.12 release notes](https://sdrplay.com/wp-content/uploads/2026/04/SDRconnect_Release_Notes-1.pdf) | Check the installed version before following a menu path. |
| [Noise blanking and noise reduction](https://api.sdrplay.com/docs/SDRconnectNBNRappnote.pdf) | Compare the blanker on impulsive noise and noise reduction on steady background noise. Keep the frequency and filter width fixed. |
| [SDRplay support FAQ](https://sdrplay.com/support/) | Look up device detection and installation symptoms before changing packages. |
| [SDRconnect WebSocket API 1.0.4](https://sdrplay.com/wp-content/uploads/2026/04/SDRconnect_WebSocket_API.pdf) | Check event names, property types and sample framing for a client connected to SDRconnect. |
| [SDRconnect WebSocket examples](https://sdrplay.com/websocket-api/) | Find maintained client examples and compare them with the API version in use. |
| [Node-RED module example](https://sdrplay.com/wp-content/uploads/2026/04/NodeRed_Module_Example.pdf) | Follow the four-page example when configuring a Node-RED flow for SDRconnect. |

**SDR++ and the hardware API**

| Document | When to use it |
| --- | --- |
| [SDR++ user guide](https://www.sdrpp.org/manual.pdf) | This 77-page guide covers SDR++ through version 1.1 (December 2022). Use it for the source selector, VFO and demodulator controls. |
| [SDR++ upstream README](https://raw.githubusercontent.com/AlexandreRouma/SDRPlusPlus/master/readme.md) | Use the current Linux build and installation instructions alongside the older guide. |
| [SDRplay hardware API installation](https://sdrplay.com/hardware-api/) | Install the vendor runtime required by compatible third-party receiver backends. |
| [SDRplay hardware API specification 3.15](https://sdrplay.com/wp-content/uploads/2026/04/SDRplay_API_Specification_v3.15.pdf) | Look up device selection, stream callbacks and sample formats when working directly with the receiver. |

> [!NOTE]
> **Identifying the GA800 instruction sheet**
>
> The two-page DESHIBO sheet hosted by Deltron specifies a 260 mm loop and 10 kHz to 159 MHz. The Passion Radio leaflet linked in section 8.1 specifies 2 to 30 MHz. Before applying charging or placement instructions, compare the controller, connector drawing and supply rating with your kit.

**Key points · Hardware manuals and software guides**

- Match the receiver model and application version before using a control diagram.
- Use the hardware API for a receiver backend and the WebSocket specification for a client of SDRconnect.

**Chapter key points**

- Write down the model or build that a quoted value applies to.
- Keep the unit beside each dial reading. A schedule entry of 7375 kHz is 7.375 MHz on the receiver.
