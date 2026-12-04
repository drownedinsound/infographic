# Handover for Claude Code in terminal: Bandcamp Friday carousel

Written 2026-12-04. Read `PROJECT-NOTES.md` first for the wider project. Nothing here is published. Sean approves everything before it goes out.

## 1. The job

Build an Instagram carousel for UK music fans titled "Why you should buy your most streamed album this Bandcamp Friday". Sean's point: seeing fans love an album is great for artists, but unless the artist owns their rights and has had millions of streams, the money does not follow. (His sentence was cut off and the second half was completed by Claude. Ask him to confirm the wording.)

Bandcamp Friday window: 08:00 UTC Fri 4 Dec to 07:59 UTC Sat 5 Dec 2026 (00:00 to 23:59 Pacific). Posting after that makes the title wrong, so either post today or retitle.

## 2. State of play (honest)

- Done: the evidence Sheet and the earnings_calculator tab, the research on CMA, IPO and the Brennan Bill, a copy draft of the slides (in the conversation transcript, not in the repo).
- Not done: no HTML for this carousel exists. Only `tidal-ownership.html` (8 slides) exists as a layout reference. No slide has been rendered or reviewed visually.
- The calculator still uses an 80/20 major deal and a 100% self-release streaming split. It needs updating to the CMA and IPO figures (section 5).

## 3. Files and places

- Repo: `/home/user/infographic`, branch `claude/gifted-ride-oash98`. `tidal-ownership.html` is the template for layout, fonts and the viewer. `PROJECT-NOTES.md` is the project handoff. Do not touch `.claude/settings.local.json`.
- Sheet (private to Sean): https://docs.google.com/spreadsheets/d/12YIUco-cWZj0OavtRb7qM-8u7kEqrPmYH33RWGzwxg4/edit
  Tabs: README, entities, platforms, links, holdings, policies, actions, claims, corrections, lists, earnings_calculator. Calculator inputs are B5:B26, revenue rows 29 to 38, artist results rows 40 to 49.
- Brand kit in Drive (read only for the connector): `DiS-and-SHOWNOTES-brand-kit.pdf` (1ioyyh9hKkA1yKyE2uIPoXtl4uDR6Xr9m), `brand.json` (1lyEG9bmR3-54L_Ieu1noZM_kOrcWSUAQ), Refresh Brief (1CrYKJeDQXRKpJRzq5XDmbvQtsonmwEQn_TFIyeEx_zs).
- Needed from Sean's computer: the brand kit zip (pink logo PNG, licensed fonts Abril Text, Flash SB, Druk, Alternate Gothic No2, InDesign vector shapes, LUTs).
- Source documents (re-download, scratchpad is ephemeral): CMA Music and streaming final report (29 Nov 2022, Sean uploaded the PDF), IPO ER impact report (19 Feb 2024), IPO rights reversion and contract adjustment report (6 Feb 2023), both on gov.uk.

## 4. Brand rules

- Colours: pink #E95470, black #121211, paper #F1E8F3, ink #010204. Flat colour only, no gradients, shadows or glows. No grey text on dark.
- Fonts: Abril Fatface (display) and Playfair Display (text) are stand-ins loaded from Google Fonts, which works in the cloud container. Use the licensed fonts if the files are available.
- Card 1080x1440, export at 2160x2880. 6-column grid, 60 px margin, 24 px gutter, sizes in multiples of 8, left aligned. Logo pink, top left, 240 to 300 px.
- Text never inside shapes. Show data with position, length and outline, not colour alone (four-colour kit, and accessibility).
- Size conflict: the Refresh Brief says carousel 1080x1350 "(check the grid crop)", the kit PDF says 1080x1440. Using 1440 unless Sean says otherwise.
- Instagram allows 20 slides now. Treat that as a ceiling, not a target.
- Add alt text for every slide.

## 5. Numbers and their status

Scenario: a ten-track album played 20 times is 200 streams. Buying: £12.99.

Calculator outputs already verified in the Sheet (before the update below):
- Bandcamp Friday download: self-releasing £12.21 to £12.47, 50/50 recouped £6.11 to £6.24, unrecouped major £0, recouped 80/20 £2.44 to £2.49.
- Normal day download £10.26 to £10.52. Bandcamp CD £9.74 to £10.00.
- Streaming-month ceiling: £7.58 / £4.55 / £1.52 / £2.73 (same order as the artist types).
- Bandcamp takes 0% on Bandcamp Friday, 15% on digital and 10% on physical otherwise. Processor fee 4 to 6%.

Third-party per-stream estimates only, never present as platform-published: Spotify $0.003 to 0.005, Qobuz $0.01873 (audited FY2024), Tidal about $0.012 to 0.015, Apple about $0.01, Deezer about $0.0064, Amazon $0.004 to 0.007, YouTube Music $0.001 to 0.005. FX £1 = $1.33. Streaming split model: MIDiA estimate 30% platform, 56% recording, 14% publishing, after assumed 20% VAT. The publishing add-on of 25% is Claude's derivation and is unsourced. CD manufacturing about 9% is old and unsourced. Label the assumptions on the slide that uses them.

Update the calculator to:
1. Major deal royalty 26.3% (CMA, average before recoupment, 2021), keeping an 80/20 column only if labelled as an illustration. Real deals often calculate on a different base, possibly worse than net receipts.
2. Self-releasing streams 90% (IPO DIY 90/10), direct sale 100%.
3. Publishing 15% (CMA).
4. Inputs for tracks and plays, so 10 x 20 = 200 streams, plus a one-million-streams scenario.
5. Recompute the "225 to 385 purchases" equivalence (from the draft). It was not rechecked after the model changed.

CMA facts (final report, Nov 2022): average gross royalty on new major multi-track deals 23.3% (2021; 19.7% in 2012). Average royalty before recoupment for major-signed UK artists 26.3% (2021). Labels owning recordings in perpetuity 66% (2012) to 26.4% (2021). Mean advance £153.2k. 12m UK streams earns a major-signed artist about £12,000. Average annual UK streaming income across major-signed artists about £2,000. CMA declined a market investigation reference and said the split is a matter for government.

IPO facts: deal structures artist/label legacy 10/90, modern 26/74, JV 50/50, label services 75/25, distribution 85/15, DIY 90/10. The Full Broadcast ER model is "not desirable" at current ratios, and DIY and 50/50 artists may lose under it. Reversion: a 35-year trigger would affect about 11% of UK on-demand streaming, 25 years about 15%.

Label equity stakes (MBW and Billboard): Warner sold its 4% for $504m, Sony sold half of its 5.707% for $768m, UMG kept its stake, Merlin sold out. No evidence found that stakes change per-stream terms. Say so plainly, do not imply they do.

Brennan Bill: Kevin Brennan MP, Copyright (Rights and Remuneration of Musicians, etc.) Bill, second reading 3 Dec 2021, went no further. Bills site was bot-checked, so details come from secondary descriptions and the IPO report. Confirm whether to call him MP or Lord before copy.

## 6. Slide plan (14, to be cut)

1 cover; 2 love versus income with the rights point; 3 the 200 streams; 4 buy today; 5 a million streams; 6 how many purchases equal the streams; 7 what the CMA found; 8 who profits from £12.99 per platform; 9 label equity stakes; 10 the Brennan Bill; 11 what to ask your MP; 12 read and listen (Liz Pelly, *Mood Machine*, title unverified; DiS podcasts); 13 sources and working; 14 closing question.

## 7. Review of the plan for an average fan (Claude's view, unrendered)

- Too long and too jargon heavy for one carousel. Recouped, unrecouped, equity stake, CMA, IPO and equitable remuneration all need plain English or removal.
- Three artist types plus several platforms plus policy is three stories. Recommendation: carousel A (core, about 8 to 10 slides, posts today): the title, the 200 streams versus £12.99, the three artist types, the million-streams gap, one action. Carousel B (later): who profits per platform, label stakes, Brennan Bill, MP asks.
- Each slide should carry one number and one picture. Use one repeated visual unit (for example a stack of £1 blocks sized to money, drawn as flat outlines) so the fan learns the visual once.
- Put assumptions and sources on the last slide, and keep every number sourced and tagged.
- Do not name individuals as criminals or complicit. No named-person claims without right of reply.

## 8. Skills and checks still needed

- Sub-editing in the DiS voice (use the `dis-voice` skill). No em-dashes, no bold, headers, bullets or emojis in social copy, no "link in bio", end on a genuine question, hope over guilt, credit named people (Cherie Hu and Water & Music as inspiration, Liz Pelly, Tom Gray, Kevin Brennan).
- Data and royalty verification, ideally a second human expert (for example a music lawyer, the MMF, the FAC or Tom Gray) to sanity check the major-deal model before it goes out. Do not claim they endorse it.
- Information design: a chart that a fan reads in two seconds on a phone.
- Front-end and export: HTML slides, Playwright render at 2160x2880, a PNG per slide, viewer for review.
- Accessibility: contrast, alt text, minimum text size on a phone.
- Policy read: confirm the Brennan Bill details, check there is no newer legislation or CMA follow-up.
- Social operations: caption, posting time, Bandcamp affiliate or disclosure check, Qobuz partnership disclosure if Qobuz appears.

## 9. Order of work

1. Ask Sean to confirm: the completed sentence, one carousel or two, Bandcamp Friday deadline, MP versus Lord, whether Liz Pelly's book details and any affiliate link are wanted.
2. Update the calculator and recheck every figure against the sources.
3. Build core slides in HTML from `tidal-ownership.html`, swap the logo placeholder for the real PNG.
4. Render, inspect every slide, fix overflow and contrast.
5. Write the caption and alt text in the DiS voice.
6. Sean reviews. Only then export final PNGs.

## 10. Rules of engagement

- Never invent statistics. Flag anything untraceable.
- Do not evade bot-checks (SEC, president.gov.ua, bills.parliament.uk).
- Nothing is sent, published or shared without Sean's approval.
- Sean has AuDHD and time blindness: give recipe-like steps, ask one question at a time, and state deadlines with dates.
