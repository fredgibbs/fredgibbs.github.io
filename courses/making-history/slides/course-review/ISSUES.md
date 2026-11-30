# course-review: open issues

Built 2026-11-28 for 16.1, the course wrap-up. It is the first image-review
deck: see "An image-review deck" in `courses/SLIDE-STYLE.md`, and the `.review`
and `.cards.four` rules in `assets/css/reveal-lecture-theme.css`.

## For the author to check

- **Which images the class actually saw.** The schedule links for
  `public-space` (11.1), `ai-future-of-history` (11.2), `history-of-medicine`
  (13.2) and `environmental-history` (14.1) are commented out. The deck assumes
  they were shown in class. If one wasn't, its images (Hodgin Hall, the
  Zimmerman photograph, Gast, Rothstein) are new to the room rather than
  recalled, and the "Weeks 9 and 11" and "Weeks 4 and 14" eyebrows say less.
  The portrait grid includes Loewen and Hayden from `public-space` on the same
  assumption.
- **The portrait grid** has every author on `schedule.md` (44); 42 have a
  photo. Troup and Siskind are initials tiles (see `images/README.md`). Most
  of the recent authors' photos are fair-use thumbnails, at your direction.
- **The timeline** counts the 42 works itemized on `schedule.md` by the
  year written or first published, not the edition assigned. The 10.2
  "Readings on AI and History" are not itemized there and are left out. Green
  and Troup is dated 1999 (first edition), the Smithsonian menu piece 2011, and
  "Why Study History?" 2026.
- **Bullets that go a step past the old slides.** Every fact and quotation on
  the explainers comes from the earlier review slides and notes, but a few
  bullets add a gloss of their own: the Pledge "said in classrooms across the
  country," Hodgin Hall in 1904 "a new building for a new university, and it
  looks it," and David's oath "the lesson needed a scene, so he made one."
  Cut any that say more than you want to.

## Decisions

- **One explainer per picture; no pair slides (author's request,
  2026-11-30).** The side-by-side slides and the two-picture (and four-up)
  image-review slides are gone. Each bleed is followed by its own
  `.image-notes` slide with at most three bullets on what the picture should
  recall from the course; the pair is not compared on a slide. Each pair's
  old discussion question is in its second explainer's speaker notes, and
  the uses-of-history question is in the postcard's. Siskind's subtitle moved
  to the postcard, which retires the old "Fight 4 compares within one week"
  note. Tall pictures (Meissonier, *Bharat Mata*, Dunmore, Dunlap, the
  postcard) use `.image-notes.portrait`, a new rule in
  `reveal-image-slide.css` that caps them at 600px. The deck is now 53
  slides. The "Pairs" and "Side-by-side slide" decisions below are
  superseded.

- **Timeline slide full width (author's request, 2026-11-30).** The readings
  timeline spans the slide with only the takehome under it, using a one-off
  `section.chart` rule in `reveal-lecture-theme.css`. The question and the
  Carr compare moved into the speaker notes.

- **Explainer slides without captions; concepts, not weeks (author's
  requests, 2026-11-28).** The nine image-review slides have no figcaption;
  each old caption is in that slide's speaker notes. Eyebrows and arc cards
  name a concept instead of "Fight N · Weeks …", and compare labels name the
  writer. The "Which images the class actually saw" note below still uses
  weeks, for the author's checking only.

- **Opening and closing (author's request, 2026-11-28).** The title slide
  asks "What did this course make look normal?" and no longer lists the
  fights. The deck now ends (before the credits) on a `section.water` slide:
  Wallace's two fish, from Week 1, and "Sixteen weeks later, can you see it?"
  The fish lines were checked against two transcripts of the 2005 Kenyon
  speech (fs.blog; *More Intelligent Life*, 2008), not against the condensed
  video assigned. `section.water` is a one-off slide type, described in
  `reveal-lecture-theme.css`; it is not in `SLIDE-STYLE.md`.

- **Captions and credits (author's rule, 2026-11-28).** Bleed `.caption`s
  span the slide and name maker, title and date only; no figcaption names a
  source or license; two closing `ul.credits` slides (pictures, portraits)
  carry attribution and links. The Zimmerman `p.cite` on the closing slide
  lost its archive reference for the same reason. The caption plate covers the
  1791 print's engraved title, which the caption translates.
- **Pairs (author's rule, 2026-11-28).** Two landscapes stack
  (`.two-up.stack`: Fights 1, 3, 5, 6, 8; Rothstein, nearly square, counts as
  landscape). Two portraits sit side by side (Fight 7), and so do the mixed
  pairs (Fight 2 Meissonier and Vernet, Fight 4 the Pledge and *Bharat Mata*).

- **No `.quote` blocks.** The fights quote only short phrases already used
  and cited in the earlier decks, inside the question, compare and take-home
  lines, so `deck-check` has no portrait introductions to look for.
- **Fight 6 uses the purpose-and-progress pair with a new question.** That
  deck asked which half of the slide the other would come to look like; this
  one asks what the scan is for, from Rosenberg's own example (chronic fatigue
  syndrome, p. xiv) and the Commons description of the 2014 study.

## Fresh-context review, 2026-11-28

All six quotations were checked word for word against the cited pages
(Trouillot p. 27, Chatterjee p. 220, Rosenberg p. xiv twice, Thompson p. 12)
and against the earlier decks (Meissonier's retitling, Serwer). "Domestic
insurrections amongst us" could not be checked against a cached Declaration
text. Fixed after the review:

- **Fight 7 was reframed.** The Dunmore and Declaration pair shows the
  Revolution-motive claim, which was the one part of the 1619 dispute about
  evidence: Serwer found the critics "on firm ground," and the Times revised
  the sentence in March 2020 (`1619-project-debate`). The fight now says so,
  as the deck's counterexample, rather than using it for "not about the facts."
- **The timeline had missed Kuhn (1962) and Chakrabarty (2009),** both marked
  📙, an icon the schedule's guide doesn't define. They are plotted as primary
  sources, which makes 29 of 42. The chart has one dot per *work*: Popkin, Maza
  and Green and Troup are assigned several times and appear once each, and the
  caption now says "work."
- **Fight 6's eyebrow** now reads "Weeks 8 and 13," because the pair was first
  shown in `purpose-and-progress` (8.1).
- **Bharat Mata** is now credited with its first title, *Banga Mata*, "Mother
  Bengal" (from the Commons record, citing Britannica). Worth confirming
  against a museum record if one turns up.
- **Boquet's first name** is dropped from the credit. Carnavalet says
  Pierre-Jean, but the print's margin reads "J. L." or "P. J."
- **Smaller fixes:** Meissonier "saw what he painted," not "this street." Fight
  5's take-home no longer pulls against card 05. The Week 4 compare line no
  longer follows a claim with its own negation. The portrait caption now says
  "I chose."
- **The timeline slide is about coverage now (2026-11-30).** Headline "How much
  history did we cover?" The takehome counts from `READINGS` in
  `syllabus_images.py`: 10 of 42 before 1800, 3 from 1800 to 1949, 29 after
  1950, 20 since 1990, and none between Marx (1848) and Braudel (1958). Carr's
  "Study the historian before you begin to study the facts" was checked against
  the page image, Penguin p. 23.
- **Side-by-side slide before each explainer (2026-11-30).** Both pictures at
  full size with no text (`section.image-slide.side-by-side`, a captionless
  `figure.pair`), then the explainer fades in with them reduced. The deck is
  now 41 slides. The images are capped at 650px tall in pixels, because a
  percentage height let tall portraits run off the slide.
- **The 1848 pair is now about historical representation (2026-11-30).**
  Headline "Which June to remember," compare Loewen, p. 14 ("Memorials, in
  particular, declare what is worth dying for, which turns out to be mostly the
  state, in war"), checked against the page image. The facts in the takehome
  and notes come from `marx-structural-history` (Meissonier held the picture
  back and retitled it; Vernet sided with Cavaignac and left out the artillery).
  Ranke and eyewitnessing no longer appear in the deck.
- **New first fight: historical fact (2026-11-30).** Fenton's two exposures of
  *The Valley of the Shadow of Death*, shown famous-first. Compare Jenkins,
  p. 79, "the variable facticity of facts," checked against the page image. The
  order (clear road first) and Dennis Purcell's five rocks are from the Public
  Domain Review's summary of Morris; Morris's own Opinionator piece could not be
  fetched, so check it or *Believing Is Seeing* before class if you can. Morris
  could *not* fix the order from the light. The date, 23 April 1855, is the
  Getty's. The road-clear print is a book scan (Science Museum print); no
  institutional scan of that exposure turned up. The arc is now `.cards.nine`.
  The take home ("Few of these fights were about the facts") still holds, but
  the first fight is now the exception, and that is worth saying aloud.
- **Uses of history (2026-11-30).** Four single pictures after the arc and
  before the take home (lesson, rallying cry, demolition, greeting card), then
  one review slide with a 2x2 `.four-up` grid. Compare is Loewen p. 13, checked
  against the page image. Facts in the notes: David's oath scene is his own
  invention (Wikipedia, citing its sources). **Leutze and 1848 is unconfirmed:**
  only Wikipedia's lead says he meant it to encourage Europe's liberals, and the
  Met's page would not load (429), so the notes say "reportedly." The deck is now
  50 slides; nothing was cut.
