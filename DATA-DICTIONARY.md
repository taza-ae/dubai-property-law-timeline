# Data dictionary

`data/timeline.csv` and `data/timeline.json` hold the same rows, one per instrument, sorted by date. Files are UTF-8.
Lists inside a cell are separated by `;`.

| Column | Meaning |
|---|---|
| `id` | Short stable key, `<type>-<number>-<year>` (for example `law-26-2007`); also the anchor in `TIMELINE.md` |
| `date_issued` | Date of issue from the instrument's "Issued in Dubai on" line, `YYYY-MM-DD` |
| `date_published` | Official Gazette date, given where the instrument has no issue date (explanatory notes) or for the 2026 laws |
| `year` | Year of the instrument |
| `type` | Law, Decree, Regulation, Bylaw, Resolution, Executive Council Resolution, Administrative Resolution, Explanatory Note |
| `number` | Its number |
| `title_en` | Official English title from the Dubai Legislation Portal or a DLD legislation book |
| `title_en_is_ours` | `yes` when the portal has the instrument in Arabic only and `title_en` is our translation |
| `title_ar` | Official Arabic title |
| `subject` | Our grouping: registration, foreign ownership areas, off-plan, tenancy, jointly owned property, regulator and professions, fees |
| `what_changed` | One sentence in our own words |
| `in_force` | The commencement rule as the instrument states it, with its article |
| `in_force_date` | A calendar date, only where the text says it takes effect on the day of issue or signature |
| `status` | `current`, `amended`, `amending`, `repealed`, `time-limited`, `unclear` or `explanatory note`; see the README |
| `amends` | Ids of instruments this one amends |
| `amended_by` | Ids of later instruments that amend this one |
| `repeals` | Ids, or a short description for instruments outside the list, that this one repeals or supersedes |
| `replaced_by` | Ids of the instruments that repeal or supersede this one |
| `related` | Ids of closely linked instruments (implementing bylaw, explanatory note, additions to the same list of areas) |
| `url_en` | Official English text on the Dubai Legislation Portal |
| `url_ar` | Official Arabic text on the Dubai Legislation Portal |
| `url_dld_compilation` | The instrument's first page in a Dubai Land Department legislation book (PDF) |
| `dld_compilation_pages` | Pages in each of the four DLD books: `en-legislation`, `ar-legislation`, `book`, `book-final-print` |
| `url_archive` | A Wayback Machine copy of the portal page, where one exists |
| `note` | What we could not settle or what to watch for |
