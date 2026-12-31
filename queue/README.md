# Post queue

Drafted carousels. Each run picks one post as **Which post a run takes** sets
out below, verifies the figures listed in its **Verify before building**
section, renders, inspects and publishes, then marks it `posted` here and
appends it to `POSTED.md`.

Every row has a draft file behind it. If a run ever finds nothing eligible —
the run order is finished, every bank row is posted or outside its window —
it picks a fresh topic as the task prompt describes and says so in its report.

## Why these are drafted and not pre-rendered

The slide copy, caption and structure in each file are finished — they are not
outlines. What is deliberately *not* baked in is any tax figure that has been
rendered into a JPEG, because BUILD.md's one hard rule is that every figure is
verified against Inland Revenue **in the run that uses it**. A pre-rendered
image cannot be re-verified; it can only be re-rendered. Drafting to this point
removes the slow part of the work (choosing the topic, finding the angle,
writing the copy, writing the caption) and keeps the part that protects the
practice.

Each file flags its figures as `VERIFY:` with the value last known good and the
Inland Revenue page to check it on. If a figure has moved, change the number in
the slide copy and the caption before rendering. If a figure cannot be
confirmed against an Inland Revenue source, drop that slide and that caption
sentence, or skip the post and take the next one — do not publish it unverified.

## Cadence

Changed 30 December 2026 after an engagement review: **carousels on Tuesday,
Wednesday and Thursday at lunchtime**, and a reel every day from 3 January 2027.
One task does both. It starts at 12:47pm and 6:47pm Auckland and works out which
job that slot has:

| | 12:47pm | 6:47pm |
|---|---|---|
| Sun, Mon | nothing | reel |
| Tue, Wed, Thu | carousel | reel |
| Fri, Sat | reel | nothing |

On the ten dates in `campaign/plan.json` the offer post or reel takes the 6:47pm
slot instead of the daily reel. See `campaign/README.md`.

Reels have their own queue and rules in `reels/README.md`. The old
every-third-day pattern is finished.

## What the engagement review found, 30 December 2026

18 carousels from 30 November to 28 December. Average reach 57 accounts. 27
interactions in total: no shares at all, one save, two comments. Reach fell from
19% of followers to about 8% while followers went from about 411 to 687, so the
new followers are not seeing or not interested in the posts. Hardly anyone who
does not follow the account sees a carousel. Every post went out at 6:48pm, so
this account's own data says nothing yet about the best time.

What changed because of it:

- **Hooks open on the reader's problem, not on the rule.** Every unposted draft
  has a new slide 1: the pain, then in the sub the turn towards the fix. The rule
  itself starts on slide 2. Keep to that shape for anything new.
- **Captions end on what the reader wants**, plus one reason to save it or send
  it to a named kind of person. Shares are the thing to earn.
- **Five hashtags at most**, not eight to twelve.
- A problem in the hook must be one the post then solves, and must be true as
  worded. Do not sharpen a hook until it says more than the source does.

## Which post a run takes

Read down this list and take the first one that applies.

1. A row in **Held back** whose hold-until date is today or earlier. Its date
   has come round; treat it as queued and build it.
2. The top row in **Run order** whose status is `queued`.
3. The first row in **The bank**, reading down, whose window is `open` or
   includes today's date. Skip a dated row outside its window — it is not lost,
   it waits.

Then one check on the mix, before building: look at the last two rows of
`POSTED.md`. If both were agent-side or broker-side, take the first eligible
**Property** row instead. If the last four were all property, take the first
eligible **Agent** or **Broker** row instead. The bank is ordered to keep
property in the lead without this check; the check is there for when rows get skipped.

If a post's figures cannot be confirmed on the day, skip it, leave its status
alone, say so in the report, and take the next eligible row. Mark a row
`posted` only when it is live.

A row marked `held` with no date that has arrived, or with a hold reason
instead of a date, is never built.

## Run order

Posts with a slot. At the daily cadence these run on consecutive days from
14 November.

| File | Expected slot | Topic | Audience | Status |
| --- | --- | --- | --- | --- |
| 01 | 2026-11-10 | The $60,000 GST test is a rolling 12 months | Agent | posted |
| 02 | 2026-11-13 | Ring-fencing: why a rental loss will not cut your salary tax | Property | posted |
| 03 | 2026-11-14 | The chattels schedule nobody set up at purchase | Property | posted |
| 04 | 2026-11-15 | Home office: the square metre rate against actual costs | Agent (re-angle) | posted |
| 05 | 2026-11-16 | The main home exclusion to the bright-line test | Property | posted |
| 07 | 2026-11-17 | Interest is 100% deductible again, and returns still get it wrong | Property | posted |
| 08 | 2026-11-18 | Vehicle claims: kilometre rates against actual costs | Agent (re-angle) | posted |
| 09 | 2026-11-19 | The intention test outlives the bright-line period | Property | posted |
| 11 | 2026-11-20 | The bach that sat empty: mixed-use asset rules | Property | posted |
| 12 | 2026-11-21 | The withholding rate on your invoices is a choice | Agent (re-angle) | posted |

"Agent (re-angle)" marks a draft written before 9 November 2026 for a tradie
and consultant audience. Its tax rules stand; its examples, caption and
hashtags have to be rewritten for a commission-paid salesperson before
building. See the audience section below. Drafts 19 onward were written for
agents from the start and need no re-angling.

## The bank

84 drafted posts still to run, plus the two dated holds below: 86 in all.
Forty-seven were added on 30 December 2026 (files 70 to 119; 85, 92 and
104 were withdrawn at his request): 28 for rental owners
and 19 for mortgage brokers. Eight more (120 to 127), the "explained like
you're 13" series, were added the same day after an engagement review. Rows with a window come first and wait for it.
The rest are in the order they should run, with related topics kept at least
five slots apart. Posted rows are kept at the bottom of the table.

At three carousels a week this lasts until about mid July 2027.

| File | Window | Topic | Audience | Status |
| --- | --- | --- | --- | --- |
| 47 | 1–14 Jan (or last week of Apr) | You know GST is due on the 28th. Twice a year that is wrong. | Agent | bank |
| 48 | 15 Jan – 6 Feb | The rent was spent months ago. The tax on it is due 7 February. | Property | bank |
| 107 | 1 Feb – 28 Mar | Great first year. Then the whole tax bill lands at once. | Broker | bank |
| 83 | 1 Feb – 25 Mar | Miss one form in March and you wait a whole year. | Property | bank |
| 106 | 1 May – 25 Jun | You went out on your own and your KiwiSaver stopped. | Broker | bank |
| 69 | 1 Jun – 6 Jul | The rental return is due 7 July and the receipts are in a shoebox. | Property | bank |
| 127 | open | Cash and profit, explained like you're 13 | Property | posted |
| 100 | open | Mortgage brokers: have you been charging GST you did not need to? | Broker | posted |
| 77 | open | You never claimed depreciation. You may be taxed as if you did. | Property | bank |
| 45 | open | You took in a boarder and now you are worried about tax. | Property | bank |
| 44 | open | You drive for work all week and can only claim a quarter of it. | Agent | bank |
| 89 | open | You added your partner to the title. Part of the clock may have restarted. | Property | bank |
| 120 | open | The bright-line test, explained like you're 13 | Property | bank |
| 115 | open | One loan for the rental and the kitchen. Your client pays for that every year. | Broker | bank |
| 73 | open | You paid a letting fee. It may never have made it onto your return. | Property | bank |
| 86 | open | You married a builder. Your rental may now have a ten-year tax clock. | Property | bank |
| 102 | open | You thought all your broker income was GST free. Referral fees are not. | Broker | bank |
| 49 | open | Separating is hard enough without a surprise tax bill on the house. | Property | bank |
| 50 | open | You moved out, rented the house and lost a deduction the same week. | Property | bank |
| 126 | open | Repair or improvement, explained like you're 13 | Property | bank |
| 114 | open | You paid yourself $60,000. You are being taxed on $110,000. | Broker | bank |
| 99 | open | You pay tax through your wages. Your rental just changed that. | Property | bank |
| 51 | open | You ripped out the old carpet and threw a deduction in the skip. | Property | bank |
| 16 | open | Paying tax late costs you far more than paying early earns you. | Agent (re-angle) | bank |
| 76 | open | You own it together. Only one of you is declaring the rent. | Property | bank |
| 124 | open | "Deductible", explained like you're 13 | Property | bank |
| 117 | open | Your investor clients leave money behind on settlement day. | Broker | bank |
| 52 | open | Leaky home. Huge bill. No idea how much you can claim. | Property | bank |
| 87 | open | You have done up three houses. Is the next one taxed? | Property | bank |
| 101 | open | Your commission statement has one total. GST needs two. | Broker | bank |
| 53 | open | You sold at a loss inside two years, and you cannot even use it. | Property | bank |
| 121 | open | Ring-fencing, explained like you're 13 | Property | bank |
| 54 | open | You pay your partner for the admin. The deduction can be refused. | Agent | bank |
| 84 | open | You put in double glazing and expected a tax deduction. | Property | bank |
| 75 | open | You claimed twelve months of rates on a nine-month rental. | Property | bank |
| 111 | open | You have been paying for life on the company card. You may owe it all back. | Broker | bank |
| 55 | open | You are about to pay tax on a profit you did not really make. | Property | bank |
| 72 | open | You live overseas, you sold up, and part of the money never arrived. | Property | bank |
| 57 | open | No sick leave, a premium every month, and you may not be claiming it. | Agent | bank |
| 123 | open | Depreciation, explained like you're 13 | Property | bank |
| 56 | open | GST registered for work? Do not let it touch your rental. | Property | bank |
| 108 | open | Your phone runs your business and you claim nothing for it. | Broker | bank |
| 90 | open | You declared the sale. You still missed a form. | Property | bank |
| 70 | open | Your rental made a profit. Your student loan noticed. | Property | bank |
| 82 | open | You set up a company to use your rental loss. It does not work. | Property | bank |
| 118 | open | Your client's deposit may include money they owe in tax. | Broker | bank |
| 13 | open | You sold the rental. Now the depreciation wants its money back. | Property | bank |
| 125 | open | Tax brackets, explained like you're 13 | Property | bank |
| 110 | open | You set up a company for the 28% rate. Then you had to live on the money. | Broker | bank |
| 58 | open | Breaking the fixed rate cost thousands. At least claim it. | Property | bank |
| 94 | open | You rent out the sleepout and never told anyone. | Property | bank |
| 20 | open | Your agency took its fees before you saw a cent. Did you ever claim them? | Agent | bank |
| 81 | open | You sold the rental and binned the receipts. That was a mistake. | Property | bank |
| 59 | open | Your trust earned $10,001. All of it is taxed at 39%. | Property | bank |
| 103 | open | Your insurance commission arrived and the tax is still owing. | Broker | bank |
| 97 | open | You had to sell. The tax bill came anyway. | Property | bank |
| 122 | open | Provisional tax, explained like you're 13 | Property | bank |
| 61 | open | Guessing what you can claim as an agent? The list already exists. | Agent | bank |
| 60 | open | Scared to move the rental into your trust because of the tax clock? | Property | bank |
| 78 | open | You pay mortgage insurance on the rental and have never claimed it. | Property | bank |
| 119 | open | The offer went in on Sunday night. In the wrong name. | Broker | bank |
| 95 | open | You know rentals. That is what will catch you out in commercial. | Property | bank |
| 62 | open | One rental makes money, one loses it. You could be taxed as if neither knew. | Property | bank |
| 105 | open | You quit your salary. Nobody warned you about the ACC invoice. | Broker | bank |
| 74 | open | Your tenant stopped paying. Then you paid a lawyer. | Property | bank |
| 88 | open | You lived in every house you sold. The third can still be taxed. | Property | bank |
| 112 | open | You bought a new laptop and claimed a fraction of what you could. | Broker | bank |
| 63 | open | You own a flat in Brisbane and thought Australia had it covered. | Property | bank |
| 93 | open | You found a mistake in last year's return and your stomach dropped. | Property | bank |
| 64 | open | You sponsored the school fair and got nothing back at tax time. | Agent | bank |
| 65 | open | You drove to the rental all year and have nothing to show for it. | Property | bank |
| 91 | open | You paid the kids from the trust to save tax. It was taxed at 39%. | Property | bank |
| 96 | open | Told your new rental gets a 20% write-off? It does not. | Property | bank |
| 116 | open | Your client wants interest-only for the tax. It will not save them money. | Broker | bank |
| 98 | open | You cut off the back section and thought the money was yours. | Property | bank |
| 66 | open | The insurer paid for the repair. Claim it as well and you have a problem. | Property | bank |
| 109 | open | You spent thousands getting started. It is not all deductible. | Broker | bank |
| 80 | open | Two valuations, two bills. You can only claim one of them. | Property | bank |
| 79 | open | You paid for advice before you bought. That part does not come off your tax. | Property | bank |
| 15 | open | You paid GST on money that has not landed in your account. | Agent (re-angle) | bank |
| 67 | open | You subdivided and think the two years started again. | Property | bank |
| 71 | open | The rental finally made money. Then Working for Families wanted some back. | Property | bank |
| 113 | open | Work went quiet, but the tax is still based on your best year. | Broker | bank |
| 68 | open | You moved to Sydney. Inland Revenue still wants to hear about the rent. | Property | bank |
| 23 | open | A room on Airbnb: the first $65 a night is not income | Property | posted |
| 24 | open | Your rental can lose cash and still owe tax | Property | posted |
| 14 | open | Entertainment is half. Your own lunch is nothing. | Agent (re-angle) | posted |
| 25 | open | Airbnb collects 15% GST on your listing. You may get 8.5% back. | Property | posted |
| 26 | open | Fixing it is deductible. Making it better is not. | Property | posted |
| 27 | open | The champagne is half. The tea towels are whole. | Agent | posted |
| 28 | open | The legal bill for buying the rental may be deductible | Property | posted |
| 29 | open | GST registered for the Airbnb? The house is in the GST net too. | Property | posted |
| 30 | open | The suit is not deductible. Neither is the haircut. | Agent | posted |
| 31 | open | Your rent is what the tenant paid, not what landed in your account | Property | posted |
| 32 | open | Secured on the rental does not mean deductible | Property | posted |
| 33 | open | Your bank deposit is not your commission | Agent | posted |
| 34 | open | Empty between tenants. Still deductible. | Property | posted |
| 35 | open | Inherited the house? The bright-line test does not apply. | Property | posted |
| 36 | open | Year one on commission is not tax free. It is deferred. | Agent | posted |
| 37 | open | You can claim the paint. You cannot claim the weekend. | Property | posted |
| 38 | open | Under $1,000 comes off in full. Unless you bought six at once. | Property | posted |
| 22 | open | This year's provisional tax is sized on last year's income | Agent | posted |
| 39 | open | Not every body corporate levy is deductible | Property | posted |
| 40 | open | Bought off the plans? Your bright-line clock started early. | Property | posted |
| 41 | open | The drive to the office is not a business trip | Agent | posted |
| 42 | open | Renting to family at mates' rates caps your deductions | Property | posted |
| 43 | open | Flatmate in your own home? The rent is income. | Property | posted |
| 46 | open | The bond is not income. Until you keep some of it. | Property | posted |
| 19 | open | The marketing you pay for is deductible. If it stays paid by you. | Agent | posted |

Each draft's header says when it lands best and which other posts to keep it
away from. Where a draft says to leave some weeks between it and another post,
check `POSTED.md` and skip it for now if the other one went out in the last
fortnight.

### What is different about the 30 December drafts (70 to 127)

- **The caption is finished copy, not a sketch.** Use it as written. Change it
  only where a figure or rule has moved since it was drafted.
- **The slides are already laid out** in `built/<slug>.html`. Copy that file,
  verify every line in the draft's list, correct the copy where needed, then
  apply the cover and render as BUILD.md says. Nothing in `built/` has been
  verified on the day, and it has no cover on it yet, on purpose.
- Headline breaks were measured in the brand fonts and every slide was
  rendered and checked for overflow. Look at the render anyway.
- **IS 26/14 (20 November 2026) is the source for posts 100, 101 and 102.** It
  finalised a draft and uses a mortgage broker as a worked example: upfront,
  trail and refix commission from lenders is exempt from GST. It says nothing
  about GST already returned, registration, or GST on costs. Do not fill those
  gaps.
- **85, 92 and 104 were withdrawn by Felix before they went live** because their
  sources were old or could not be read. Do not redraft those topics.
- 115 to 119 speak to brokers about their investor clients.

### What is different about the 13 November drafts

They were written after checking each topic against Inland Revenue's site, and
every **Verify before building** list carries the wording found that day and
the page it was found on. That makes them better starting points. It does not
make them verified: BUILD.md's rule still applies in full, and each run
confirms every figure and rule itself before building.

Several drafts carry a **DO NOT STATE** list. Those are points the topic
invites that could not be confirmed against an Inland Revenue source. They are
as much a part of the draft as the slides.

Three things came out of that research that a run should know:

- **Post 28 (legal fees) contradicts the practice website.** IR264 allows
  legal fees on buying a rental where total legal fees for the year are $10,000
  or less. The site's rental deductions guide lists legal costs of buying under
  what cannot be claimed. Build from IR264 and say so in the report.
- **The early payment discount is not 6.7%.** It is reset each year: 4.25% for
  the 2027 income year. Post 36 uses it.
- **The bond-for-damage question is unsettled on Inland Revenue's own pages**
  (IR264 says not income; an older web page says income). Post 46 has a slide
  that is only built if that is resolved.

### Held back

Drafted, and not to be built until the condition is met.

| File | Hold until | Topic | Why held |
| --- | --- | --- | --- |
| 06 | 2027-01-07 | The 15 January provisional tax instalment | Only useful in the week or two before 15 January. Re-angle to the commission cycle when it runs. |
| 10 | 2027-03-16 | Healthy Homes work: deductible repair or capital | Written to lead into the 31 March year end, when the timing of the spend still matters. |

When a dated hold comes round, build the post, re-verify its figures as usual —
a draft parked for months is more likely to have gone stale, not less — and
mark it `posted` in this table.

### Keeping the mix right

Felix's direction: property leads. On 30 December 2026 he asked for a batch of
30 rental and 20 mortgage broker posts, leaning further towards rental owners.
Counting everything not yet posted, including the two dated holds, the library
stands at 57 property and 29 on the other side (17 broker rows are open and two
wait for a window; the rest are the remaining agent posts).

When the bank next needs topping up, draft for rental owners and mortgage
brokers.

## The mortgage broker audience

Added 30 December 2026 at Felix's request. Self-employed brokers and advisers,
paid commission by lenders, usually through an aggregator. Some posts are about
their own tax. Others (115 to 119) are about their property investor clients:
what to set up, ask or forward so the client's tax is right. Those are written
to be shared.

Brokers are **not** real estate agents for tax. IR830 does not cover them, and
Inland Revenue's schedular payment pages do not mention mortgage brokers. Do
not carry an agent rule across without a source of its own. The two gaps still
open: whether mortgage commission is a schedular payment, and how a broker's
licence, registration and training costs are treated. Neither is to be stated.

Commission clawback stays off the list. Felix removed it on 19 November 2026.

## The agent audience is real estate agents, not tradies

Changed 9 November 2026. Every **Agent** row is written for
a self-employed real estate salesperson paid lumpy commission by an agency —
not for builders, plumbers or electricians. The task prompt carries this too.

Posts 01 to 18 were drafted for a tradie and consultant audience. Posts 19
onward were written for agents and need no re-angling. For the older ones,
re-angle a draft before building it: change the examples, the caption framing and the
hashtags. The tax rules in the **Verify before building** sections are unchanged
and still apply.

How the drafted non-property posts fare against the new audience:

| # | Post | Fit | What it needs |
| --- | --- | --- | --- |
| 08 | Vehicle: kilometre rates | Strongest | Barely needs changing. Driving between viewings is the job. Swap the examples to open homes and appraisals. |
| 01 | $60,000 GST rolling 12 months | Strong | Better for agents than tradies — one big settlement can cross it mid-year. Rewrite slide 5's ledger as commission on two settlements. |
| 06 | 15 January provisional tax | Strong | A strong year drives next year's instalments. Re-angle to the commission cycle. Still held until 2027-01-07. |
| 14 | Entertainment and your own lunch | Strong | Client lunches, open home catering, closing gifts. Swap the Christmas-do framing for vendor entertaining. |
| 16 | Interest and penalties | Good | Lands well after a big commission year. Minor reframing. |
| 04 | Home office | Good | Agents work from home between viewings. Minor reframing. |
| 15 | GST payments or invoice basis | Marginal | Built on being paid late on 30-day terms. Agents are paid by the agency on settlement, so the pain is weaker. Rework around settlement timing straddling a GST period, or leave it. |
| 12 | Schedular payment withholding rate | Good | Re-angle the examples to commission from an agency. Depends on the schedular payment question — confirm it against IR830 on the day (see below). |
| 17 | Bad debts | **Retired** | Moved to `queue/retired/`. An unpaid-customer problem; agents are paid by the agency. |
| 18 | Investment Boost | **Retired** | Moved to `queue/retired/`. Aimed at buying plant; agents buy little that qualifies. |

### Inland Revenue has published guidance for real estate salespeople

Found 13 November 2026, and worth reading before any agent-side post:

- **IR830, "Income tax and GST in the real estate industry"** (August 2026) —
  https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir800---ir899/ir830/ir830.pdf
- **IR830A, "Business expenses in the real estate industry"** (August 2026) —
  https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir800---ir899/ir830a/ir830a.pdf
- Both are linked from https://www.ird.govt.nz/topics/working-in-the-real-estate-industry

### The schedular payment question

The task prompt says it is not established that a salesperson's commission is
a schedular payment, and tells a run to resolve it against schedule 4 of the
Income Tax Act or current Inland Revenue guidance before relying on it.

IR830 is current Inland Revenue guidance, and as read on 13 November 2026 it
says: "Commissions paid to real estate salespersons/agents are schedular
payments and tax is usually withheld at a rate of 20%", and "Tax is worked out
on the GST exclusive amount." That sentence was confirmed word for word on
14 November 2026 by a second, independent read of the PDF.

**The position as at 14 November 2026: resolved, and the task prompt now says so.** A run building a
post that depends on it — 12, 20, 33 and one slide of 36 — opens IR830 itself,
confirms the sentence, and quotes it. If IR830 cannot be read on the day, or
no longer says that, the post is skipped. The earlier note in this file that
Felix confirmed the point on 9 November is not a substitute for the source.

For post 12 specifically: the rate IR830 gives is the usual one, and the
draft's point is that the rate can be chosen. Confirm the minimum and the
no-notification rate on the IR330C as the draft says, and take the standard
rate for real estate from IR830, not from the IR330C's table, which does not
name real estate.

## Audit of 14 November 2026

A pass over the figures that sit in post *titles*, since a wrong title is a
wrong premise rather than a wrong detail. Findings are written into the drafts
themselves as `CONFIRMED` or `CHECKED` blocks. Every one still gets rechecked
on the day — a confirmation here is a head start, not a dispensation.

| Post | Claim in the title | Outcome |
| --- | --- | --- |
| 59 | $10,001 of trust profit is taxed at 39%, all of it | **Confirmed.** IRD's 2024 Special Report: trusts over $10,000 pay 39% "on all of their trustee income". A de minimis threshold, not a band. Measurement caveats added to the draft. |
| 38 | Under $1,000 in full, unless you bought six at once | **Half confirmed.** The same-supplier proviso is real and is in IR260 (Sept 2026) p.21. But IR260 does not say the items are totalled against $1,000, and IR264 omits the condition entirely. The draft now forbids the group-total framing. |
| 60 | Moving the rental into your trust no longer restarts the clock | **Needs its conditions.** Rollover relief is real from 1 July 2024, but only where every beneficiary has been associated with the transferor for 2 years, and once per 2-year period. The flat hook overstates it; the draft now says the qualifying sub cannot be cut. |
| 35 | Inherited the house? The bright-line test does not apply | **Supported, narrowly.** The deceased-estate page is flat ("also not taxable under the bright-line test"); the general inheriting page says "does not usually apply". Keep to the deceased-estate wording and keep the buy-out exception on slide 4. |
| 67 | Subdividing does not restart your bright-line clock | **Supported** for a sole owner — the start-date table gives "The original date of registration for the undivided property". Co-owned and partitioned land has exceptions; do not generalise. |
| 23 | A room on Airbnb: the first $65 a night is not income | **Rate still current, but it is a 2025-26 rate.** No 2026-27 rate published as at 14 Nov 2026. The year must appear on the slide. |
| 45 | A boarder paying $245 a week or less is not taxable | **Same.** $245 is the 2025-26 rate; no newer one published. The $237 for 2024-25 is not on the page — drop it. |
| 25 | Airbnb collects 15% GST. You may get 8.5% back. | **Confirmed.** 15% collected, 6.5% to IRD, 8.5% passed to a host who is not registered. |

One thing this pass did **not** settle, now resolved:

- **The "2 years for sales on or after 1 July 2024" qualifier. Resolved
  13 December 2026.** IR1229 (March 2026 edition) was opened on that run and
  states at p.6: "For residential property sold on or after 1 July 2024, the
  bright-line test looks at whether your bright-line end date for the property
  is within 2 years of your bright-line start date." The same wording, without
  "residential", is on the bright-line property rule page
  (https://www.ird.govt.nz/property/buying-and-selling-residential-property/the-brightline-property-rule),
  which adds "For property sold before 1 July 2024, different timeframes
  apply." QB 25/11 (9 May 2025) puts it as a condition: the 2-year test
  "potentially applies only if" you "dispose of the residential land on or
  after 1 July 2024". The date may now go beside the period on a slide,
  rechecked on the day like any other figure. Note the start-and-end-dates
  page alone does not carry the qualifier in its body text.

One environment note, because it cost time: this sandbox's proxy answers a raw
`curl` to ird.govt.nz with a 403 on CONNECT. Every Inland Revenue URL in this
queue looks dead to curl and none of them are. Use the web fetch tools.

### Removed posts

- **21, commission clawback.** Removed at Felix's request on 19 November 2026.
  It was held because no Inland Revenue guidance could be found on whether a
  repaid commission is deducted in the year of repayment or the earlier return
  is amended, and that needed Felix rather than another search. Removed
  outright rather than retired: unlike the `retired/` posts, its unresolved
  question was the post, so there is nothing to restart from.

### Retired posts

`queue/retired/` holds posts withdrawn when the audience changed. They are kept,
not deleted, because their research and sources were checked and are sound — if
the audience ever widens again, start from those files. **Never build from
`queue/retired/`.**

## Build notes learned from earlier runs

- Force line breaks in headlines with `<br>` and then **look at the render** —
  the browser will still re-wrap a line that is too wide and strand a single
  word. Both headline faults found so far were this.
- `.tag.red` and `.dark .tag` have equal CSS specificity, so `.tag.red` wins on
  a dark slide and renders dark red on dark ink. Put red tags on light slides only.
- `.verdict` is a fixed red and has no `max-width`, so it overflows past about
  22 characters. Keep it short, and only use it for genuinely bad news.
- `.big` is always green. Only use it for a number the reader gains.
- The repo is shared with an unrelated project that force-pushes, which leaves
  the local branch ref in a state where `git push origin main` is rejected as
  non-fast-forward even though `git ls-remote` shows your commit's parent as the
  tip. Pushing the explicit refspec works and is a fast-forward:
  `git push origin HEAD:refs/heads/main`. Never force-push here — the other
  project's commits are in the same history.
- Ledger row labels wrap at about 17 characters and will strand a word. Add
  `style="max-width:none;white-space:nowrap"` to each `.lab` and keep labels
  under about 24 characters. Every label in drafts 19 to 69 was measured in
  the brand fonts and fits on one line at that setting.
- Headline line breaks in drafts 19 to 69 were also measured in the brand
  fonts and every line fits inside the slide. That is not a reason to skip
  looking at the render. If a figure changes on the day, the line it sits on
  changes width with it.
- A ledger on a light slide puts `.fig.red` (a pale red made for dark ink) on
  paper. Keep ledgers on dark slides.
