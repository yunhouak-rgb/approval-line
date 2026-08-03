#!/usr/bin/env python3
from build import shell, write

LEGAL = ('<p class="mono" style="color:var(--muted)">Orientation, not legal advice. '
         'For your own case, consult a Korean labor attorney or a 노무사.</p>')

# ------------------------------------------------------------- WORK HOURS
a = f"""
<article><div class="wrap">
<h1>Korean working hours: the 52-hour week, and what it does and doesn't cover</h1>
<div class="meta"><span class="mono">Hours</span><span class="mono">6 min read</span></div>

<p>Korea's statutory limit is 40 hours a week of regular work plus up to 12 hours of overtime,
giving the widely quoted 52-hour cap. It applies to workplaces with five or more employees, and
it is a legal ceiling rather than a target.</p>

<h2>What the cap actually constrains</h2>
<p>The 52 hours is a weekly limit on hours you are directed to work. Overtime beyond 40 must be
paid at a premium — a minimum of 1.5&times; ordinary wage, with higher multipliers for night work
and holidays, which can stack.</p>
<table>
<tr><th>Category</th><th>Minimum premium</th></tr>
<tr><td>Overtime (beyond contracted hours)</td><td>1.5&times;</td></tr>
<tr><td>Night work (roughly 22:00–06:00)</td><td>additional 0.5&times;</td></tr>
<tr><td>Work on a designated holiday</td><td>1.5&times;, rising for longer holiday work</td></tr>
</table>

<h2>The gap between the law and the day</h2>
<p>Three mechanisms explain why people still report long hours despite the cap:</p>
<ul>
<li><strong>Flexible-hours schemes.</strong> Companies can average hours over a settlement period
under defined arrangements, so a heavy week is offset by a lighter one rather than breaching the
cap.</li>
<li><strong>Fixed overtime allowances (포괄임금).</strong> A contract may bundle a set number of
overtime hours into the salary. If your contract does this, check how many hours it covers —
beyond that number, additional pay is still owed.</li>
<li><strong>Unrecorded work.</strong> Time that never enters the system is the real source of the
gap, and it is also the thing that is hardest to recover later.</li>
</ul>

<h2>Exemptions worth knowing</h2>
<p>Workplaces with fewer than five employees fall outside much of the working-hours and overtime
framework. Certain managerial and supervisory roles are also treated differently. If you are being
told the cap does not apply to you, that claim has a specific legal basis — ask what it is.</p>

<blockquote>Whatever the arrangement, keep your own record of hours. Company systems are usually
accurate; the disputes that arise are almost always about the periods that were never entered.</blockquote>

<h2>What to check in your contract</h2>
<ol>
<li>Contracted weekly hours, and whether a fixed overtime allowance is included.</li>
<li>If it is, how many hours that allowance is deemed to cover.</li>
<li>Whether you are on a flexible or discretionary hours scheme, and over what settlement period.</li>
<li>How hours are recorded, and whether you can see your own record.</li>
</ol>

{LEGAL}
</div></article>

<section class="cta"><div class="wide">
  <h2>Hours are downstream of how work is approved</h2>
  <p>Most avoidable overtime in a Korean office comes from documents moving late, not from
  volume of work.</p>
  <a class="btn" href="/titles">See how the approval line works</a>
</div></section>
"""
write("working-hours.html", shell(
 "Korean working hours — the 52-hour week explained",
 "Korea's 40+12 hour statutory limit, overtime and night-work premiums, why long hours persist despite the cap, fixed overtime allowances, and what to check in your contract.",
 "/working-hours", a))

# ------------------------------------------------------- KOREA VS JAPAN
a = """
<article><div class="wrap">
<h1>Korean vs Japanese work culture: the differences that matter at your desk</h1>
<div class="meta"><span class="mono">Comparison</span><span class="mono">7 min read</span></div>

<p>From the outside the two look similar: hierarchical, formal, long-hours, seniority-conscious.
People who have worked in both usually describe them as quite different to be inside. Here is
where the divergence actually shows up.</p>

<h2>Speed and direction of decisions</h2>
<p>Japanese organizations are associated with 稟議 (ringi) — consensus assembled broadly and
horizontally before a decision, slow to start and stable once made. Korean organizations are more
vertical: the approval line runs upward, decisions can be reversed quickly from the top, and a
change of direction propagates faster.</p>
<p>The practical difference for you: in a Japanese setting the risk is that nothing starts; in a
Korean setting the risk is that something restarts.</p>

<h2>Tolerance for change mid-course</h2>
<p>Korean organizations generally accept — and expect — plans to be revised while in flight.
Where a Japanese counterpart may treat a mid-course change as a planning failure, a Korean one
often treats it as responsiveness. Working across the two, this is the most common source of
mutual frustration, and it is worth naming explicitly rather than absorbing.</p>

<h2>Distance between ranks</h2>
<p>Both are hierarchical, but the texture differs. Korean hierarchy is more explicitly encoded —
in the rank on the card and in the grammar of address — and at the same time more personal:
managers are expected to take an interest in people's lives in a way that would read as intrusive
in many Japanese offices. Formality and closeness coexist here in a combination that surprises
people arriving from either direction.</p>

<h2>Job scope</h2>
<p>Japanese employment has traditionally been membership-based: you join a company, and your role
rotates. Korean employment has moved further toward defined roles and lateral hiring, so job
descriptions mean more and mid-career moves are less penalized. Both systems are shifting, but
the current gap is real.</p>

<h2>After hours</h2>
<p>The drinking culture stereotype attaches to both and has weakened in both. In Korea the change
has been faster and more visible over the past decade, particularly among younger managers.</p>

<h2>If you are working across both</h2>
<ul>
<li><strong>Do not translate one hierarchy into the other.</strong> A 部長 and a 부장 sit at
similar heights, but the authority attached and the speed of escalation differ.</li>
<li><strong>Budget different lead times.</strong> The same request needs longer to start on the
Japanese side and longer to stay stable on the Korean side.</li>
<li><strong>Confirm decisions in writing on both sides.</strong> For opposite reasons — one
because agreement was distributed, the other because it may move.</li>
</ul>

<blockquote>The useful mental model: consensus first versus approval first. Almost every other
difference follows from that one.</blockquote>

<p>Both descriptions are defaults, not laws. Company, industry, and generation vary more than
nationality does, and a Korean startup and a Korean conglomerate differ from each other more than
either differs from a Japanese equivalent of the same type.</p>
</div></article>
"""
write("korea-vs-japan.html", shell(
 "Korean vs Japanese work culture — the differences that actually matter",
 "How Korean and Japanese work cultures differ in practice: vertical approval versus horizontal consensus, tolerance for mid-course change, job scope, and how to work across both.",
 "/korea-vs-japan", a))

# --------------------------------------------------------------- SALARY
a = f"""
<article><div class="wrap">
<h1>Salary in Korea: how the number is built, and what you actually take home</h1>
<div class="meta"><span class="mono">Pay</span><span class="mono">7 min read</span></div>

<p>Comparing a Korean salary offer to one from another country using the headline figure will
mislead you in both directions. The structure of Korean pay is different enough that the same
number can mean noticeably different things.</p>

<h2>The headline figure is annual and inclusive</h2>
<p>Korean pay is quoted as 연봉 — an annual figure. Depending on the employer it may already
include fixed allowances, a fixed overtime component, and at some companies a portion attributable
to severance. Two offers with the same 연봉 can differ materially in monthly cash.</p>
<p>The single question that resolves this: ask for the monthly payslip breakdown for the offer.
It is a normal request and the answer is a document, not an opinion.</p>

<h2>What comes out before you see it</h2>
<p>Four statutory deductions apply to employees, split between employee and employer:</p>
<ul>
<li><strong>National pension</strong> — contributions are capped above a ceiling.</li>
<li><strong>National health insurance</strong>, with a long-term care component attached.</li>
<li><strong>Employment insurance</strong> — this is what funds parental leave benefit and
unemployment benefit, so enrolment matters beyond the deduction.</li>
<li><strong>Income tax and local income tax</strong>, withheld monthly and reconciled in the
year-end settlement (연말정산), which frequently produces a refund.</li>
</ul>
<p>Foreign employees are generally covered by the same system, with some pension arrangements
varying by nationality under bilateral social security agreements. If your country has one, it can
affect both contributions and what you can reclaim on leaving.</p>

<h2>The flat tax election</h2>
<p>Foreign workers may be able to elect a flat rate on Korean-source employment income instead of
the progressive schedule, for a limited number of years from starting work in Korea. Whether it is
advantageous depends entirely on your income level and deductions — at lower incomes the
progressive route is often better. This is worth running both ways rather than assuming.</p>

<h2>What is negotiable, and what is not</h2>
<table>
<tr><th>Usually movable</th><th>Usually fixed</th></tr>
<tr><td>Starting rank (직급)</td><td>The pay band attached to a rank</td></tr>
<tr><td>Start date</td><td>Statutory deductions</td></tr>
<tr><td>Sign-on or relocation support</td><td>The bonus scheme itself</td></tr>
<tr><td>Job title</td><td>Company-wide allowances</td></tr>
</table>
<p>Rank is the most under-negotiated item in Korean offers and the most consequential, because it
sets your position in the band and your promotion clock. It is far easier to set at offer stage
than to change later.</p>

<blockquote>If you can only ask for one thing, ask about rank rather than about base.</blockquote>

<h2>Comparing across countries</h2>
<p>Before comparing, normalize three things: the monthly net figure, the value of employer-side
contributions, and severance accrual. A Korean offer that looks lower on the headline can be close
or ahead once the last of those is counted, and it is the one people forget.</p>

{LEGAL}
</div></article>

<section class="cta"><div class="wide">
  <h2>Severance is part of the package</h2>
  <p>It accrues from year one and is owed on resignation. Work out roughly what it comes to.</p>
  <a class="btn" href="/severance-pay">Open the severance calculator</a>
</div></section>
"""
write("salary.html", shell(
 "Salary in Korea — how the number is built and what you take home",
 "How Korean salary offers are structured: the inclusive 연봉 figure, the four statutory deductions, the flat tax election for foreign workers, and what is actually negotiable.",
 "/salary", a))

# ------------------------------------------------------------------ 404
a = """
<article><div class="wrap">
<h1>That page isn't here</h1>
<p>The link may be old, or the address may have a typo. These are the most-used pages:</p>
<ul>
<li><a href="/titles">Korean job title decoder</a></li>
<li><a href="/severance-pay">Severance pay calculator</a></li>
<li><a href="/what-its-like">What it's actually like to work for a Korean company</a></li>
<li><a href="/interview-questions">Korean job interview questions</a></li>
<li><a href="/">Everything else</a></li>
</ul>
</div></article>
"""
write("404.html", shell("Page not found — The Approval Line",
  "That page isn't here. Links to the main guides on how Korean companies work.",
  "/404", a))
