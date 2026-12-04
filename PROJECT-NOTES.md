# Who profits when you press play? Project notes

Handoff file written 2026-12-04. Read this first in any new session. Nothing here is published.

## 1. What this project is

An evidence-based resource, and graphics made from it, that helps music fans and artists understand who owns the streaming platforms and how those owners connect to fossil fuel, military-industrial and private equity money.

- Working title: "Who profits when you press play?" Sean wanted a subtitle about how fans and the artists they love are complicit in war and the destruction of the natural world. Subtitle direction not yet chosen.
- Inspired by Water & Music's Music-Tech Ownership Ouroboros (Cherie Hu). Credit as inspiration. The work is original, not copied. A courtesy note to Water & Music was suggested.
- First series: carousels on Tidal, then Spotify and Deezer. CTA: follow Drowned in Sound (newsletter, socials, podcast).
- Recommended stance: maps and no verdict. The same published test on every platform. Frame toward possibility, not guilt.

## 2. Where things live

| Item | Location |
|---|---|
| Evidence database (Google Sheet, private to Sean) | https://docs.google.com/spreadsheets/d/12YIUco-cWZj0OavtRb7qM-8u7kEqrPmYH33RWGzwxg4/edit |
| Tidal carousel (8 slides, 1080x1440) | `tidal-ownership.html` in this repo, commits f985594 and 9f8ac82 |
| Older files, not modified | `spotify-royalty.html` (old brand), `index.html` (Infographic Tool) |
| Brand kit | Google Drive: `DiS-and-SHOWNOTES-brand-kit.pdf` (1ioyyh9hKkA1yKyE2uIPoXtl4uDR6Xr9m), `brand.json` (1lyEG9bmR3-54L_Ieu1noZM_kOrcWSUAQ), `DiS Brand Refresh Brief` (1CrYKJeDQXRKpJRzq5XDmbvQtsonmwEQn_TFIyeEx_zs) |
| Qobuz press release | Drive: `QoBuz x DiS Partnership | Press Release 08-12-25` (13RSqJKojwvRDrSc6rsxpih6iL3mhWmMUvUIMzCF8598) |
| Full conversation transcript | /root/.claude/projects/-home-user-infographic/8e2f06d3-0ce8-5e25-ac19-05b4f7a401d7.jsonl (container only, may not survive) |
| Downloaded filings (scratchpad, ephemeral) | Spotify FY2025 20-F: https://s29.q4cdn.com/175625835/files/doc_financials/2025/q4/Spotify-20-F-Filing.pdf (re-download if needed). Block FY2025 10-K and 2026 proxy: re-download from EDGAR. |

## 3. Brand kit (new DiS/SHOWNOTES kit, 2 Nov 2026 draft)

- Colours: pink #E95470, black #121211, paper #F1E8F3, ink #010204. Flat colour only. No gradients, shadows or glows. No grey text on dark.
- Retired look: #0A0A0A, #FF2E95, Francois One, Cardo, 1080x1350. `spotify-royalty.html` also used a third pink, #F307B0.
- Fonts (stand-ins): Abril Fatface for display, Playfair Display for text. Druk is for the logo only. Video headlines use Alternate Gothic No2.
- Feed card 1080x1440, export at 2160x2880. Story 1080x1920 with safe zone (220 px top, 450 px bottom, 35 px sides). 6-column grid, 60 px margin, 24 px gutter, sizes in multiples of 8, left-aligned. Logo pink, top left, 240 to 300 px. Carousels can run to 20 slides (Instagram's current limit, per Sean on 4 Dec 2026). The "12 slides" figure I used earlier came from my reading of the kit, not from Instagram, and I could not find it in brand.json or the Refresh Brief. The Refresh Brief lists the carousel template at 1080x1350 "(check the grid crop)" while the kit PDF says 1080x1440, so confirm the final size.
- Text never goes inside shapes (the numbered map circles are the kit's exception).
- Still to do: replace the dashed "DiS LOGO" placeholder in the carousel with the pink logo PNG from the brand kit zip (not yet opened).

## 4. Method and standards

- Exposure levels: A direct (controlling owner or director personally invests in or runs a listed firm in the sector). B corporate (parent holds defence or fossil contracts). C capital (major shareholder or PE backer owns listed firms in the sector). D baseline (index funds hold everything, shown once as a band, never per platform).
- Evidence tags: confirmed (primary document), reported (credible secondary), unconfirmed (lead). Claim-check verdicts: Supported, Partly supported, Unsupported, Unverified, Unresolved.
- Every link needs a source, an as-of date, a materiality number and a right-of-reply status.
- Control versus economics is the core idea: votes and shares are different columns.
- Website plan: static page reading JSON exported from the Sheet, state kept in the URL, lenses (concern, platform, company, fan priorities, "help me choose"), share cards generated from the same data, a methodology page, a validation script that refuses rows without source, as-of date and tag. Colour coding must work inside the four-colour kit (shapes and outlines plus labels, not colour alone). Hosting suggestion: GitHub Pages.

## 5. Verified findings

### Spotify (primary source: FY2025 20-F, Item 7.A and 10.C, as of 31 Dec 2025)
- 205,832,527 ordinary shares and 309,932,980 beneficiary certificates (one vote each, no economic rights, issued ten per share to founder entities).
- Ek: 28,625,267 shares plus 119,932,980 certificates = 28.8% of votes. Lorentzon: 19,050,367 shares plus 190,000,000 certificates = 40.5%. Combined 69.3%.
- Ek's shares split exactly into 11,993,298 held by D.G.E. Investments (his vehicle, about 5.8% of shares) and 16,631,969 Tencent shares he votes under an irrevocable proxy (Investor Agreement of 15 Dec 2017). Without the proxy Ek would hold about 25.6% of votes.
- Tencent holds 8.1% of shares and no votes of its own in practice.
- The 20-F table lists only Ek, Lorentzon and Tencent above 5%. Institutional holders (BlackRock about 5%, Morgan Stanley 5.7%, Baillie Gifford 5.5% in Sean's paste) are not in it and remain "reported" until 13F and 13G filings are read.
- Founders' vote share has fallen from 73.2% (end 2023, per Music Business Worldwide) to 69.3%, so every figure needs an as-of date.
- The name Rogan does not appear in the 20-F. Podcast content costs are capitalised and amortised in cost of revenue. Minimum guarantees total EUR 2,613m and mostly relate to music royalties. A revenue-share line says some agreements "include financial participations". Individual deals are not itemised and are plausibly treated as ordinary course.

### Rogan deal (all "reported", none confirmed by Spotify)
- 2020: first reported as more than $100m (attribution unclear), then "at least $200m, with the possibility of more" (NYT, Feb 2022).
- 2024: up to $250m, described as an estimated earnout (WSJ, Feb 2024).
- Oct 2026 renewal: financial terms not disclosed. WSJ says terms are similar to the previous deal. The $250m appears to be the 2024 figure repeated, so the pasted $700m total double-counts. Do not sum. Could not find the Reuters story the paste quoted.
- Earlier 20-Fs (2020 to 2023) and earnings calls not yet checked.

### Tidal and Block (from the 10-K and 2026 proxy)
- Jack Dorsey holds 42.2% of Block's votes (Class B has 10 votes per share). Jay-Z is a Block director and Tidal shareholder. Block owns Tidal. The 10-K gives no Tidal percentage. A press-reported figure of about 87% appears on carousel slide 3 and needs a source.
- BlackRock 7.3% of Class A and 3.4% of votes, Vanguard 12.8%, T. Rowe Price 8.8%. Holdings last reported to the SEC in mid and late 2025.

### Deezer (from Sean's research paste, reconciled with Deezer's investor table)
- Access Industries holds 36.1% of shares and 38.7% of votes. Deezer URD (voting rights, Orange, related parties) not read. The investor site needs access.
- Access holds about 20.2% of LyondellBasell (seen in SEC filing snippets, filing not read in full).

### Unresolved
- Blavatnik and Ukrainian decree No. 851/2023 (23 Dec 2023): single-sourced. Not read in the primary document. president.gov.ua refuses scripted access. Sean to open https://www.president.gov.ua/documents/8512023-49337 in a browser. Do not publish. A draft email to the NSDC press service should cite the decree number.
- Ek as Helsing chairman, Prima Materia's EUR 600m (about $694m) round, Ek's executive chairman role from 1 Jan 2026: all need primary sources. Also whether Helsing keeps a human in the loop.
- Qobuz shareholders and audit firm. Tidal's exact stake.
- Trump inauguration donations and the ICEBlock removal (Spotify and Apple context): not researched.

## 6. Corrections already made

- Tidal carousel: removed "13.2% left for the artists" and the 86.8% figure (unsupported), corrected the institutional holdings as-of date (commit 9f8ac82).
- Spotify paste: my first review wrongly treated Ek's 28,625,267 shares and 119,932,980 certificates as unconfirmed. The 20-F confirms them. The paste still mislabels Tencent as an asset manager and calls BlackRock the largest institutional holder at about 5.3% while listing Morgan Stanley at 5.7% and Baillie Gifford at 5.5%.

## 7. Claim-check library (viral posts that lack context)

Seven screenshots (a Threads post and a 6-slide Instagram carousel) were shared. The Vanguard-as-top-Spotify-investor claim is unverified (see the claims tab). Plan: a claim-check carousel, with verdicts such as "true but dated", disputed, characterisation, unverified. Not yet built.

## 8. Voice and disclosure rules

- DiS voice: no em-dashes, no bold, headers, bullets or emojis in social copy, no corporate or PR voice, no "link in bio", no slogans, hope over guilt, never invent statistics, credit named people, end on a genuine question. Use the dis-voice skill for any copy.
- Qobuz: DiS has a Qobuz partnership. The sponsorship followed the Spotify exodus episodes (Sean's correction). Disclose on any Qobuz content published while it is live. Describe Qobuz as "no red flags found by these researchers", not as cleared.
- Guest names: the Part 2 guest appears as Caddy, Kaja, Kadia, Katia, Kaidy Bonnet, and "Bonet" in Part 1. Confirm spellings with Sean before crediting anyone on a slide. Laura's line "participation is perpetuation": ask whether it goes on the landing page.

## 9. Environment notes

- Personal environment named "infographic" allows announcements.asx.com.au, s29.q4cdn.com, www.sec.gov and the two Ukrainian hosts. The SEC returned 403 without a named contact and president.gov.ua returns "Access Denied". Do not evade either. Do not invent a contact or use Sean's email for it.
- Tools: Playwright and `node shoot.js` render slides to PNG. `soffice` and `pdftotext` read documents. Put untrusted downloads in an isolated folder.
- Google Sheet and Drive connectors are available. Productivity MCP servers failed to connect (proxy 403), not needed so far.

## 10. Open decisions for Sean

1. Subtitle direction for the landing page.
2. Which next: Spotify 13F and 13G holdings, or the Block EDGAR URLs and right-of-reply drafts, or the votes-versus-shares graphic across Tidal, Deezer and Spotify.
3. Whether to build the claim-check carousel before the full map.
4. Whether to request access to deezer-investors.com for the URD.
5. Scope: include Apple Music, Amazon Music and YouTube Music?
6. Whether to share the Sheet, and under what licence (CC BY suggested) to publish the data.

## 11. To-do with dates (today is Friday 4 Dec 2026)

- [x] 20-F Item 7 read. Rogan claim-check written. Sheet created.
- [ ] Mon 7 Dec: Spotify 13F and 13G holdings. Add Block EDGAR URLs to the Sheet.
- [ ] Tue 8 Dec: Sean opens the Ukrainian decree link and reports back.
- [ ] Wed 9 Dec: Helsing and Prima Materia primary sources. Validation script and votes-versus-shares graphic from the Sheet.
- [ ] Thu 10 Dec: right-of-reply drafts (Block, Access Industries, Qobuz) ready for Sean's review. Drafts only.
- [ ] Fri 11 Dec: Sean sends right-of-reply emails.
- [ ] Mon 14 Dec: methodology page and first working web view (one lens).
- [ ] Fri 18 Dec: AI-policy and royalties tabs first pass for the main platforms.
- [ ] Logo placeholder swap and PNG export at 2160x2880. Slides 7 and 8 of the Tidal carousel are drafts pending the series verdict.

Nothing is sent, published or shared without Sean's approval. Right of reply comes before anything goes public about a named person.
