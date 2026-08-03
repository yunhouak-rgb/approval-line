#!/usr/bin/env python3
from build import shell, write, stamp_row

LEGAL = ('<p class="mono" style="color:var(--muted)">Orientation, not legal advice. '
         'For your own case, take it to a Korean labor attorney or a 노무사 '
         '(certified labor affairs consultant).</p>')

# ------------------------------------------------------- SEVERANCE CALCULATOR
a = f"""
<article><div class="wrap">
<h1>Korean severance pay (퇴직금): how it is calculated, with a calculator</h1>
<div class="meta"><span class="mono">Tool + guide</span><span class="mono">Updated 2026</span></div>

<p>Severance in Korea is statutory, not a negotiated benefit. If you have worked for the same
employer for a year or more, averaging 15 hours a week or more, you are owed it — including if
you resign, and including if you are a foreign national.</p>

<div class="tool">
  <div class="bar"><span class="mono">Estimate 퇴직금</span><span class="mono" id="st"></span></div>
  <div class="body">
    <label class="mono" for="w">Total pay received in your last 3 months (KRW)</label>
    <input id="w" type="text" inputmode="numeric" placeholder="e.g. 15000000" aria-label="Total pay in last three months">
    <label class="mono" for="d" style="display:block;margin-top:16px">Days worked in those 3 months</label>
    <input id="d" type="text" inputmode="numeric" placeholder="e.g. 92" aria-label="Calendar days in the period">
    <label class="mono" for="b" style="display:block;margin-top:16px">Regular bonus received over the last 12 months (KRW, optional)</label>
    <input id="b" type="text" inputmode="numeric" placeholder="e.g. 6000000" aria-label="Annual regular bonus">
    <label class="mono" for="l" style="display:block;margin-top:16px">Annual leave allowance for the last 12 months (KRW, optional)</label>
    <input id="l" type="text" inputmode="numeric" placeholder="e.g. 1200000" aria-label="Annual leave allowance">
    <label class="mono" for="y" style="display:block;margin-top:16px">Total days of service</label>
    <input id="y" type="text" inputmode="numeric" placeholder="e.g. 1095" aria-label="Total days employed">
    <div class="res" id="out" style="margin-top:20px">
      <div class="row"><div class="en">Wage total used (3 months + prorated bonus)</div><div class="kr" id="r0">—</div></div>
      <div class="row"><div class="en">Average daily wage (평균임금)</div><div class="kr" id="r1">—</div></div>
      <div class="row"><div class="en">Estimated severance</div><div class="kr" id="r2">—</div></div>
      <div class="row"><div class="hint" id="r3">Enter the three figures above. This is an estimate,
      not a payslip.</div></div>
    </div>
  </div>
</div>

<h2>The formula</h2>
<p>Statutory severance is thirty days of average wage for each year of service:</p>
<blockquote>average daily wage &times; 30 &times; (total days of service &divide; 365)</blockquote>
<p>The average daily wage (평균임금) is the total pay you received in the three months before you
left, divided by the number of calendar days in that period — calendar days, not working days.
"Total pay" means what was actually paid, which is why bonuses and allowances landing in that
window raise the figure.</p>

<h2>What counts as "total pay"</h2>
<p>This is where most self-calculations go wrong. The three-month wage total is not just your
base salary. Regular bonuses and annual leave allowance are added in at 3/12 of their annual
amount — because they were earned across the year, not only in those three months. On a salary
with a ₩6,000,000 annual bonus, including it correctly adds roughly ₩1,500,000 to the wage total
and a meaningful amount to the final figure.</p>
<p>Conversely, periods of maternity leave, parental leave, or work-related injury are excluded
from the three-month averaging window, along with the pay received during them — otherwise a
period of reduced pay would drag your severance down.</p>

<h2>The rule people miss</h2>
<p>If the average wage comes out lower than your ordinary wage (통상임금) — your regular fixed
pay for contracted hours — the ordinary wage is used instead. This protects anyone whose final
three months happened to be light on variable pay. If you took unpaid leave or had reduced hours
just before leaving, check both figures.</p>

<h2>Retirement pension plans (DB and DC)</h2>
<p>Many employers have moved from a lump-sum severance system to a retirement pension: a defined
benefit (DB) plan, which pays out on broadly the same basis as above, or a defined contribution
(DC) plan, where the employer pays into an account in your name each year and the final amount
depends on investment returns. Which one you are on changes what you receive and how you receive
it. Ask HR which plan applies to you — it is a one-line answer they have on file.</p>

<h2>Five things worth confirming before you resign</h2>
<ol>
<li><strong>Your service start date on record.</strong> Probation normally counts. Verify it does
in your case.</li>
<li><strong>Whether severance is folded into your stated salary.</strong> Some contracts do this.
It changes what you are actually owed on top.</li>
<li><strong>Unused annual leave.</strong> Paid out separately from severance.</li>
<li><strong>The payment deadline.</strong> Severance is generally due within fourteen days of
leaving unless both sides agree otherwise.</li>
<li><strong>Tax treatment.</strong> Severance is taxed under a separate, generally favourable
regime rather than as ordinary income.</li>
</ol>

<h2>If you are leaving Korea</h2>
<p>Severance is owed regardless of nationality or visa. Make sure your bank account stays open
until payment lands, and settle the national pension lump-sum refund question separately — it is
a different entitlement with different rules and different timing.</p>

{LEGAL}
</div></article>

<script>
var ids=['w','d','b','l','y'],E={{}};
ids.forEach(function(i){{{{E[i]=document.getElementById(i);}}}});
function num(el){{{{return parseFloat((el.value||'').replace(/[^0-9.]/g,''))||0;}}}}
function won(n){{{{return '\u20A9'+Math.round(n).toLocaleString('en-US');}}}}
function calc(){{{{
  var W=num(E.w),D=num(E.d),B=num(E.b),L=num(E.l),Y=num(E.y);
  var r0=document.getElementById('r0'),r1=document.getElementById('r1'),
      r2=document.getElementById('r2'),r3=document.getElementById('r3');
  if(!W||!D){{{{r0.textContent=r1.textContent=r2.textContent='\u2014';return;}}}}
  var total=W+B*3/12+L*3/12, avg=total/D;
  r0.textContent=won(total); r1.textContent=won(avg);
  if(!Y){{{{r2.textContent='\u2014';return;}}}}
  r2.textContent=won(avg*30*(Y/365));
  r3.textContent = Y<365
    ? 'Under one year of service \u2014 statutory severance generally does not apply.'
    : 'Estimate only. If your daily ordinary wage (\ud1b5\uc0c1\uc784\uae08) is higher than the average daily wage above, the higher figure is used by law.';
  document.getElementById('st').textContent='calculated';
}}}}
ids.forEach(function(i){{{{E[i].addEventListener('input',calc);}}}});
</script>

<section class="cta"><div class="wide">
  <h2>Leaving? Read the resignation sequence</h2>
  <p>Notice periods, handover expectations, and the two documents to ask for on your way out.</p>
  <a class="btn" href="/quitting">How to resign in Korea</a>
</div></section>
"""
write("severance-pay.html", shell(
 "Korean severance pay (퇴직금) calculator and explanation",
 "How Korean statutory severance pay is calculated, with a calculator: average wage formula, the ordinary wage floor, DB vs DC retirement pensions, and what to confirm before you resign.",
 "/severance-pay", a))

# ------------------------------------------------------------- ANNUAL LEAVE
a = f"""
<article><div class="wrap">
<h1>Annual leave in Korea (연차): how many days you actually get</h1>
<div class="meta"><span class="mono">Leave</span><span class="mono">6 min read</span></div>

<p>Korean annual leave is statutory and formula-driven, which means the number of days you are
entitled to is not a matter of company generosity. It is also structured differently in your
first year than afterwards, which is where most of the confusion sits.</p>

<h2>The entitlement</h2>
<table>
<tr><th>Situation</th><th>Days</th></tr>
<tr><td>Less than one year of service</td><td>One day for each full month worked, up to 11</td></tr>
<tr><td>One year, with 80%+ attendance</td><td>15 days</td></tr>
<tr><td>Every 2 further years of service</td><td>+1 day, capped at 25</td></tr>
</table>
<p>So: 15 days at year one, 16 at year three, 17 at year five, and so on to the cap. Workplaces
with fewer than five employees are outside this part of the Labor Standards Act, which is the
single biggest exception to be aware of.</p>

<h2>Leave expires — and then becomes money</h2>
<p>Annual leave generally lapses one year after it accrues. Unused days are normally paid out as
연차수당 (leave allowance), unless your employer has run a formal usage-promotion process
requiring you to schedule the days and you did not.</p>
<p>That process is common and legitimate: HR asks you in writing to nominate dates, you don't,
and the payout obligation can fall away. If you receive a form asking you to plan your leave,
that form is the thing that decides whether unused days turn into cash.</p>

<h2>The part that surprises people</h2>
<p>Public holidays are separate from annual leave for most employees — you should not be asked to
spend annual leave on Chuseok. Sick leave, however, is generally <em>not</em> a separate statutory
entitlement in Korea. Unless your company provides it, sick days come out of annual leave. This
is the reverse of what many arrivals expect, and it is worth planning around.</p>

<blockquote>Practical rule: keep several days in reserve for illness, because there is often no
other pot to draw from.</blockquote>

<h2>Taking it without friction</h2>
<p>The entitlement is legal; the timing is social. Two habits make leave requests easy: give more
notice than feels necessary, and pair the request with who is covering. A request that arrives
with the coverage already arranged is approved almost automatically, because it removes the only
question your manager actually has.</p>
<p>Note also that leave requests travel the same approval line as everything else, so a request
submitted the day before is not late by your standards — it is late by the system's.</p>

{LEGAL}
</div></article>
"""
write("annual-leave.html", shell(
 "Annual leave in Korea (연차) — how many days you actually get",
 "Korean statutory annual leave explained: 11 days in year one, 15 after, +1 every two years to a cap of 25, when unused days are paid out, and why sick leave usually comes out of the same pot.",
 "/annual-leave", a))

# ------------------------------------------------------------ PARENTAL LEAVE
a = f"""
<article><div class="wrap">
<h1>Maternity, paternity and parental leave in Korea</h1>
<div class="meta"><span class="mono">Leave</span><span class="mono">Updated 2026</span></div>

<p>Korea's family leave entitlements were substantially expanded in amendments that took effect on
23 February 2025, and they apply to foreign employees on the same basis as Korean nationals. The
system has three separate pieces, which people frequently merge into one.</p>

<h2>1. Maternity leave (출산전후휴가)</h2>
<p>90 days around childbirth, of which at least 45 must fall after the birth. For multiple births
it is 120 days, with at least 60 after. It is paid — the employer covers the first portion and
employment insurance covers the remainder, subject to a cap.</p>

<h2>2. Spouse's leave at childbirth (배우자 출산휴가)</h2>
<p>Doubled from 10 days to <strong>20 paid days</strong> in the 2025 amendments. The window to use
it widened from 90 to 120 days after the birth, and it can be split into several separate periods
rather than taken in one block. Smaller "priority-support" employers can claim government wage
subsidy for the full 20 days.</p>

<h2>3. Parental leave (육아휴직)</h2>
<p>Up to one year per parent for a child aged 8 or under (or not yet past the second grade of
elementary school). Under the amended law, an <strong>additional six months</strong> is available
in defined cases — most commonly where each parent takes at least three months — bringing the
maximum to 18 months. Combined across both parents, that is where the "three years" headline in
press coverage comes from, once reduced-hours arrangements are included.</p>

<h3>What it pays</h3>
<p>Parental leave benefit comes from employment insurance, not your employer, and it steps down
over time. For the general case, months 1–3 are paid at your monthly ordinary wage capped at
₩2,500,000; months 4–6 at ordinary wage capped at ₩2,000,000; with a floor of ₩700,000. Later
months and special cases — single parents, both-parents arrangements — are calculated differently
and can be more generous.</p>
<p>You must take at least 30 days of parental leave for the same child to qualify for the benefit.</p>

<h2>Reduced hours instead of leave</h2>
<p>Unused parental leave converts into a reduced-working-hours entitlement at a favourable ratio,
and the minimum block for reduced hours was shortened to one month. For many people this is the
more usable option, and it is the one least often explained.</p>

<h2>What to do first</h2>
<ol>
<li>Confirm your employment insurance enrolment. The benefit comes from there, so enrolment is
the gate.</li>
<li>Ask HR for the company's own procedure and lead time — the statutory right is national, the
paperwork is local.</li>
<li>Plan the sequence with your partner before applying. The extension and the higher benefit
rates depend on how the two leaves are arranged relative to each other.</li>
</ol>

{LEGAL}
</div></article>
"""
write("parental-leave.html", shell(
 "Maternity, paternity and parental leave in Korea (2026)",
 "Korean family leave for employees including foreign nationals: 90 days maternity, 20 days spouse leave after the 2025 amendments, up to 18 months parental leave, and what the benefit actually pays.",
 "/parental-leave", a))

# ---------------------------------------------------------------- QUITTING
a = f"""
<article><div class="wrap">
<h1>Resigning from a Korean company: the sequence</h1>
<div class="meta"><span class="mono">Exits</span><span class="mono">6 min read</span></div>

<p>You can resign from any job in Korea. What varies is how long the employer can hold you to the
notice period, and how much goodwill you keep on the way out — which matters more here than in
most markets, because reference checks between Korean employers are informal, common, and candid.</p>

<h2>Notice</h2>
<p>Your contract or the company rules will state a notice period, commonly 30 days. Under the
Civil Act, if you resign and the employer does not accept it, the resignation still takes effect
after a set period — roughly one month, depending on how you are paid. In practice almost all
resignations are agreed rather than fought, and the negotiation is about the leaving date.</p>

<h2>The order of operations</h2>
<div style="margin:24px 0">{stamp_row(["Verbal","Written","Handover","Last day"], signed=1)}</div>
<ol>
<li><strong>Tell your direct manager first, verbally, in private.</strong> Skipping this is the
single most damaging thing you can do to a working relationship. Do not let HR, a colleague, or a
system notification be the first to know.</li>
<li><strong>Then submit it in writing.</strong> A short 사직서 stating your intended last working
day. No reasons are required and short is better.</li>
<li><strong>Propose the handover.</strong> Arriving with a written handover plan converts the
conversation from loss to logistics, and is what a good exit is remembered for.</li>
<li><strong>Confirm the settlement.</strong> Severance, unused annual leave, and any outstanding
allowances.</li>
</ol>

<h2>Two documents to ask for before you go</h2>
<ul>
<li><strong>경력증명서</strong> — certificate of employment, stating your dates and role. You will
need it for future employers and for some visa processes. It is far easier to obtain while you
still have a working relationship.</li>
<li><strong>Your final payslip and severance calculation</strong> — in writing, so you can check it.</li>
</ul>

<h2>If you are on an employer-sponsored visa</h2>
<p>Leaving the job affects your status, and there are reporting obligations with deadlines. Handle
this before you resign rather than after. The relevant deadlines are short and the consequences of
missing them are administrative rather than negotiable.</p>

<h2>The counter-offer</h2>
<p>Common, and worth thinking about in advance rather than in the room. Accepting one usually
resets nothing structural — the reason you were leaving is generally still there in six months —
and it marks you as someone who considered leaving. That is a judgment call, but make it before
you are being asked.</p>

<blockquote>The exit people remember is the handover, not the resignation. Spend your effort
there.</blockquote>

{LEGAL}
</div></article>
"""
write("quitting.html", shell(
 "How to resign from a Korean company — notice, handover, and what to ask for",
 "Resigning in Korea: notice periods, why you tell your manager before HR, the handover that defines your exit, the two documents to request, and visa implications.",
 "/quitting", a))

# ---------------------------------------------------------------- EMAIL
a = """
<article><div class="wrap">
<h1>Korean business email: the shape that gets a fast reply</h1>
<div class="meta"><span class="mono">Communication</span><span class="mono">5 min read</span></div>

<p>Korean business email is more formal than most Western equivalents and more structured than it
looks. Getting the shape right matters less for politeness than for speed: a correctly formed
email is easy to forward up an approval line, and a badly formed one has to be rewritten by
someone before it can move.</p>

<h2>The address line is a rank problem</h2>
<p>Korean colleagues are addressed by name plus rank, not by name alone: 김민수 과장님, not 민수.
The 님 suffix does the work of the honorific. Writing in English does not exempt you — "Dear
Manager Kim" is safer than "Dear Minsu" if you are unsure.</p>
<p>For anyone more senior than you, use the rank. For anyone at the same level you don't know
well, use the rank. When in genuine doubt, use the rank.</p>

<h2>The structure</h2>
<ol>
<li><strong>A subject line that names the action and the deadline.</strong>
"[Request] Q3 figures — by Thu 14:00" outperforms "Question".</li>
<li><strong>One line of greeting and self-identification</strong> — your team and name. This is
not filler; it tells the reader where you sit relative to them.</li>
<li><strong>The ask, early and in one sentence.</strong></li>
<li><strong>The context, after the ask.</strong></li>
<li><strong>A closing line</strong> and your full signature block with rank and team.</li>
</ol>

<h2>CC is not decoration</h2>
<p>Copying someone's manager is read as escalation, whether or not you meant it that way. Copying
your own manager is read as keeping them informed and is generally correct. Before adding anyone,
ask yourself which of those two things you are doing.</p>

<blockquote>If you would not say it out loud in front of everyone on the CC line, restructure the
email rather than the sentence.</blockquote>

<h2>Timing</h2>
<p>Email is slower than messaging in most Korean offices — a good deal of real coordination
happens on KakaoTalk or an internal messenger, and email is where things go to be recorded. If
something is urgent, email is often the wrong channel, and if something needs to be on the record,
it is the right one. Use both deliberately.</p>

<h2>Two habits that help</h2>
<ul>
<li><strong>Confirm receipt.</strong> A one-line acknowledgement costs nothing and prevents the
follow-up message asking whether you saw it.</li>
<li><strong>Summarize decisions back.</strong> After a call or a meeting, a short email restating
what was agreed is unusually valuable in an environment where the meeting was a confirmation
rather than a debate.</li>
</ul>
</div></article>
"""
write("email-etiquette.html", shell(
 "Korean business email etiquette — the structure that gets a fast reply",
 "How Korean business email is structured: addressing colleagues by rank, subject lines that name the action, what CC signals, and when email is the wrong channel.",
 "/email-etiquette", a))

# ------------------------------------------------------------ BUSINESS CARDS
a = """
<article><div class="wrap">
<h1>Business cards in Korea: what the exchange is actually doing</h1>
<div class="meta"><span class="mono">Meetings</span><span class="mono">4 min read</span></div>

<p>The 명함 exchange looks like a formality and is really an information transfer. In the first
thirty seconds of a meeting, everyone establishes everyone else's rank, which determines seating,
speaking order, and the register of address used for the next hour. That is why it happens before
anything else and why fumbling it is genuinely disruptive.</p>

<h2>The mechanics</h2>
<ul>
<li>Present and receive with <strong>two hands</strong>, card facing the recipient so they can
read it.</li>
<li><strong>Read the card.</strong> A visible pause to look at it is the polite part; pocketing it
immediately is the rude part.</li>
<li><strong>Lay the cards on the table</strong> in front of you, arranged to match where people
are sitting. Nobody expects you to memorize six names and ranks instantly, and this is the
accepted solution.</li>
<li>The more junior person offers first.</li>
<li>Don't write on a card in front of its owner.</li>
</ul>

<h2>What to have on yours</h2>
<p>If you work in Korea, a bilingual card — Korean on one side, English on the other — removes
friction in every meeting. Include your rank, not only your job title, because rank is the field
being read. If your company gives you an English title with no Korean equivalent, ask HR what
rank you are mapped to internally; that is the answer people are looking for.</p>

<h2>Running out</h2>
<p>Carrying too few is a common small failure. Take more than you think you need to any external
meeting, and keep them somewhere they will not bend — a creased card is noticed.</p>

<blockquote>If you take one thing from this: leave the cards on the table until the meeting ends.
It doubles as a seating chart and nobody will think it odd.</blockquote>
</div></article>
"""
write("business-cards.html", shell(
 "Korean business card etiquette — what the 명함 exchange is really doing",
 "Why the Korean business card exchange happens first: two hands, reading the card, laying cards out as a seating chart, and what to put on your own.",
 "/business-cards", a))

# ------------------------------------------------------------------ NUNCHI
a = """
<article><div class="wrap">
<h1>눈치: the workplace skill with no English word</h1>
<div class="meta"><span class="mono">Team life</span><span class="mono">5 min read</span></div>

<p>눈치 (nunchi) is usually translated as reading the room, which undersells it. It is the ongoing
practice of tracking what other people need before they say it, and adjusting without being asked.
In a Korean office it is treated less as a personality trait than as a basic professional
competence — which is why "그 사람 눈치가 없다" is a serious criticism rather than a light one.</p>

<h2>Why it carries so much weight here</h2>
<p>In an environment where direct refusal is costly and hierarchy limits what juniors can say
plainly, a great deal of information has to travel indirectly. 눈치 is the receiving end of that
channel. Where a flatter culture would expect people to state needs explicitly, this one expects
you to notice them.</p>

<h2>What it looks like concretely</h2>
<ul>
<li>Noticing your manager has been asked something they cannot answer, and preparing the answer
before being told to.</li>
<li>Reading "we'll consider it" as a no, and adjusting rather than waiting.</li>
<li>Not being the person who raises a new topic when a meeting is visibly ending.</li>
<li>Registering that a normally talkative colleague has gone quiet in a discussion, and following
up privately rather than in the room.</li>
</ul>

<h2>What it is not</h2>
<p>It is not submissiveness, and it is not agreeing with everything. People with strong 눈치
disagree frequently — they choose the moment and the channel. The distinction is between reading
the situation and capitulating to it, and conflating the two is the most common misreading by
foreign employees, who then either over-defer or dismiss the whole concept.</p>

<blockquote>눈치 is about timing and channel, not about content. You can say almost anything; when
and where is the skill.</blockquote>

<h2>How to build it faster</h2>
<p>Watch the person on your team everyone likes working with, and watch specifically for what they
do <em>before</em> being asked. That is the behaviour, and it is more learnable than it looks —
it's a set of habits, not an intuition you either have or don't.</p>
<p>A second, quicker route: after any meeting where you were uncertain, ask a peer what they
thought was actually decided. The gap between their answer and yours is exactly the thing you are
learning to close.</p>
</div></article>
"""
write("nunchi.html", shell(
 "눈치 (nunchi) at work — the Korean workplace skill with no English word",
 "What 눈치 actually means in a Korean office, why indirect communication makes it a core professional skill, what it looks like concretely, and how to build it.",
 "/nunchi", a))
