# Official documents and glossary

## 8.1 GA800 antenna and controller

| When you need to… | Open this source | What to check |
| --- | --- | --- |
| Identify the loop, controller and leads | [Chelegance DESHIBO GA800 product record](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/) | Compare the model, product photographs, advertised coverage and packing list with your own unit. |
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
