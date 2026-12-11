# Debian Linux setup

## 2.1 Choose a supported path

SDRconnect is the primary software in this handbook. At the December 2026 source check, SDRplay described it as 64-bit software and officially tested Linux on Ubuntu LTS releases through 24.04 LTS. This does not mean that other distributions cannot work; it means that compatibility with them must be established separately.

Download the installer for the correct architecture from the manufacturer. Read the current instructions and release notes before executing it. Do not reuse installation commands from unrelated RTL-SDR tutorials. SDRplay provides its own software and hardware API; a separate API installation is only needed when the selected application requires it. Follow that application's documentation.

## 2.2 Inspect the host

On Debian, record the release, kernel and package architecture before choosing an installer. If the shell cannot find `lsusb`, install Debian’s `usbutils` package with `apt install usbutils` from an administrator shell. Run the following checks as your usual desktop user.

```sh
dpkg --print-architecture
uname -m
uname -r
cat /etc/os-release
lsusb
```

Record the distribution, kernel, CPU architecture and SDRconnect version in your equipment log. Run `lsusb` before and after connecting the RSP1B to verify enumeration. USB enumeration is not proof that an application has sufficient permissions to use the device.

## 2.3 First launch

Follow the vendor's current installer directions. Connect the RSP1B directly to a reliable USB port using a data cable, open SDRconnect, select the receiver and start acquisition. Ensure only one receiver application is attempting to use the device at a time. Use the normal desktop user account rather than launching the application as root as a permanent workaround.

If the device does not appear, consult [Troubleshooting](07-troubleshooting.md). Do not install untrusted drivers or blindly modify USB permissions.

## 2.4 Other distributions and applications

This edition has no hardware test results for Debian. When commissioning a Debian station, record the test date, RSP1B revision, whether SDRconnect lists the receiver and whether acquisition starts. If the installer stops, save its exact diagnostic alongside the host details. Fedora, Arch and openSUSE also require separate testing. Alternative software such as SDR++ and Gqrx may need additional components, including a compatible SDRplay backend. Confirm support for the RSP1B and installed API version before attempting integration.

## Sources

- [Debian usbutils package](https://packages.debian.org/trixie/usbutils)

- [Official SDRconnect downloads, release notes and supported platforms](https://sdrplay.com/sdrconnect/)
- [SDRplay hardware API](https://sdrplay.com/hardware-api/)
