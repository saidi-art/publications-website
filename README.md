# kubeAI Publications website

Static site for the two kubeAI monthly magazines, **SMB AI Accelerator** and
**AI Business Advantage**, both "a kubeAI publication". Built from the round-1
design kit (see `docs/DESIGN-KIT-README.md`).

- Proposed address: `publications.kubeai.info` (CNAME included). HTTPS is
  enforced by GitHub Pages from day one. Yacine confirms the final address.
- Nothing goes live until Yacine approves. GitHub Pages and the DNS record are
  deliberately NOT enabled yet.

## Structure

- `index.html` — publications home: both titles, subscribe call to action.
- `<slug>/index.html` — landing page per title: latest issue + archive.
- `<slug>/<yyyy-mm>/index.html` — one page per issue (web edition).
- `<slug>/<yyyy-mm>/<slug>-<yyyy-mm>.pdf` — PDF edition, next to the page.
- `subscribe/`, `privacy/`, `contact/`, `404.html`, `robots.txt`, `sitemap.xml`,
  `feeds/<slug>.xml` (one RSS feed per title).
- `assets/css/`, `assets/fonts/` — **slots** for the kit's `tokens.css`,
  `web.css` and self-hosted woff2 fonts (`font-display: swap`). The kit's web
  files were not in the round-1 handoff; nothing here restyles them.
- `templates/build.py` — renders every page. No build step beyond running it.

## Content comes from data

Issue copy lives only in `data/issues/<slug>-<yyyy-mm>.json`, produced by the
production pipeline (Paperclip). After Yacine approves the PDF:

1. Drop the issue JSON into `data/issues/`.
2. `python3 templates/build.py`.
3. Commit and push. Corrections go back through the pipeline; issue text is
   never edited on the site.

The schema is documented by `data/issues/issue.example.json` (placeholder).

### Staging and go-live flags (issue JSON)

- `"draft": true` builds a staging preview: a "Review draft: not for
  publication" note on the issue page, `noindex`, and the PDF button labelled
  "review draft". Home, landings, feeds, sitemap, `llms.txt` and `content.md`
  already point at the new issue, so the branch shows the go-live state.
- `"headline_confirmed"`: once `draft` is false, the headline appears in the
  home/landing "Latest issue" lines, RSS descriptions and meta descriptions only
  when this is true; otherwise those show the month alone.
- `"pdf_published"`: false shows the holding line instead of the PDF button.
- `"pub_date"`: RSS pubDate (09:00 UTC), JSON-LD `datePublished` and sitemap
  `lastmod` for the issue.

Real (non-placeholder) issue pages also carry the signed-off AI disclosure
line, the `kubeAI (Publisher: Yacine Zairi)` credit, `corrections@kubeai.info`
and `PublicationIssue` JSON-LD. `llms.txt` and `content.md` are edited by hand.

#### November 2026 (live)

Approved by the publisher on 29 Nov 2026 and published from
`data/issues/*-2026-11.json`, whose text matches the clean final PDFs. The PDF
buttons show the holding line until the clean PDFs are added next to the pages
(then set `pdf_published` to true and rebuild). RSS, sitemap and JSON-LD carry
the 1 December 2026 send date.

## Calls to action

Every outbound link carries
`utm_source=kubeai-publications&utm_medium=web&utm_campaign=<title>-<yyyy-mm>`
(`publications-home` on non-issue pages).

- Subscribe: main call to action on every page. The MailerLite embed
  (double opt-in) replaces the marked `SUBSCRIBE SLOT` block in
  `subscribe/index.html` and the home page once the account exists.
- ScrollRSI waitlist: https://scrollrsi.kubeai.info (fits SMB AI Accelerator best)
- 12 Play Testers: https://play.kubeai.info/
- Work with kubeAI: https://kubeai.info (until a services/contact page exists)

## Privacy

No cookies, no third-party trackers. The signup privacy line mirrors the
ScrollRSI site. Analytics slot is reserved for a cookieless option (Plausible
or Cloudflare Web Analytics) once chosen.

## Pending from the round-1 kit

- `tokens/tokens.css`, `tokens/brand.json`
- `web/web.css` and both web edition pages (`smb-ai-accelerator-2026-10.html`,
  `ai-business-advantage-2026-10.html`)
- `fonts/` (variable woff2 + `fonts.css`)
- vector logos, cube mark (for the favicon), and the original illustrations
- the SMB email template (`email/smb-ai-accelerator-2026-10.html`)
- `print/` templates

What arrived in the handoff: the kit README, the ABA email edition, the ABA
hero JPG, the reverse logo/endorsement PNGs, and both 7-page sample PDFs.

#### October 2026 (unlisted)

The October pages are still the round-1 design sample. By the publisher's
decision (29 Nov 2026) they stay online at their URLs but are left out of the
archives, RSS feeds, sitemap and `content.md`, and carry `noindex`
(`"unlisted": True` in `templates/build.py`). Remove that flag when the real
October issue data lands: that lists them again and lifts the noindex.

#### Email support (30 Nov 2026)

- `assets/email/`: PNG logos (`smb-logo@2x.png`, `aba-logo@2x.png` and their
  `-reverse` versions) and November heroes (full cover and `-wide` 1200x600
  banner) for email apps that do not show SVG. Hero PNGs carry a visible
  "Image generated by AI" label.
- Issue pages carry numbered anchors `#s1`, `#s2`, ... in section order, beside
  the slug ids (`#s-lead-argument`), for the email's contents links. Numbering
  follows the issue data, so a re-render that adds or removes a section shifts it.

#### Video edition (22 Dec 2026)

An issue's JSON may carry `"video": {id, title, poster, playlist, playlist_title}`.
The issue page then shows a "Watch the video edition" block above the first
section, outside the numbered `#s` anchors. It is click-to-play: the page loads
only the local poster (`assets/img/video/`), and YouTube's privacy-enhanced
player (youtube-nocookie.com) loads when the reader presses play.

#### December 2026 (staged, not live)

`data/issues/*-2026-12.json` come from the 28 Dec drafts
(`smb-ai-accelerator_2026-12_draft-2026-12-28.md`,
`ai-business-advantage_2026-12_draft-2026-12-28_v2.md`), with the internal
Editor's Notes and podcast master-list Appendix left out. Staged with
`draft: true` (review note, noindex), `headline_confirmed: false` (home,
landings and feeds show "December 2026" only), `pdf_published: false`
(holding line) and `pub_date` 2027-01-05. Meta descriptions use each issue's
Gist (`meta_from_gist`). Not merged to `main` until the publisher's go-live.
