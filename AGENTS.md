# Editorial instructions for repository agents

The project is a technical operator's handbook, not a product review or a software application. Preserve its title and Linux-wide scope. Prefer clear explanations, short operational procedures, verified diagrams, troubleshooting tables and practical exercises. Write for a new operator without talking down to them.

Edit the Markdown files in `handbook/` first, then run `python scripts/build.py` to regenerate `docs/`. Do not manually edit generated HTML. The site must remain functional without JavaScript, tracking, external fonts, or network dependencies at runtime. Check links and navigation after changes.

Write each back cover as a concise technical description of that volume's equipment, procedures or reference tables. Keep anecdotes and listening exercises in the relevant chapters.

Do not invent menu labels, Linux package commands, cable contents, amplifier performance, frequency schedules or measurements. Consult current manufacturer and project documentation. Distinguish officially supported Linux configurations from reports and local tests. Record the distribution, architecture, kernel, software version, hardware revision and test date for reproducible tests. Unverified suggestions must be labelled as such. Never claim testing on hardware unless actual test results are supplied.

Use SI frequency units consistently, UTC for station schedules, British English, and tables only when they improve operator usability. Keep receive-only operation, privacy, lawful reception and authorised test signals central to the handbook. Do not assume that a public schedule authorises reception or recording in every jurisdiction. Link to the applicable regulator and keep the UK section clearly labelled.

Do not commit user recordings, private data, credentials, API binaries or copyrighted manuals. Link to official downloads. Do not choose or change the project's licence without the maintainer's instruction.
