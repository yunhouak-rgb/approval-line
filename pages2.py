#!/usr/bin/env python3
from build import shell, write, stamp_row

# ------------------------------------------------------------- INTERVIEW
a = """
<article><div class="wrap">
<h1>Korean job interview questions, and what the interviewer is scoring</h1>
<div class="meta"><span class="mono">Interviews</span><span class="mono">9 min read</span></div>

<p>Lists of Korean interview questions are easy to find. What is harder to find is what each
question is being used to measure, which is the only part that changes how you answer.</p>

<h2>The panel is not one audience</h2>
<p>A typical panel has an HR representative and one or two line managers, and they are scoring
different things. HR is checking fit, stability and whether you will still be there in two years.
The line manager is checking whether you can do the work and whether you will be easy to
supervise. An answer that impresses one can worry the other.</p>
<p>Practical consequence: when you get a question you have already answered, it is usually because
the second audience needs its own version. Answer it again rather than referring back.</p>

<h2>The questions, and the underlying score</h2>
<table>
<tr><th>Question</th><th>What it measures</th></tr>
<tr><td>Tell us about yourself (자기소개)</td><td>Whether you can structure information under mild
pressure. Sixty to ninety seconds, ending on why this company.</td></tr>
<tr><td>Why did you leave your last job?</td><td>Risk. Any answer that blames a person raises it;
any answer that names a direction lowers it.</td></tr>
<tr><td>Tell us about a conflict with a senior colleague</td><td>Whether you escalate, absorb, or
go around. The safe shape is: understood their reasoning first, then raised it directly.</td></tr>
<tr><td>Can you work overtime when needed?</td><td>Usually genuine, not a trap. Answer honestly;
frame around commitment during peaks rather than unlimited availability.</td></tr>
<tr><td>Where do you see yourself in five years?</td><td>Retention. Answers tied to this company's
own path score better than generic ambition.</td></tr>
<tr><td>Do you have any questions for us?</td><td>Preparation. Two specific questions about the
role beat five general ones about the company.</td></tr>
</table>

<h2>What foreign candidates are actually marked down for</h2>
<p>Rarely language. Much more often:</p>
<ul>
<li><strong>No evidence of research into the Korean parent.</strong> Knowing the product line and
the recent direction is a low bar that many candidates miss.</li>
<li><strong>Answers with no structure.</strong> Preparation is read as respect. A rambling answer
reads as indifference even when the content is strong.</li>
<li><strong>Treating the interview as a negotiation.</strong> Compensation raised early by the
candidate lands badly in most Korean panels. Let them open it.</li>
</ul>

<blockquote>The single strongest signal you can send: reference something specific about the
company that could only come from having looked.</blockquote>

<h2>Format notes</h2>
<p>Expect more people in the room than you are used to, a more formal register, and less small
talk at the start. Dress conservatively unless told otherwise — the cost of being overdressed is
zero and the cost of the reverse is not. Send a short thank-you email within a day; it is not
universal in Korea but it is never a negative.</p>
</div></article>

<section class="cta"><div class="wide">
  <h2>Know who is in the room</h2>
  <p>The ranks on the panel tell you who is scoring what.</p>
  <a class="btn" href="/titles">Open the title decoder</a>
</div></section>
"""
write("interview-questions.html", shell(
 "Korean job interview questions — and what the panel is actually scoring",
 "Common Korean job interview questions, what each one measures, and why the HR representative and the line manager on the panel are scoring different things.",
 "/interview-questions", a))

# ------------------------------------------------------------- HOESIK
a = """
<article><div class="wrap">
<h1>회식: what a company dinner is for, and whether you have to go</h1>
<div class="meta"><span class="mono">Team life</span><span class="mono">6 min read</span></div>

<p>회식 (hoesik) is the team dinner, and it is the single most over-described feature of Korean
work culture. The stereotype — compulsory, late, heavily alcoholic — describes a real practice
that has been shrinking for years, unevenly.</p>

<h2>What it is structurally</h2>
<p>A 회식 is paid for by the company, scheduled by the team leader, and treated as team business
rather than socializing. That is why the pressure to attend feels different from a colleague
inviting you for a drink: functionally it is closer to a meeting held in a restaurant.</p>
<p>It is also where a good deal of informal alignment happens — the conversations that make the
next day's meeting a confirmation rather than a debate. That is the real cost of never attending,
and it is an information cost, not a social one.</p>

<h2>What has changed</h2>
<ul>
<li>Shorter. One venue rather than the old two- or three-round pattern.</li>
<li>Less alcohol-centred, and refusing a drink is broadly accepted.</li>
<li>Increasingly held at lunch, or as an activity rather than a dinner.</li>
<li>Younger team leaders schedule fewer of them, and with more notice.</li>
</ul>
<p>The variation between companies and between individual teams is larger than the average
change, so no blanket rule will be right for everyone. Read your own team.</p>

<h2>Declining without cost</h2>
<p>Three things make a decline land cleanly: give it early, give a reason that is a commitment
rather than a preference, and attend the next one. The pattern matters far more than any single
absence — someone who comes to one in three is not read as aloof, and someone who never comes is.</p>

<blockquote>If you attend only occasionally, attend the ones that mark something: a new joiner, a
project close, a departure. Those carry the most weight and the least drinking.</blockquote>

<h2>If you don't drink</h2>
<p>Say so plainly at the start rather than deflecting each round. Health, medication, religion, or
simply not drinking are all accepted reasons and none require elaboration. Hold a glass of
something. The ritual is the pouring and the toast, and both work with any liquid.</p>

<h2>One rule worth knowing</h2>
<p>Pouring is directional: you pour for others, particularly seniors, and let someone else fill
yours. Receiving with two hands and turning slightly away when drinking in front of a much more
senior person are the two gestures that get noticed. Neither is required of a foreign employee,
and both are noticed when done.</p>
</div></article>
"""
write("hoesik.html", shell(
 "회식 explained — what a Korean company dinner is for, and whether you have to go",
 "What a Korean company dinner (회식) actually is, how the practice has changed, how to decline without cost, and what to do if you don't drink.",
 "/hoesik", a))

# ------------------------------------------------------------- EVALUATION
a = f"""
<article><div class="wrap">
<h1>Relative grading: why "you did well" and a mediocre rating are both true</h1>
<div class="meta"><span class="mono">Evaluation</span><span class="mono">7 min read</span></div>

<p>Many Korean companies distribute performance ratings on a forced curve: a fixed share of the
team must land in each band, including the bottom one. If you have come from a system where a
rating describes your work in absolute terms, the first cycle will read as a contradiction.</p>

<h2>What the curve does to feedback</h2>
<p>Under a distribution, your manager's honest assessment and your final grade are different
objects. The assessment describes your work. The grade describes your position among a specific
set of people in a specific year. A strong year on a strong team can produce a middling grade
with no dishonesty anywhere in the chain.</p>
<p>This is why "you did well, but…" is so common and so badly received. The sentence is usually
literal.</p>

<h2>The three questions worth asking</h2>
<ol>
<li><strong>What is the comparison set?</strong> Your grade depends on who you are pooled with —
your team, your function, your rank cohort. It is often not who you think.</li>
<li><strong>What moves someone from this band to the next?</strong> Ask for the behaviour, not the
score. Managers can usually answer the first and not the second.</li>
<li><strong>What does this grade affect?</strong> Bonus, promotion timing, and assignment are
weighted differently by company. Knowing which one is at stake changes what you optimise.</li>
</ol>

<h2>Where the grade is actually decided</h2>
<p>Rarely in your review meeting. Typically in a calibration session where managers argue their
people against each other, and where your manager needs concrete, transferable evidence to make
your case. Vague excellence does not survive that room.</p>
<div style="margin:24px 0">{stamp_row(["Manager","Calibration","HR","Exec"], signed=2)}</div>
<p>The practical move is to make your manager's argument easy: through the year, hand them
specifics they can repeat — a number, a saved week, a problem that did not happen. You are not
writing this for your manager. You are writing it for the room your manager walks into.</p>

<blockquote>The most useful thing you can give a manager before calibration is one sentence they
can say out loud about you that nobody can contest.</blockquote>

<h2>If you land in the bottom band</h2>
<p>Distinguish two cases: someone had to, or your work genuinely fell short. Ask directly which it
was. A manager will usually tell you, and the answer determines whether you have a development
problem or a positioning problem — and those have opposite remedies.</p>
</div></article>
"""
write("relative-grading.html", shell(
 "Relative grading in Korean companies — how forced-distribution ratings actually work",
 "Why Korean performance ratings on a forced curve make 'you did well' and a middling grade both true, where the grade is really decided, and what to ask.",
 "/relative-grading", a))

# ------------------------------------------------------------- OFFER
a = """
<article><div class="wrap">
<h1>Reading a Korean job offer: the lines that matter</h1>
<div class="meta"><span class="mono">Offers</span><span class="mono">7 min read</span></div>

<p>Korean offer letters are usually short, and the parts that will affect your year are rarely the
parts written largest. Six lines to read carefully.</p>

<h2>1. Annual salary, and what is inside it</h2>
<p>A Korean figure (연봉) is annual and typically inclusive — it may already contain fixed
allowances and, at some companies, a portion of severance or a fixed overtime component. Two
offers with identical headline numbers can differ meaningfully in monthly cash. Ask for the
monthly breakdown before comparing anything.</p>

<h2>2. Bonus: fixed or variable</h2>
<p>Some bonuses are contractual and scheduled; others depend on company and individual
performance. If the letter does not say which, ask, and ask what was actually paid in each of the
last two years rather than what the target is.</p>

<h2>3. Severance (퇴직금)</h2>
<p>Statutory for employees with a year or more of service. What varies is whether it sits outside
your stated salary or has been folded into it. This is worth a direct question because the answer
changes the value of the offer materially.</p>

<h2>4. Probation</h2>
<p>Commonly three months, sometimes at reduced pay. Confirm the length, the rate, and what the
review at the end actually assesses.</p>

<h2>5. Job title and rank</h2>
<p>You will be given a rank (직급) as well as a title. That rank sets your starting position for
promotion timing and often for the internal pay band — so it is more consequential than the
English title on your card, and much harder to change later than at offer stage.</p>

<h2>6. Visa sponsorship and its conditions</h2>
<p>If your status depends on this employer, understand what happens if you leave, what happens if
the role changes, and who handles the filing. Get this in writing rather than in conversation.</p>

<blockquote>The one question that surfaces most of the above at once: "Could you show me the
monthly payslip breakdown for this offer?" It is a normal request and the answer is a document.</blockquote>

<h2>On negotiating</h2>
<p>Negotiation is normal but the register is different: one considered counter, with a reason, in
writing, lands better than an iterative back-and-forth. Rank and start date are sometimes more
movable than base salary, and both are worth more than they look.</p>

<p class="mono" style="color:var(--muted)">This is orientation, not legal advice. For a specific
contract, take it to a Korean labor attorney or a 노무사.</p>
</div></article>
"""
write("reading-an-offer.html", shell(
 "Reading a Korean job offer — the six lines that matter",
 "How to read a Korean job offer: what's inside the annual salary figure, fixed vs variable bonus, severance, probation, rank, and visa conditions.",
 "/reading-an-offer", a))

# ------------------------------------------------------------- FIRST WEEK
a = f"""
<article><div class="wrap">
<h1>Your first week: five things to establish before you do any work</h1>
<div class="meta"><span class="mono">Onboarding</span><span class="mono">6 min read</span></div>

<p>Onboarding at a Korean company tends to be thin on explanation and heavy on paperwork. The
information you most need is generally available but not volunteered, so the first week is best
spent collecting it rather than demonstrating speed.</p>

<h2>1. Your approval line</h2>
<p>Who signs your work, in what order, and at what thresholds. Ask on day one. Everything else on
this list is downstream of it.</p>
<div style="margin:22px 0">{stamp_row(["You","대리","과장","부장"], signed=1)}</div>

<h2>2. Who your manager reports to, and how often</h2>
<p>Your manager's reporting rhythm sets your real deadlines. If they report Thursday, your
Thursday is Wednesday, regardless of what any schedule says.</p>

<h2>3. Where documents actually live</h2>
<p>Most teams have an official system and an actual one — a shared drive, a folder, a person.
Find the actual one. Ask a peer, not the manager.</p>

<h2>4. The names, with ranks</h2>
<p>Write down every name you are introduced to together with their rank, on the first pass. Korean
address requires the rank, and asking a second time three weeks in is the small avoidable
awkwardness that most new joiners create for themselves.</p>

<h2>5. What went wrong last time</h2>
<p>Ask your peers what the previous person in this seat struggled with. The answer is given freely,
is more accurate than any handover document, and tells you where the actual difficulty of the job
is located.</p>

<h2>Two things not to do</h2>
<ul>
<li><strong>Don't propose changes in week one.</strong> Not because ideas are unwelcome, but
because you have not yet met the constraint that produced the current arrangement. Wait until you
can name it.</li>
<li><strong>Don't stay late to signal commitment.</strong> It sets a baseline you will be held to,
and in most teams it is read as slowness rather than dedication.</li>
</ul>

<blockquote>The best-received new joiners are the ones who ask a lot of questions in week one and
very few in week six. The reverse is far more common.</blockquote>
</div></article>
"""
write("first-week.html", shell(
 "Your first week at a Korean company — five things to establish first",
 "What to find out in your first week at a Korean company: your approval line, your manager's reporting rhythm, where documents really live, names with ranks, and what went wrong last time.",
 "/first-week", a))
