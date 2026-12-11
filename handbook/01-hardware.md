# Hardware and assembly

## 1.1 Reference station

The RSP1B is a USB-powered, receive-only radio with a single SMA antenna input. SDRplay specifies continuous tuning from 1 kHz to 2 GHz and a maximum displayed reception span of up to 10 MHz. The GA800 is a compact amplified receiving loop whose advertised coverage is 10 kHz to 159 MHz. The overlap includes the HF band (3–30 MHz); coverage alone does not establish sensitivity or noise performance.

| Item | Function |
| --- | --- |
| SDRplay RSP1B | Converts received radio signals into digital samples |
| GA800 loop and controller | Receives and amplifies radio-frequency signals |
| 50 Ω coaxial connection | Carries RF from the controller output to the receiver |
| BNC female to SMA male adaptor | Connects a male BNC output cable to the RSP1B input |
| USB 2.0 A-to-B data cable | Connects and powers the RSP1B (choose the host-end connector to suit your computer) |
| USB-C charging cable | Charges the GA800 separately |
| Linux computer | Runs receiver software and displays the spectrum |

A suitable ferrite-equipped USB data cable can help reduce conducted interference. Confirm each seller's actual GA800 kit contents before purchasing extra accessories. One distributor lists the BNC–SMA adaptor, two RF output leads, an extension lead and a USB-C charging lead; other product listings give shorter accessory lists.

## 1.2 Connection sequence

```text
GA800 loop → GA800 controller → BNC coax → BNC/SMA adaptor → RSP1B
                                                               │
Linux computer  ←──────────── USB data and power ───────────────┘

GA800 controller ← separate USB-C charging connection (as required)
```

For initial commissioning leave the receiver end of the coax disconnected until you have selected the RSP1B in SDRconnect and confirmed bias-T off. Stop acquisition and disconnect USB power before fitting the SMA plug. With equipment unpowered, attach the loop to its controller according to its supplied instructions. Connect the controller's RF output, not its loop input, to the receiver. Seat the connectors without overtightening them. Connect the USB data cable to the computer after installing the relevant software as directed by SDRplay.

Keep the RSP1B's bias-T disabled for this configuration. The GA800 has its own battery and charging system; do not feed DC into its output unless the specific manufacturer documentation explicitly permits it. Neither device is designed for transmitting. Avoid connection to a transmitting antenna system.

### Two power paths at the desk

![The GA800 controller runs from its battery. USB powers the RSP1B. The coax carries RF towards the RSP1B with receiver bias-T disabled.](../docs/assets/01-hardware.svg)

A bias-T can put DC on the same conductor that carries the incoming radio signal. That is why the power check belongs **before** mating the SMA plug. With the kit unpowered, trace your actual coax from the marked controller output to the receiver end. Compare the controller with the [hardware photographs and manual links](08-reference.md#section-1) if its sockets look alike. Keep the charging lead out of the first listening trial. Reintroducing it later gives you a controlled way to investigate [noise that follows a power supply](11-portable.md#field-diagram).

## 1.3 Indoor placement

Start with the loop near a window, clear of large metal objects, computers, switching supplies and other electronics. Rotate it slowly while observing the desired signal and neighbouring noise floor. A position giving a lower noise floor may be preferable to one producing greater absolute signal strength. Keep the antenna dry; supplier documentation does not rate the GA800 as waterproof.

The GA800 is advertised as tune-free: it does not require the physical resonant-frequency adjustment associated with the GA450. Changing station changes the software tuning. Turning the loop changes how strongly it couples to wanted and unwanted signals. Those two adjustments answer different questions. Its actual sensitivity across the band, USB-powered noise performance and long-term continuous-power behaviour need local validation. Use battery power as an initial noise reference. Do not assume indefinite charging is supported by every hardware revision.

## Sources

- [SDRplay RSP1B product page](https://sdrplay.com/product/rsp1b/)
- [Chelegance GA800 specifications](https://chelegance.com/products/deshibo-ga800-active-loop-antenna/)
- [K-PO GA800 package contents](https://www.k-po.com/product/deshibo-ga-800/)
- [WiMo GA800 specifications and dry-use requirement](https://www.wimo.com/en/ga-800-active-receiving-loop-antenna)

## 1.4 Commission the station in stages

Leave some slack between the desk and the loop. Turning the loop should not twist the RSP1B’s SMA connector. On a shared desk, label the controller-to-receiver lead at both ends. Put the receiver where you can reach the USB plug without pulling the antenna over. Choose a position you can find again and describe it in your notebook.

| Stage | What to establish | What this lets you diagnose later |
| --- | --- | --- |
| Computer alone | Play a local audio file. Record the working output device and comfortable volume. | Silent headphones can be diagnosed before changing RF settings. |
| Receiver on USB | Compare the USB list before and after connection. Open the local device in SDRconnect. | A stable device entry and a running stream are two separate checkpoints. |
| Antenna connected | Check bias-T off, power the GA800 from its charged battery and acquire a known public broadcast. | This becomes the reference for checking subsequent placement or cable changes. |
| Station put away and rebuilt | Stop acquisition, power down and reassemble from your notes. Recall the reference channel during its scheduled window. | A repeatable setup reveals an undocumented adaptor, saved control or power dependency. |

### What to keep with the station

Keep a one-page record of the RF connector chain, host USB port, audio output, Debian version, SDRconnect build and the date of the last successful stream. Add a sketch of the loop showing its plane relative to the window. If the equipment moves, take the record with it. A useful commissioning result is specific enough for a second person to reproduce.

At the end of a session, stop any recording and verify that the file opens. Stop acquisition before unplugging the receiver. Switch off the GA800 and support the adaptor body when undoing the coax. Store the leads so the heavier BNC connector cannot pull sideways on the smaller SMA socket. [Return to the first-broadcast walkthrough](00-first.md)

## 1.5 When touching the cable changes the station

Suppose a weak voice becomes clear when you reach for the controller. There are at least three plausible explanations: your body changed the local electrical environment, the lead moved relative to a noise source, or a connector is intermittent. Leaving your hand on the box gives no way to choose among them.

1. Put the loop on a marked spot, listen hands-off, then bring a hand near the controller without touching it. Return to the initial position. A repeatable change without contact points towards coupling.
2. With the SMA junction supported and stationary, move a loose section of coax a small distance away from the laptop power lead. If the noise pattern changes repeatedly, preserve the quieter cable route and photograph it.
3. If ordinary cable movement causes abrupt loss of the whole band, stop acquisition and remove USB power. Inspect the BNC lock and SMA mating surfaces. Substitute one known-good lead or adaptor at a time. A changed noise floor after touching a connector is insufficient evidence of an internal receiver fault.

For a room survey, record the controller position and coax route alongside loop orientation. Two drawings of the same loop can describe quite different receiving stations if one has the lead draped over a charger.

For a controlled comparison between rooms, follow the [portable station field procedure](11-portable.md).
