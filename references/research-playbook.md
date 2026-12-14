# Research playbook

Web search and fetch only. Searches are short (2 to 6 words). Run independent searches in parallel.

## Identity confirmation

Search in this order and stop once two independent signals agree:

1. `"<Full Name>" <Company>`
2. `<Company> team` / `<Company> leadership` / `<company-domain> about`. Fetch the team page.
3. `"<Full Name>" <title>` (e.g. "director of engineering")
4. `"<Full Name>" podcast` / `interview` / `talk` / `speaker`
5. Public LinkedIn result snippets (do not rely on signed-in pages). Treat a snippet as one signal, not two.

Record: full name, current title, approximate tenure, previous employers, education, location at city level only.

If the name is common, add the company domain, city or industry to every query. If two people match, list both and ask the user.

## Company name collisions

Most company names collide. Before trusting any result, check it is the same company: same domain, same product, same founders. Keep a list of the impostors you filtered out; it goes in the brief so the user doesn't get confused by their own searches.

## Where the useful material hides

| Want | Look at |
|---|---|
| Non-obvious product lines | "Our story" or "about" page, contact-form dropdown options, footer, careers page |
| History and ownership | Old press releases (PR Newswire, GlobeNewswire, Business Wire), trade press, court records, acquisition announcements |
| Interviewer's own words | Podcasts, alumni magazine profiles, Forbes/Inc contributor interviews, conference talk pages, company blog, award write-ups ("40 under 40") |
| Stack | Job posts (current and archived), engineering blog, public GitHub org |
| Culture signals | Careers page, Glassdoor themes (low confidence, never quote) |
| Recent direction | News search with the current year, company blog, product changelog |

## Source confidence

- **High**: the company's own site, the interviewer's own writing or recorded words, reputable press, official filings, court records.
- **Medium**: reputable directories, conference bios, alumni publications.
- **Low**: aggregators, AI-written company summaries, SEO listicles, review sites. Use for leads only. Anything only found here goes in "do not assert", or is labelled low confidence. Never attribute an aggregator's phrasing to the company.

A fact is **Verified** with one high-confidence source or two medium. Otherwise it is unverified.

## Out of scope

Do not search for or follow up on: family members, partners, home address, personal social media, health, religion, politics, personal finances. If a source contains these incidentally, use only its professional content.

## Stop rules

- Identity: stop at two agreeing signals.
- Interviewer's own words: aim for 5 to 10 short quotes or paraphrases. If nothing exists (common for non-executives), say so and build the persona from role and tenure instead. That is fine; a project manager rarely has a podcast.
- Company: stop when you can tell the company's story in one sentence that includes at least one inflection point.
