#!/usr/bin/env python3
from build import shell, write, stamp_row, BASE


# ------------------------------------------------------------------ HOME
home_body = f"""
<div class="hero"><div class="wide">
  <p class="mono eyebrow">Written from inside the process</p>
  <h1>Every decision in a Korean company travels up a line.</h1>
  <p class="lede">Most guides explain Korean work culture from the outside — hierarchy, long hours,
  dinners. This one explains the mechanism underneath: the approval line your work moves along,
  who signs it, and what your position on it means for the way you are managed.</p>
  <div class="strip">{stamp_row(["담당 Staff","과장 Mgr","부장 Head","임원 Exec"], signed=2)}</div>
</div></div>

<section><div class="wide">
  <p class="mono kicker">Start here</p>
  <h2>Four things worth knowing before your next Monday</h2>
  <div class="grid two">
    <div class="cell"><a href="/titles"><h3>Korean job title decoder →</h3>
      <p>Type a title — 대리, 차장, 상무 — and get the rank, the rough Western equivalent,
      and what that person can actually approve.</p></a></div>
    <div class="cell"><a href="/what-its-like"><h3>What it's actually like →</h3>
      <p>The parts of a Korean company that surprise people, ranked by how much they change
      your daily work rather than by how strange they sound.</p></a></div>
    <div class="cell"><a href="/interview-questions"><h3>Interview questions →</h3>
      <p>The standard questions, what each one is scoring, and why the HR representative and
      the line manager want different answers.</p></a></div>
    <div class="cell"><a href="/reading-an-offer"><h3>Reading an offer →</h3>
      <p>What is inside a Korean annual salary figure, and the five other lines that decide
      what the job is worth.</p></a></div>
    <div class="cell"><a href="/first-week"><h3>Your first week →</h3>
      <p>Five things to establish before you do any work — starting with who signs.</p></a></div>
    <div class="cell"><a href="/relative-grading"><h3>How you get graded →</h3>
      <p>Forced distribution, why "you did well" and a mediocre rating are both true, and where
      the grade is really decided.</p></a></div>
    <div class="cell"><a href="/korean-company-usa"><h3>Korean companies in the US →</h3>
      <p>A subsidiary in Georgia or Texas is not a smaller Seoul office. What travels across
      the ocean, and what quietly does not.</p></a></div>
    <div class="cell"><a href="/weekend-message"><h3>The Saturday message →</h3>
      <p>Your manager wrote at 9pm on a weekend. Whether that is an emergency, a habit,
      or a test — and how to read it.</p></a></div>
    <div class="cell"><a href="/hoesik"><h3>회식, explained →</h3>
      <p>What a company dinner is structurally for, how the practice has changed, and how to
      decline without cost.</p></a></div>
    <div class="cell"><a href="/severance-pay"><h3>Severance calculator →</h3>
      <p>퇴직금 is statutory, owed on resignation, and owed to foreign nationals. Work out
      roughly what you are due.</p></a></div>
    <div class="cell"><a href="/annual-leave"><h3>Annual leave →</h3>
      <p>11 days in year one, 15 after, and why sick days usually come out of the same pot.</p></a></div>
    <div class="cell"><a href="/parental-leave"><h3>Family leave →</h3>
      <p>Maternity, the 20-day spouse entitlement, and parental leave up to 18 months —
      all of it applies to foreign employees too.</p></a></div>
    <div class="cell"><a href="/quitting"><h3>Resigning →</h3>
      <p>Notice, the handover that defines your exit, and the two documents to ask for
      before you go.</p></a></div>
    <div class="cell"><a href="/nunchi"><h3>눈치, explained →</h3>
      <p>Treated as a professional competence, not a personality trait. What it is and
      what it isn't.</p></a></div>
    <div class="cell"><a href="/email-etiquette"><h3>Business email →</h3>
      <p>The structure that lets your email move up an approval line instead of stalling.</p></a></div>
    <div class="cell"><a href="/business-cards"><h3>Business cards →</h3>
      <p>The 명함 exchange is an information transfer, not a formality. What it's transferring.</p></a></div>
    <div class="cell"><a href="/salary"><h3>How salary is built →</h3>
      <p>The 연봉 figure is inclusive, four deductions come out of it, and rank is the most
      under-negotiated line in a Korean offer.</p></a></div>
    <div class="cell"><a href="/working-hours"><h3>The 52-hour week →</h3>
      <p>What the cap covers, the overtime premiums, and the three mechanisms that explain the
      gap between the law and the day.</p></a></div>
    <div class="cell"><a href="/korea-vs-japan"><h3>Korea vs Japan →</h3>
      <p>Approval first versus consensus first. Almost every other difference follows from
      that one.</p></a></div>
    <div class="cell"><a href="/about"><h3>Who writes this →</h3>
      <p>An HR manager at a foreign-invested company in Korea since 2010, not a visitor.</p></a></div>
  </div>
</div></section>

<section class="cta"><div class="wide">
  <p class="mono kicker" style="color:#B9C0C9">Who writes this</p>
  <h2>An HR manager, not a travel blogger.</h2>
  <p>I have run hiring, evaluation and onboarding at a foreign-invested chemical materials
  company in Korea since 2010. This site is the explanation I end up giving in person,
  written down once.</p>
  <a class="btn" href="/about">About the site</a>
</div></section>
"""
write("index.html", shell(
  "The Approval Line — how Korean companies actually work",
  "How Korean companies actually work, explained by a working HR manager in Korea: job titles, approval lines, evaluation, and what foreign employees get wrong.",
  "/", home_body))

# ------------------------------------------------------------------ TOOL
TITLES = [
 ("사원","sawon","Staff / Associate","Entry level. Executes tasks; approves nothing."),
 ("주임","juim","Senior Associate","Not used at every company. A step above 사원 in seniority, not authority."),
 ("대리","daeri","Assistant Manager","Owns tasks end to end. Drafts documents that others sign."),
 ("과장","gwajang","Manager","First real approval box. Reviews the work of 사원 and 대리."),
 ("차장","chajang","Deputy General Manager","Between 과장 and 부장. Often the person who actually runs the team's work."),
 ("부장","bujang","General Manager / Head","Owns the team and its budget. Signs before the document leaves the department."),
 ("팀장","timjang","Team Leader","A role, not a rank. A 과장 or 부장 can hold it; the role decides authority."),
 ("이사","isa","Director / Executive","Registered or non-registered executive. Contract terms change at this level."),
 ("상무","sangmu","Senior Executive Director","Above 이사. Typically owns several teams or a function."),
 ("전무","jeonmu","Executive Vice President","Senior executive tier, reports close to the top."),
 ("부사장","busajang","Vice President (of the company)","Deputy to the CEO. Note: not the same as a Western 'VP'."),
 ("사장","sajang","President / CEO","Runs the company. In a group, may report to a 회장."),
 ("회장","hoejang","Chairman","Group level. Often the controlling shareholder's seat."),
]
rows = "".join(
  f'<div class="row" data-kr="{kr}" data-ro="{ro}" data-en="{en.lower()}">'
  f'<div class="kr">{kr} <span class="mono" style="color:var(--muted)">{ro}</span></div>'
  f'<div class="en">{en}</div><div class="hint">{hint}</div></div>'
  for kr,ro,en,hint in TITLES)

tool_body = f"""
<article><div class="wrap">
<h1>Korean job title decoder</h1>
<div class="meta"><span class="mono">Tool</span><span class="mono">Updated 2026</span></div>
<p>A Korean business card tells you more than a name. The rank on it decides who may approve
what, who speaks first in a meeting, and which form of address is correct. Type any part of a
title — Korean, romanization, or the English word you were told it meant — to filter the list.</p>

<div class="tool">
  <div class="bar"><span class="mono">Search titles</span><span class="mono" id="count"></span></div>
  <div class="body">
    <input id="q" type="text" placeholder="대리 / daeri / manager" aria-label="Search Korean job titles">
    <div class="res" id="res">{rows}</div>
    <p class="empty" id="empty" hidden>No title matches that. Try the Korean spelling.</p>
  </div>
</div>

<h2>Rank is not the same as role</h2>
<p>Two words on a card do different jobs. <strong>직급</strong> (jikgeup) is your rank — how
senior you are, roughly how long you have been there, what you are paid. <strong>직책</strong>
(jikchaek) is your role — what you are responsible for. 팀장 is a role. 과장 is a rank. The same
person often holds both, and when a company says it is "abolishing titles," it usually means it
has flattened ranks while keeping roles.</p>
<p>This matters practically: authority follows the role, but deference follows the rank. A 대리
who leads a project can direct the work of a 과장 who is not on it, and will still speak to that
person as a senior.</p>

<h2>Why the approval box is the real org chart</h2>
<p>Look at the top of any internal Korean document and you will find a row of small boxes, one
per approver, in ascending order. That row is the org chart that actually governs your work. It
tells you how many people must agree before anything happens, and it explains the single most
common frustration foreign employees report: the decision was not refused, it is simply still
two boxes away.</p>
<div style="margin:24px 0">{stamp_row(["담당","대리","과장","부장","임원"], signed=3)}</div>
<p>If you want one habit that will save you months: before starting anything, ask who is on the
approval line for it. Not "who is my boss" — who signs.</p>

<h2>How to find the line before you need it</h2>
<p>Approval routes are rarely published, but they are discoverable. Three reliable ways:</p>
<ul>
<li><strong>Read an old document.</strong> Ask a colleague for a completed version of the same
form. The boxes at the top are the route, already filled in.</li>
<li><strong>Ask the assistant, not the manager.</strong> The person who administers the system
knows the route exactly and has no reason to hedge.</li>
<li><strong>Watch where things stall.</strong> The box that holds documents is the real decision
point, regardless of what the org chart says.</li>
</ul>
<p>One caution: the route changes with the amount. Most companies set thresholds — below a figure
a 부장 signs, above it an executive must. Ask what the thresholds are, because the same request
submitted at a slightly different size takes a different path and a different number of weeks.</p>
</div></article>

<section class="cta"><div class="wide">
  <h2>Next: what the ranks feel like day to day</h2>
  <p>The decoder tells you what a title means. The next piece covers what changes about your
  working day depending on where you sit on that line.</p>
  <a class="btn" href="/what-its-like">Read the reality check</a>
</div></section>

<script>
var q=document.getElementById('q'),res=document.getElementById('res'),
    empty=document.getElementById('empty'),cnt=document.getElementById('count'),
    rowsEl=[].slice.call(res.querySelectorAll('.row'));
function run(){{var v=q.value.trim().toLowerCase(),n=0;
  rowsEl.forEach(function(r){{
    var hit=!v||r.dataset.kr.indexOf(v)>-1||r.dataset.ro.indexOf(v)>-1||r.dataset.en.indexOf(v)>-1;
    r.style.display=hit?'':'none'; if(hit)n++;}});
  empty.hidden=n>0; cnt.textContent=n+' of '+rowsEl.length;}}
q.addEventListener('input',run); run();
</script>
"""
write("titles.html", shell(
  "Korean job title decoder — 사원 to 회장, and what each can approve",
  "Search any Korean company title (대리, 과장, 차장, 부장, 상무) and see the rank, the closest English equivalent, and what that person can actually approve.",
  "/titles", tool_body))

# ------------------------------------------------------------------ ART 1
a1 = f"""
<article><div class="wrap">
<h1>What it's actually like to work for a Korean company</h1>
<div class="meta"><span class="mono">Reality check</span><span class="mono">8 min read</span></div>

<p>Most answers to this question sort the differences by how strange they sound to an outsider:
dinners, hierarchy, hours. That ordering is wrong. It puts the most visible things first and the
things that will actually shape your job somewhere near the bottom.</p>
<p>Here they are ordered by how much they change your daily work.</p>

<h2>1. Decisions move vertically, and slowly, and then all at once</h2>
<p>In a flat organization you convince the person who owns the outcome. In a Korean company you
prepare a document that survives four or five readers, each of whom can send it back. Nothing
about that is personal, and very little of it is a judgment on your idea.</p>
<p>The practical consequence is that speed comes from preparation, not from persuasion. Work
that anticipates the objection of the third box moves; work that is merely correct waits.</p>

<h2>2. Your manager is accountable for you in a wider sense than you expect</h2>
<p>A team leader is answerable not only for your output but for your conduct, your attendance,
and increasingly for your retention. That is why questions that read as intrusive to a Western
employee — about your commute, your weekend, your plans — are often a manager performing a duty
rather than prying.</p>
<p>It also means your manager's willingness to defend you upward is the single most valuable
asset you have, and it is built in small ordinary moments rather than in performance reviews.</p>

<h2>3. Evaluation is relative, and the curve is real</h2>
<p>Many Korean companies grade on a distribution. Someone must land in the bottom band. This
changes the meaning of feedback: "you did well" can be true at the same time as a middling
grade, because the grade is a comparison, not a verdict.</p>
<p>If you have come from a system where ratings are absolute, budget for one confusing cycle.</p>

<h2>4. Meetings are for confirming, not deciding</h2>
<p>The decision usually happened beforehand, in ones and twos, in the hallway or over messages.
The meeting ratifies it. Arriving with a strong argument and no prior conversation is the most
common way capable people lose a point they should have won.</p>

<blockquote>If you only change one habit: have the conversation before the meeting, not in it.</blockquote>

<h2>5. 회식 is declining, and the decline is uneven</h2>
<p>Company dinners are far less mandatory and far less alcohol-centred than the stereotype, and
younger managers have moved fastest. But the practice varies enormously by company, industry and
individual team, so a blanket rule — "it's fine to skip" or "you must attend" — will be wrong for
someone. Read your own team, not the internet.</p>

<h2>6. The things that surprise people least often matter most</h2>
<p>Titles, seating, and forms of address look like etiquette trivia. They are actually the
interface to everything above: who signs, who defends you, who is being compared to you.</p>

<h2>The three mistakes that repeat</h2>
<p>Across new joiners, the same errors recur, and none of them are about etiquette.</p>
<ol>
<li><strong>Escalating sideways.</strong> Taking a blocked issue to someone senior who is not on
your line reads as bypassing your manager, and it removes the one person whose job is to defend
you. Push up through your own line even when it is slower.</li>
<li><strong>Treating silence as approval.</strong> No response usually means the document has not
been read yet. It almost never means yes.</li>
<li><strong>Saving objections for the meeting.</strong> Raised beforehand, an objection improves
the proposal and you get credit. Raised in the room, it costs the proposer face and the objection
tends to lose on those grounds alone.</li>
</ol>

<h2>What none of this means</h2>
<p>It does not mean Korean companies are uniformly hierarchical or uniformly slow. Foreign-invested
firms, startups, and the newer arms of large groups differ from each other more than they differ
from Western employers. Treat the above as the default setting, not the ceiling.</p>
</div></article>

<section class="cta"><div class="wide">
  <h2>Decode the titles first</h2>
  <p>Most of the mechanisms on this page run through rank. The decoder is the fastest way to
  make the org chart legible.</p>
  <a class="btn" href="/titles">Open the title decoder</a>
</div></section>
"""
write("what-its-like.html", shell(
  "What it's actually like to work for a Korean company",
  "An HR manager in Korea ranks the real differences of working at a Korean company by how much they change your daily work — approval lines, relative evaluation, meetings, 회식.",
  "/what-its-like", a1))

# ------------------------------------------------------------------ ART 2
a2 = f"""
<article><div class="wrap">
<h1>Working for a Korean company in the US: what crosses the ocean and what doesn't</h1>
<div class="meta"><span class="mono">US offices</span><span class="mono">7 min read</span></div>

<p>Korean manufacturers have put large plants and offices across Georgia, Alabama, Texas,
Michigan and Tennessee, and most of the people working in them are American. If that is you,
the guides written for foreigners moving <em>to</em> Seoul will mislead you, because a US
subsidiary is not a smaller version of the Korean office.</p>

<h2>The structure that crosses</h2>
<ul>
<li><strong>The approval line.</strong> Local decisions still travel to a headquarters box.
This is the single largest source of friction, and it is structural rather than cultural.</li>
<li><strong>Rank sensitivity.</strong> Even where American titles are used locally, expatriate
managers carry a Korean rank in parallel and are read that way by headquarters.</li>
<li><strong>Preparation norms.</strong> Documents, pre-alignment, and the expectation that a
meeting confirms rather than decides.</li>
</ul>

<h2>What usually doesn't cross</h2>
<ul>
<li><strong>Hours and after-hours contact</strong> — constrained by US law and local labor
practice, and generally enforced.</li>
<li><strong>Relative grading</strong> — often replaced with a local performance system, though
the headquarters view of the site may still be comparative.</li>
<li><strong>Drinking culture</strong> — largely does not survive the move.</li>
</ul>

<h2>The real fault line: local staff versus the expatriate layer</h2>
<p>The recurring difficulty in Korean subsidiaries abroad is not etiquette. It is a two-track
organization: a local team with local titles and processes, and a smaller expatriate layer that
carries the relationship with headquarters. Information, and therefore influence, moves along the
second track.</p>
<p>People who do well in these sites are usually the ones who found a way onto that second
track — by being useful to headquarters directly, by being fluent in the document format, or
occasionally by language.</p>

<blockquote>Ask early: for a decision like this one, who at headquarters signs? If nobody local
can answer, that is itself the answer about how the site is run.</blockquote>

<h2>Time zones are a management problem, not a scheduling one</h2>
<p>Korea is 13–14 hours ahead of the US East Coast. In practice the overlap is early morning or
late evening, which means the question of who takes the inconvenient call is a standing
negotiation about status. Handle it explicitly and early rather than letting it settle by
default.</p>

<h2>What headquarters is usually actually asking</h2>
<p>Requests that arrive from Seoul often read as micromanagement and are frequently something
else. Three common translations:</p>
<table>
<tr><th>What arrives</th><th>What is usually behind it</th></tr>
<tr><td>"Send the numbers again, in this format"</td><td>The format is what the next approval box
accepts. Reformatting is not busywork; it is what lets your item move.</td></tr>
<tr><td>"Explain why this differs from plan"</td><td>Someone in Seoul has to answer that question
upward and cannot. The ask is for their answer, not for your justification.</td></tr>
<tr><td>A very short deadline with no context</td><td>The item entered an approval route late.
The deadline is real but the scope is usually negotiable — ask what it feeds.</td></tr>
</table>
<p>The general rule: headquarters requests are usually downstream of an approval line you cannot
see. Asking "what is this feeding into?" converts an unreasonable demand into a solvable one more
often than pushing back on the demand itself.</p>

<h2>If you are interviewing at one</h2>
<p>Two questions worth asking, both of which are read as competence rather than suspicion:
which decisions are made locally, and who was the last person in this role. The answers describe
the job more accurately than the job description will.</p>
</div></article>

<section class="cta"><div class="wide">
  <h2>The titles on the org chart</h2>
  <p>If your site uses Korean ranks alongside American ones, the decoder maps them.</p>
  <a class="btn" href="/titles">Open the title decoder</a>
</div></section>
"""
write("korean-company-usa.html", shell(
  "Working for a Korean company in the US — what actually changes",
  "Working at a Korean company's US plant or office: which parts of Korean corporate structure cross the ocean, which don't, and why the expatriate layer matters more than etiquette.",
  "/korean-company-usa", a2))

# ------------------------------------------------------------------ ART 3
a3 = f"""
<article><div class="wrap">
<h1>Your manager messaged you on Saturday. How to read it.</h1>
<div class="meta"><span class="mono">Weekend rule</span><span class="mono">5 min read</span></div>

<p>It is 9pm on a Saturday and there is a KakaoTalk message from your team leader. Before you
decide how to feel about it, work out which of four things it is — because the correct response
differs completely.</p>

<h2>1. A genuine emergency</h2>
<p>Rare, and usually obvious: a customer, a line stoppage, a regulator. Respond immediately.
Nobody will later hold it against you that you did.</p>

<h2>2. A thought being parked</h2>
<p>By far the most common. Your manager is clearing their own head before Monday and has not
thought about your weekend at all. The message contains no deadline because none was intended.</p>
<p>An acknowledgement on Monday morning is a complete response. Replying at 9pm on Saturday does
not earn credit, and it does quietly reset expectations about your availability.</p>

<h2>3. A soft deadline arriving early</h2>
<p>Something is due Monday and your manager suspects it is not ready. The tell is specificity:
a file name, a number, a question you can answer in one line.</p>
<p>Answer briefly, that evening, and say when the full thing lands. Silence here is expensive.</p>

<h2>4. A test — much rarer than people assume</h2>
<p>Occasionally a manager is measuring responsiveness. It is worth naming because people spend
enormous anxiety on this category, and it is the smallest of the four.</p>

<h2>The law, and why it is not the whole answer</h2>
<p>Korea has no statute that bans after-hours contact. Bills to create a "right to disconnect"
have been introduced and debated repeatedly without passing, so what governs your weekend is
company policy and your team's habit — not legislation. Check whether your employer has an
internal rule, because many large employers now do.</p>
<p>Separately, if the work you do on a Saturday is work, it is compensable. That is a real legal
question and worth raising through the proper channel rather than absorbing.</p>

<blockquote>The distinction to hold onto: responding is a courtesy, working is labor. Those are
not the same thing and should not be conceded together.</blockquote>

<h2>How to change the pattern without a confrontation</h2>
<p>Direct requests to stop messaging tend to land badly because they read as a complaint about
the person rather than the practice. What works better is establishing a visible rhythm: a short
Friday summary of status and Monday's plan. It removes the reason for most weekend messages
without anyone having to discuss it.</p>

<h2>What it looks like from the manager's side</h2>
<p>Managers who send weekend messages are, in most cases, carrying an unfinished item they are
accountable for and offloading it so they can stop thinking about it. The message is the end of
their thought, not the start of your task.</p>
<p>That has a useful implication: what the sender wants is usually <em>confirmation that the item
is held</em>, not the work. A one-line "got it, I'll have this by Monday 10" satisfies almost
every case in categories two and three, costs you nothing, and is a better answer than either
silence or a completed deliverable at midnight.</p>
<p>It also explains why over-responding backfires. A manager who receives finished work at 11pm
Saturday learns that the channel produces results, and uses it more.</p>
</div></article>

<section class="cta"><div class="wide">
  <h2>More of how the machine runs</h2>
  <p>Weekend messages are downstream of how decisions travel. The reality check covers the rest.</p>
  <a class="btn" href="/what-its-like">Read the reality check</a>
</div></section>
"""
write("weekend-message.html", shell(
  "Your Korean manager messaged you on Saturday — how to read it",
  "Four reasons a Korean manager messages on the weekend, how to tell them apart, what Korean law does and doesn't say about after-hours contact, and how to change the pattern.",
  "/weekend-message", a3))

# ------------------------------------------------------------------ ABOUT
about = """
<article><div class="wrap">
<h1>About</h1>
<p>This site is written by an HR and HRD practitioner who has worked at a foreign-invested
chemical materials company in Korea since 2010, and who runs a small HR consultancy alongside it.
The day job is hiring, evaluation, onboarding and the paperwork that connects a Korean site to a
foreign parent.</p>
<p>Most English-language writing about Korean work culture is written by people who visited, or
by platforms that need you to sign up for something. This is the explanation I end up giving to
foreign colleagues in person, written down once so I can stop repeating it.</p>
<p>It is not legal advice, and it describes defaults rather than rules. Companies differ more
than the stereotype allows.</p>
</div></article>
"""
write("about.html", shell("About — The Approval Line",
  "Who writes The Approval Line: an HR manager at a foreign-invested company in Korea since 2010.",
  "/about", about))
