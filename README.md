# The Shortwave Intelligence Monitoring Handbook

*An operator's guide to the SDRplay RSP1B, GA800 and Debian Linux*

**Edition 0.9 — working draft · 12 December 2026**

A practical, independent field manual for receive-only shortwave radio, from connecting the equipment to understanding radio signals and maintaining reproducible listening records. No amateur radio transmitting equipment or prior electronics knowledge is assumed.

The reference station consists of an SDRplay RSP1B, a GA800 active receiving loop, a Debian Linux computer and SDRconnect. The physical setup follows the manufacturer material and uses observable checkpoints. The chapters identify manufacturer specifications, recommended starting settings and synthetic measurements separately.

## Read the handbook

Start with [the mobile and desktop web edition](https://kingbonj.github.io/shortwave-intelligence-handbook/), [download the complete A4 field manual](https://kingbonj.github.io/shortwave-intelligence-handbook/shortwave-handbook.pdf), or browse the Markdown chapters:

- [00 — Hear your first broadcast](handbook/00-first.md)
- [01 — How the GA800 and RSP1B work](handbook/01-hardware.md)
- [02 — Debian Linux setup](handbook/02-linux.md)
- [03 — First reception and receiver controls](handbook/03-operation.md)
- [04 — Antennas, interference and propagation](handbook/04-reception.md)
- [05 — Numbers stations and clandestine radio](handbook/05-signals.md)
- [06 — Logging, recording and automation](handbook/06-logging.md)
- [07 — Troubleshooting](handbook/07-troubleshooting.md)
- [08 — References and glossary](handbook/08-reference.md)
- [09 — The receiver measurement bench](handbook/09-lab.md)

- [10 — Twenty shortwave operating exercises](handbook/10-workbook.md)
- [11 — Take the station to a quieter room](handbook/11-portable.md)
- [12 — Plan a path across the ionosphere](handbook/12-paths.md)
- [13 — Inside the passband](handbook/13-passband.md)
- [14 — Preserve and replay a recording](handbook/14-recordings.md)
- [15 — Time signals and frequency standards](handbook/15-time.md)
- [16 — Write a reception report](handbook/16-reports.md)
- [17 — USB, audio and recording faults on Debian](handbook/17-debian.md)
- [18 — Diagnosing reception and recording problems](handbook/18-cases.md)

- [19 — Inspect an audio recording on Debian](handbook/19-waveform.md)
- [20 — Researching recordings in shortwave archives](handbook/20-archives.md)

- [21 — Signal timetables and frequency lists](handbook/21-timetable.md)
- [22 — Software directory](handbook/22-software.md)

- [23 — Debian audio setup lab](handbook/23-audiodesk.md)
- [24 — Debian IQ setup lab](handbook/24-iqdesk.md)
- [25 — Debian sid packages and maintainer builds](handbook/25-sid.md)
- [26 — Numbers-station frequency appendix and changes since the previous edition](handbook/26-frequency.md)

[Editorial reviews](EDITORIAL-REVIEW.md) · [Offline practice broadcast](https://kingbonj.github.io/shortwave-intelligence-handbook/practice.html) · [Report a correction to the maintainer, kingbonj](https://github.com/kingbonj/shortwave-intelligence-handbook/issues)

## Reading on a phone

Open **Bookmarks & theme** to save a section or change the reading font and text size. On a phone, **Compare columns** switches a table from labelled records to a scrollable grid. Tap a diagram to enlarge it.

## Print and bind the manual

Open **Download PDF** for the field manual, the replaceable dated frequency supplement, or the complete handbook. Each is available as a standard file or a custom edition. To carry the site's colours and typeface into the manual, leave the two reading preferences selected and choose **Generate PDF**, then **Save your PDF**. You can also pick a different palette, light or dark appearance, and typeface just for the book. **Show installed fonts** is available in browsers that support local font access. On other devices, choose a handbook font or supply a local TTF or OTF file. Fonts and generation stay on the device. The contents and cross-references follow the chosen font's pagination. Once the site has finished caching, the downloads and custom exports work offline.

Supply the print file at **100% scale**. Each sheet measures **216 × 303 mm** including **3 mm bleed** around an **A4 trim of 210 × 297 mm**. The main text has **equal 26 mm margins** inside trim. Running headers and page numbers stay at least **20 mm from every trimmed edge**. Single pages are in reading order for double-sided, long-edge binding.

## Publication

The `handbook/` directory is the source of truth. The generated static site lives in `docs/`. No server-side application, account or analytics service is needed to read it.

GitHub Pages serves the site from the `docs/` folder on `main`. After editing a chapter, rebuild the site and commit the generated pages with the source changes.

To rebuild locally after editing a chapter:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/build.py
python -m pip install lxml pypdf playwright
python -m playwright install chromium
HANDBOOK_BROWSER_CHANNEL=chromium python scripts/build_pdf.py
python scripts/build.py
python -m http.server 8000 --directory docs
```

The second site build includes the new PDF in the offline cache revision. Open `http://localhost:8000`.

The PDF build also generates the custom export manuscript from those same chapters and worksheets. Custom export uses locally bundled pdfmake 0.3.16 and pdf-lib 1.17.1; their licences accompany the bundles. DejaVu supplies the print serif and monospaced faces. The five reader families use static instances of the bundled OFL fonts. When replacing those WOFF2 sources, install `fonttools[woff]` and run `python scripts/prepare_pdf_fonts.py` before rebuilding.

## Editorial policy

- Cite original manufacturer documentation where possible. Mark supplier claims and untested operating procedures as such.
- Distinguish published specifications, recommended starting settings and measurements made on actual equipment.
- Do not publish private communications or intercepted message contents. Follow the laws that apply to the receiver and operator.
- Keep UK-specific regulatory guidance separate from universal radio principles.
- Use British English, UTC timestamps, and explicit Hz/kHz/MHz units.

The supplied audio and IQ examples can be replayed without hardware. It is independent of SDRplay and the GA800 suppliers. A public reuse licence has not been selected; decide on one before inviting contributions.

## Station artwork

The station mark follows the radio path from the GA800 loop and controller through the RSP1B to the Debian laptop. Tux on the screen is a line-art interpretation of Larry Ewing’s Linux penguin, originally created with The GIMP. [Original artwork and credit](https://commons.wikimedia.org/wiki/File:Tux.jpg)

After editing `docs/assets/station-mark.svg`, run `python scripts/prepare_station_icons.py` with Pillow, Playwright and Chrome installed to rebuild the compact badge and launcher icons. The regular site and PDF builds use the checked-in artwork.

## Updating the monitoring appendix

The seasonal AM finder reads regular daily records for named public broadcasters from the current EiBi CSV. The season code sets the March and October validity boundaries. The change report compares Priyom predictions on overlapping dates, station profile/timetable frequencies and the selected EiBi programme listings. The refresh reads the previous successful Pages edition from `assets/monitoring/edition.json`; its first deployment uses the dated repository snapshot as a labelled starting point. Readers can download the complete differences as CSV.

The appendix is built from a dated snapshot in `handbook/data/monitoring.json`. A normal handbook build is offline. To fetch a new snapshot, install `lxml` and run `python scripts/refresh_monitoring.py`. Then run `python scripts/build.py`, `python scripts/check_monitoring.py`, the PDF build above, and a final site build to refresh the offline cache. A failed fetch leaves the previous snapshot intact.

The Pages publishing workflow runs daily at 04:23 UTC, on pushes to main, and on manual dispatch. It retrieves the current sources, audits the appendix, builds both PDF formats and deploys the resulting site. The scheduled edition is deployed directly to Pages. The snapshot in a Git checkout carries its own date. GitHub's Actions history shows the last successful publication and any upstream failure.

The calendar distributes exact UTC occurrences over 35 days. The frequency CSV combines calendar, last-used, profile and timetable evidence with dated N&O reports for the preceding 365 days. The cross-border CSV includes every distinct EiBi CLA record plus the named services documented in the chapter. The reader needs no API key. Catalogue and calendar extracts are adapted from [Priyom](https://priyom.org/) under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Log statistics come from [Numbers & Oddities](https://www.numbersoddities.nl/files.html). [ENIGMA 2000](http://www.signalshed.com/) supplies designation references. Seasonal data is compiled by [Eike Bierwirth](http://www.eibispace.de/).

