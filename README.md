# The Shortwave Intelligence Monitoring Handbook

*An operator's guide to the SDRplay RSP1B, GA800 and Debian Linux*

**Edition 0.9 — working draft · 12 December 2026**

A practical, independent field manual for receive-only shortwave radio, from connecting the equipment to understanding radio signals and maintaining reproducible listening records. No amateur radio transmitting equipment or prior electronics knowledge is assumed.

The reference station consists of an SDRplay RSP1B, a GA800 active receiving loop, a Debian Linux computer and SDRconnect. The reference setup on Debian awaits a physical station test. The chapters identify manufacturer specifications, recommended starting settings and synthetic measurements separately.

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

- [10 — Twenty experiments at the listening desk](handbook/10-workbook.md)
- [11 — Take the station to a quieter room](handbook/11-portable.md)
- [12 — Plan a path across the ionosphere](handbook/12-paths.md)
- [13 — Inside the passband](handbook/13-passband.md)
- [14 — Preserve and replay a recording](handbook/14-recordings.md)
- [15 — Read the radio clock](handbook/15-time.md)
- [16 — Write a reception report](handbook/16-reports.md)
- [17 — Debian at the fault bench](handbook/17-debian.md)
- [18 — Six cases from a listening desk](handbook/18-cases.md)

- [19 — Inspect an audio recording on Debian](handbook/19-waveform.md)
- [20 — Read a station archive](handbook/20-archives.md)

- [21 — Signal timetables and frequency lists](handbook/21-timetable.md)
- [22 — Software directory](handbook/22-software.md)

- [23 — Debian audio setup lab](handbook/23-audiodesk.md)
- [24 — Debian IQ setup lab](handbook/24-iqdesk.md)
- [25 — Debian sid packages and maintainer builds](handbook/25-sid.md)

[Chapter-by-chapter editorial review for edition 0.5](EDITORIAL-REVIEW.md)

## Reading on a phone

Open **Bookmarks & theme** to save a section or change the reading font and text size. On a phone, **Compare columns** switches a table from labelled records to a scrollable grid. Tap a diagram to enlarge it. **Download PDF** saves the complete print edition, including the contents, all chapters, diagram index and a blank operator log sheet. Once the handbook finishes caching over HTTPS, the PDF and web chapters are available offline. External references and recordings need their original websites.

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

## Editorial policy

- Cite original manufacturer documentation where possible. Mark supplier claims and untested operating procedures as such.
- Distinguish published specifications, recommended starting settings and measurements made on actual equipment.
- Do not publish private communications or intercepted message contents. Follow the laws that apply to the receiver and operator.
- Keep UK-specific regulatory guidance separate from universal radio principles.
- Use British English, UTC timestamps, and explicit Hz/kHz/MHz units.

The Debian walkthrough and advanced exercises await physical station testing. It is independent of SDRplay and the GA800 suppliers. A public reuse licence has not been selected; decide on one before inviting contributions.
