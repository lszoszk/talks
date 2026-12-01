#!/usr/bin/env python3
"""Build the Valencia NHRAP deck: one self-contained HTML file (no network needed)."""
import base64, math, sys
from pathlib import Path
from html import escape

OUT = Path(sys.argv[1])
MEDIA = Path(sys.argv[2])  # unpacked pptx media dir (logos)
ONLINE = len(sys.argv) > 3 and sys.argv[3] == 'online'  # talks copy: everything visible at once, page statistics

def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode(Path(p).read_bytes()).decode()

LOGO1 = b64(MEDIA / "image1.jpg", "image/jpeg")
LOGO2 = b64(MEDIA / "image2.png", "image/png")

def link(text, url):
    return f'<a href="{escape(url)}" target="_blank" rel="noopener">{text}</a>'

def footer(items):
    if not items:
        return ""
    return '<footer class="src"><b>Sources:</b> ' + ' · '.join(items) + '</footer>'

# ---------- sources (checked 1 December 2026) ----------
L = {
 "chalabi": link("Chalabi 2025", "https://doi.org/10.1093/jhuman/huaf002"),
 "lorion": link("Lorion 2022, p. 48", "https://www.humanrights.dk/sites/humanrights.dk/files/media/document/Lorion%202022%20-%20nhraps%20an%20inventory_july_accessible.pdf"),
 "hrc4125": link("OHCHR, A/HRC/41/25, para. 18(d)", "https://docs.un.org/en/A/HRC/41/25"),
 "nrtd": link("OHCHR, NRTD", "https://nrtd.ohchr.org/en"),
 "handbook3": link("OHCHR Handbook 2002, secs 7.1 (p. 56), 8.3 and 8.6", "https://www.ohchr.org/sites/default/files/Documents/Publications/training10en.pdf"),
 "dellacqua": link("Dell’Acqua et al. 2026", "https://doi.org/10.1287/orsc.2025.21838"),
 "bakeoff": link("Workshop Studio tests, Oct–Nov 2026", "https://lszoszk.github.io/workshop-studio/slides/jagged-frontier.html"),
 "magesh": link("Magesh et al. 2025", "https://doi.org/10.1111/jels.12413"),
 "shaw": link("Shaw &amp; Nave 2026", "https://papers.ssrn.com/abstract=6097646"),
 "thais": link("Thais et al. 2026, p. 1", "https://arxiv.org/abs/2608.10268"),
 "finplan": link("Finland, action plan 2024–2027 (2025:93)", "https://valtioneuvosto.fi/-/1410853/perus-ja-ihmisoikeustoimintaohjelma-vahvistamaan-oikeusvaltion-perusrakenteita"),
 "crpdfin": link("CRPD/C/FIN/CO/1", "https://docs.un.org/en/CRPD/C/FIN/CO/1"),
 "uhri": link("UHRI", "https://uhri.ohchr.org/en"),
 "huridocs": link("HURIDOCS on UHRI labelling", "https://huridocs.org/resource-library/human-rights-research-databases/universal-human-rights-index/"),
 "uhriplus": link("UHRI+ dashboard", "https://doi.org/10.5281/zenodo.21319464"),
 "cescrgeo": link("E/C.12/GEO/CO/3", "https://docs.un.org/en/E/C.12/GEO/CO/3"),
 "ccprmda": link("CCPR/C/MDA/CO/4", "https://docs.un.org/en/CCPR/C/MDA/CO/4"),
 "uprciv": link("A/HRC/42/6", "https://docs.un.org/en/A/HRC/42/6"),
 "ccprciv": link("CCPR/C/CIV/CO/1", "https://docs.un.org/en/CCPR/C/CIV/CO/1"),
 "cedawciv": link("CEDAW/C/CIV/CO/4", "https://docs.un.org/en/CEDAW/C/CIV/CO/4"),
 "crcciv": link("CRC/C/CIV/CO/2", "https://docs.un.org/en/CRC/C/CIV/CO/2"),
}

slides = []

# ---------- 1. title ----------
slides.append(f'''
<section class="slide dark title" data-title="Title">
  <div class="kicker light">National Human Rights Action Plans · working draft</div>
  <div class="logos"><img src="{LOGO1}" alt="Adam Mickiewicz University Poznań logo"><img src="{LOGO2}" alt="University of Warsaw logo"></div>
  <h1>Assistance Without Surrender</h1>
  <p class="subtitle">Testing AI on the evidence work of National Human Rights Action Plans</p>
  <p class="authors">Magdalena Marynowska · University of Warsaw<br>Łukasz Szoszkiewicz, PhD · Adam Mickiewicz University in Poznań</p>
  <p class="event">Workshop on National Human Rights Action Planning · Valencia, 3–4 December 2026</p>
  <p class="grant">The study was supported by a National Science Centre (Poland) grant: Do we need the recognition of neurorights? The scope of State and business actors’ human rights obligations in the area of neurotechnologies (project no. 2023/49/B/HS5/02139).</p>
</section>''')

# ---------- 2. evidence problem ----------
slides.append(f'''
<section class="slide" data-title="The evidence problem">
  <div class="kicker">The evidence problem</div>
  <h2>The difficulty is not missing information but connecting it</h2>
  <div class="grid2">
    <div class="stats">
      <div class="stat card"><div class="big">39 <span class="of">of 82</span></div><p>plans studied are based on a situation analysis (baseline study)</p></div>
      <div class="stat card"><div class="big">46%</div><p>of plans spell out indicators for action</p></div>
    </div>
    <div class="quote-col">
      <p class="lead">Many weaknesses of NHRAPs are partly problems of information management. OHCHR lists it as one of four capacities of national mechanisms for implementation, reporting and follow-up:</p>
      <blockquote>“the capacity to track the issuance of recommendations […], systematically capture and thematically cluster those outcomes, identify the government ministries and/or agencies responsible for their implementation, develop follow-up plans […]”</blockquote>
      <p class="note">Tracking databases, such as OHCHR’s National Recommendations Tracking Database (NRTD), show what structured evidence makes possible.</p>
    </div>
  </div>
  {footer([L["chalabi"], L["lorion"], L["hrc4125"], L["nrtd"]])}
</section>''')

# ---------- 3. three ways ----------
slides.append(f'''
<section class="slide" data-title="Ways of dividing work between AI and people">
  <div class="kicker">Framework</div>
  <h2>Ways of dividing work between AI and people</h2>
  <div class="axis"><span>AI does more</span><span class="line" aria-hidden="true"></span><span>people do more</span></div>
  <div class="grid5 ways">
    <div class="card way not-studied"><span class="tag">not studied</span><h3>Generating a draft</h3><p class="role">AI writes, a person edits</p><p>A full draft of the plan or its chapters.</p><p class="why">The process of developing a plan is as important as the document. A ready draft would skip the consultations and steer those who edit it.</p></div>
    <div class="card way"><span class="tag ev">other studies</span><h3>Supporting judgement</h3><p class="role">AI suggests, a person decides</p><p>Options for implementing activities and indicators.</p></div>
    <div class="card way"><span class="tag ev">our pilot</span><h3>Sorting</h3><p class="role">AI assigns content to categories, a person checks</p><p>Recommendations grouped under a plan’s themes, to find gaps and responsible ministries.</p></div>
    <div class="card way"><span class="tag ev">workshop tests</span><h3>Building tools</h3><p class="role">AI writes the code, the data stay as they are</p><p>Dashboards on existing labels (e.g., UHRI); the tool is tested once.</p></div>
    <div class="card way not-studied"><span class="tag">not tested</span><h3>Human only</h3><p class="role">People decide without AI</p><p>Setting priorities, deciding which recommendations enter the plan, consultation.</p><p class="why">There is no AI step to test; the chapter argues why these tasks stay with people.</p></div>
  </div>
  <div class="criteria frag">
    <div class="crit-title">Where a task goes depends on three criteria</div>
    <div class="grid3">
      <div><b>Discretion</b><span>Does the task require judgement about priorities?</span></div>
      <div><b>Verifiability</b><span>Is checking the output cheaper than doing the task, and does a passed check prove what it seems to?</span></div>
      <div><b>Agency</b><span>Does the person keep ownership of the reasoning, or simply accept the AI output?</span></div>
    </div>
  </div>
  {footer(["chapter draft (Marynowska &amp; Szoszkiewicz, November 2026)", L["handbook3"], L["hrc4125"], L["shaw"]])}
</section>''')

# ---------- 4. jagged frontier (radars) ----------
AX = ["UN recommendations|dashboard", "PDF →|paragraphs", "Verbatim|search", "Wiki with|checked quotes", "Small|edits", "HRC|votes"]
MODELS = [
 ("Claude Sonnet 5.5", "USA", [(33,34),(20,21),(16,18),(7,7),(9,12),(16,16)], (112,122)),
 ("GLM-5.3", "China", [(17,25),(12,28),(3,10),(2,5),(11,11),(3,5)], (51,89)),
 ("Mistral Large 3 and 4", "France", [(25,33),(11,35),(7,13),(3,6),(6,14),(3,4)], (61,113)),
]

def radar(name, origin, axes, total):
    W, H, cx, cy, R = 545, 400, 250, 192, 120
    desc = '; '.join(f'{AX[i].replace("|", " ")}: {w} of {b} builds worked ({round(100*w/b)}%)' for i, (w, b) in enumerate(axes))
    out = [f'<svg viewBox="0 0 {W} {H}" class="radar" role="img" aria-labelledby="t-{origin} d-{origin}"><title id="t-{origin}">{name}: share of builds that worked, by task</title><desc id="d-{origin}">{escape(desc)}</desc>']
    for f in (0.25, 0.5, 0.75, 1.0):
        pts = []
        for i in range(6):
            a = math.radians(-90 + i * 60)
            pts.append(f"{cx + R*f*math.cos(a):.1f},{cy + R*f*math.sin(a):.1f}")
        out.append(f'<polygon points="{" ".join(pts)}" class="ring"/>')
    for i in range(6):
        a = math.radians(-90 + i * 60)
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + R*math.cos(a):.1f}" y2="{cy + R*math.sin(a):.1f}" class="spoke"/>')
    pts = []
    shares = [w / b for w, b in axes]
    for i, s in enumerate(shares):
        a = math.radians(-90 + i * 60)
        pts.append(f"{cx + R*s*math.cos(a):.1f},{cy + R*s*math.sin(a):.1f}")
    out.append(f'<polygon points="{" ".join(pts)}" class="area"/>')
    low = min(range(6), key=lambda i: shares[i])
    for i, s in enumerate(shares):
        a = math.radians(-90 + i * 60)
        cls = "dot low" if i == low else "dot"
        out.append(f'<circle cx="{cx + R*s*math.cos(a):.1f}" cy="{cy + R*s*math.sin(a):.1f}" r="{7 if i == low else 5}" class="{cls}"><title>{AX[i].replace("|", " ")}: {axes[i][0]} of {axes[i][1]} builds worked</title></circle>')
    for i, lab in enumerate(AX):
        a = math.radians(-90 + i * 60)
        lx, ly = cx + (R + 26) * math.cos(a), cy + (R + 26) * math.sin(a)
        c = math.cos(a)
        anchor = "middle" if abs(c) < 0.2 else ("start" if c > 0 else "end")
        l1, l2 = lab.split("|")
        dy0 = -18 if i == 0 else (6 if i == 3 else -4)
        pct = round(100 * shares[i])
        cls = "lab low" if i == low else "lab"
        out.append(f'<text x="{lx:.1f}" y="{ly + dy0:.1f}" text-anchor="{anchor}" class="{cls}"><tspan x="{lx:.1f}">{escape(l1)}</tspan><tspan x="{lx:.1f}" dy="20">{escape(l2)} <tspan class="pct">{pct}%</tspan></tspan></text>')
    out.append('</svg>')
    w, b = total
    return (f'<figure class="radar-fig">{"".join(out)}<figcaption><b>{escape(name)}</b> <span class="origin">({origin})</span>'
            f'<span class="overall">worked in {round(100*w/b)}% of {b} builds</span></figcaption></figure>')

radars = "".join(radar(*m) for m in MODELS)
slides.append(f'''
<section class="slide" data-appendix data-title="Appendix: building tools, a jagged frontier">
  <div class="kicker">Appendix · building tools</div>
  <h2>Models fail in different places, so every tool is tested first</h2>
  <div class="radars">{radars}</div>
  <div class="grid2 below">
    <p class="note">324 small tools built from the same 18 requests on UN human rights data (workshop tests, October–November 2026; 4–35 builds per task and model). The share is how many builds passed all automatic checks.</p>
    <p class="note warn">In a dashboard, the model writes the code, and the tool counts and filters labels that already exist (e.g., UHRI themes and affected groups). Nothing new is labelled, every number leads back to its source, and it is enough to check the tool once.</p>
  </div>
  {footer([L["dellacqua"], L["bakeoff"], L["uhriplus"], L["uhri"]])}
</section>''')

# ---------- 5. cognitive surrender ----------
slides.append(f'''
<section class="slide" data-title="Supporting judgement: cognitive surrender">
  <div class="kicker">Supporting judgement</div>
  <h2>When AI suggests, the risk is cognitive surrender</h2>
  <p class="lead wide">Cognitive surrender means adopting a model’s output with little or no scrutiny, in place of one’s own reasoning.</p>
  <div class="grid2 stats2">
    <div class="stat card"><div class="big">+25 <span class="sep">/</span> −15</div><p>percentage points of accuracy for people with an AI assistant, when its answer was right / wrong, compared with people without AI (first of three experiments; 1,372 participants in all)</p></div>
    <div class="stat card"><div class="big">50–57%</div><p>overall accuracy of three of the most advanced AI models on structured human rights reasoning, with high variance across repeated runs; weakest at detecting violations of obligations</p></div>
  </div>
  <div class="band">Agency: does the person keep ownership of the reasoning, or simply accept the output?</div>
  {footer([L["shaw"], L["thais"]])}
</section>''')

# ---------- 6. pilot ----------
slides.append(f'''
<section class="slide" data-title="Pilot study">
  <div class="kicker">Sorting · pilot study · under way</div>
  <h2>The pilot asks how much checking AI sorting needs</h2>
  <p class="lead wide">The task: placing the 66 paragraphs of the CRPD’s 2025 concluding observations on Finland (33 concerns, 33 recommendations) under the 20 themes of Finland’s action plan 2024–2027.</p>
  <div class="flow flow3">
    <div class="step people"><span class="who">people, no model in this step</span><b>Reference</b><p>Two researchers, separately, link the UN’s own subject labels (UHRI: machine-suggested, reviewed by OHCHR staff) to the plan’s themes, once. Each paragraph’s labels then point to its expected themes.</p></div>
    <div class="arrow" aria-hidden="true">→</div>
    <div class="step model"><span class="who">four models</span><b>Sorting</b><p>Each model places every paragraph under one or more of the plan’s themes.</p></div>
    <div class="arrow" aria-hidden="true">→</div>
    <div class="step data"><span class="who">comparison</span><b>Agreement and time</b><p>Model vs each researcher, against researcher vs researcher; time to check a model’s sorting vs time to sort from scratch.</p></div>
  </div>
  <div class="outcomes">
    <div class="out-title">What the result decides</div>
    <div class="grid2">
      <div class="card"><p class="if">Models agree with the researchers about as often as the researchers agree with each other</p><p class="then">→ a person checks a sample</p></div>
      <div class="card"><p class="if">The gap is larger</p><p class="then">→ a person checks every paragraph; the model gives only a first sort</p></div>
    </div>
  </div>
  <p class="note why-check">Checking is needed, since even legal research tools that retrieve sources before answering hallucinated in 17–33% of queries.</p>
  <p class="status"><b>Status:</b> Finland: first reference done (about 7 hours), second in progress · Georgia and Moldova (plans adopted before the CESCR and Human Rights Committee reviews of 2026): materials prepared · no model runs yet</p>
  {footer([L["finplan"], L["crpdfin"], L["uhri"], L["huridocs"], L["cescrgeo"], L["ccprmda"], L["magesh"]])}
</section>''')

# ---------- 7. conclusions and next steps ----------
PARTS = [("1","Introduction","drafted"),("2","What a plan is built from","drafted"),("3","Criteria and roles","drafted"),
         ("4","Pilot study","under way"),("5","Whose problems enter a plan","outlined"),("6","Institutional agency","outlined"),("7","Conclusions","outlined")]
parts = "".join(f'<li><span class="pn">{n}</span><span class="pt">{escape(t)}</span><span class="ps {s.replace(" ", "-")}">{s}</span></li>' for n, t, s in PARTS)
slides.append(f'''
<section class="slide" data-title="Conclusions and next steps">
  <div class="kicker">Conclusions</div>
  <h2>AI may lower the cost of the evidence base; priorities stay with people</h2>
  <div class="grid3 end">
    <div class="card"><h3>The chapter</h3><ol class="parts">{parts}</ol><p class="small">First full draft: January 2027</p></div>
    <div class="card"><h3>Next test case</h3><p>A plan built from recommendations: Côte d’Ivoire’s plan (adopted 2022) links its actions to recommendations of the UPR, treaty bodies and special procedures.</p><p>It lets us test the whole chain: recommendations → headings → actions → the adopted plan.</p></div>
    <div class="card dark-card"><h3>For discussion</h3><ul class="qs"><li>Which NHRAP tasks take the most time in practice?</li><li>Which mechanisms should a plan draw on, and who decides?</li><li>Which earlier studies or data in the Network could serve as a reference (e.g., tables linking recommendations to actions)?</li><li>Could the thirteen criteria also guide the design of such tools?</li></ul></div>
  </div>
  {footer([L["uprciv"], L["ccprciv"], L["cedawciv"], L["crcciv"]])}
</section>''')

# order follows the axis on slide 3 (AI does more → people do more): supporting judgement, sorting (pilot), building tools
radar_s, judgement_s, pilot_s = slides[3], slides[4], slides[5]
slides[3:6] = [judgement_s, pilot_s]   # the radars go to the appendix; one line on the prototype slide keeps their point

# ---------- prototype: Chalabi's thirteen criteria and the NHRAP Evidence Compiler (inserted before the conclusions) ----------
TOOL_URL = 'https://lszoszk.github.io/UnitedNations_recommendations/nhrap-compiler/'
QR_SVG = (Path(__file__).parent / 'qr_nhrap_compiler.svg').read_text(encoding='utf-8').replace('<svg ', '<svg viewBox="0 0 328 328" role="img" aria-label="QR code: NHRAP Evidence Compiler" ', 1)
GROUPS = [  # Chalabi 2025, sec. 3: thirteen criteria, grouped by who does the work in the prototype (Hick's law: three groups, not five labels)
 ('tool', 'The tool compiles', [(2,'Comprehensive scope'), (8,'Evidence-based baseline (UN part)')]),
 ('ai', 'AI may suggest, a person decides', [(4,'Specific activities'), (6,'Lead bodies'), (10,'Monitoring mechanism')]),
 ('ppl', 'People decide', [(1,'Alignment with human rights principles'), (3,'Participation'), (5,'Timeframe'), (7,'Forward-looking'),
                          (9,'Resources'), (11,'Evaluation mechanism'), (12,'Context-sensitive'), (13,'Nationally coordinated')]),
]
crit_rows = ''.join(f'<div class="grp {k}"><div class="gh">{escape(h)}</div><ul>' + ''.join(f'<li><span class="cn">{n}</span>{escape(c)}</li>' for n, c in items) + '</ul></div>' for k, h, items in GROUPS)
slides.insert(5, f'''
<section class="slide" data-title="Prototype: NHRAP Evidence Compiler">
  <div class="kicker">Prototype · building tools</div>
  <h2>Chalabi’s criteria show where a tool can help and where people decide</h2>
  <div class="proto">
    <div>
      <p class="crit-head">Thirteen criteria for designing a national human rights action plan</p>
      <div class="groups">{crit_rows}</div>
      <p class="jf"><b>Building tools:</b> the model writes only the code, and the tool counts labels that already exist. The same requests worked in 92%, 57% or 54% of attempts, depending on the model, so every tool is tested once.</p>
    </div>
    <div class="card toolcard">
      <h3>NHRAP Evidence Compiler</h3>
      <div class="qrrow"><div class="qr">{QR_SVG}</div><p class="url">{link('lszoszk.github.io/<br>UnitedNations_recommendations/<br>nhrap-compiler', TOOL_URL)}</p></div>
      <ul class="feat">
        <li>A State’s UN recommendations (UHRI+) in the ten areas of the OHCHR Handbook; empty areas shown</li>
        <li>Sorting under a plan’s own themes: UHRI labels (no model) and AI, side by side</li>
        <li>Word or CSV export with empty columns for people</li>
        <li>Optional: AI suggests activities with sources (General Comments, treaty body views, the constitution, regional case law); every quote is checked</li>
      </ul>
      <p class="wscode">Workshop code for the AI step: <b id="ws-code">given in the room</b></p>
    </div>
  </div>
  {footer([link("Chalabi 2025, sec. 3", "https://doi.org/10.1093/jhuman/huaf002"), link("OHCHR Handbook 2002, sec. 9.7", "https://www.ohchr.org/sites/default/files/Documents/Publications/training10en.pdf"), L["uhriplus"], link("NHRAP Evidence Compiler (prototype)", TOOL_URL), L["dellacqua"], L["bakeoff"]])}
</section>''')

# ---------- appendix: the radars first, then the sources ----------
slides.append(radar_s)
REFS = [
 ("Vienna Declaration and Programme of Action (25 June 1993) UN Doc A/CONF.157/23, Part II, para 71.", "https://docs.un.org/en/A/CONF.157/23"),
 ("Azadeh Chalabi, ‘Developments and Challenges of Designing National Human Rights Action Plans: 1994–2024’ (2025) 17(2) Journal of Human Rights Practice huaf002.", "https://doi.org/10.1093/jhuman/huaf002"),
 ("Sébastien Lorion, National Human Rights Action Plans: An Inventory (Part 1: Norm Diffusion and State Practice) (Danish Institute for Human Rights 2022).", "https://www.humanrights.dk/sites/humanrights.dk/files/media/document/Lorion%202022%20-%20nhraps%20an%20inventory_july_accessible.pdf"),
 ("OHCHR, ‘Implementation and enhancement of international cooperation in the field of human rights’ UN Doc A/HRC/41/25 (29 April 2019) para 18(d).", "https://docs.un.org/en/A/HRC/41/25"),
 ("OHCHR, National Recommendations Tracking Database (NRTD).", "https://nrtd.ohchr.org/en"),
 ("Domenico Zipoli, The Human Rights Data Revolution (Academy Briefing No 23, Geneva Academy, April 2024).", "https://www.geneva-academy.ch/research/publications/detail/763-briefing-n0-23-the-human-rights-data-revolution"),
 ("OHCHR, Handbook on National Human Rights Plans of Action (Professional Training Series No 10, 2002) sections 7.1, 8.3 and 8.6.", "https://www.ohchr.org/sites/default/files/Documents/Publications/training10en.pdf"),
 ("Fabrizio Dell’Acqua and others, ‘Navigating the Jagged Technological Frontier’ (2026) Organization Science.", "https://doi.org/10.1287/orsc.2025.21838"),
 ("Savannah Thais and others, ‘Toward Human Rights Benchmarking for LLMs: A Pilot Methodology’ (ICML 2026 Workshop on AI4Law) arXiv:2608.10268.", "https://arxiv.org/abs/2608.10268"),
 ("Matthew Dahl and others, ‘Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models’ (2024) 16(1) Journal of Legal Analysis 64.", "https://doi.org/10.1093/jla/laae003"),
 ("Varun Magesh and others, ‘Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools’ (2025) 22(2) Journal of Empirical Legal Studies 216.", "https://doi.org/10.1111/jels.12413"),
 ("Hao-Ping Lee and others, ‘The Impact of Generative AI on Critical Thinking’ in Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems (ACM 2025).", "https://doi.org/10.1145/3706598.3713778"),
 ("Steven D Shaw and Gideon Nave, ‘Thinking—Fast, Slow, and Artificial: How AI is Reshaping Human Reasoning and the Rise of Cognitive Surrender’ (Wharton School Research Paper, 2026).", "https://papers.ssrn.com/abstract=6097646"),
 ("Finnish Government, Perus- ja ihmisoikeudet osana oikeusvaltiota: National Action Plan on Fundamental and Human Rights 2024–2027 (Publications of the Finnish Government 2025:93).", "https://valtioneuvosto.fi/-/1410853/perus-ja-ihmisoikeustoimintaohjelma-vahvistamaan-oikeusvaltion-perusrakenteita"),
 ("Committee on the Rights of Persons with Disabilities, Concluding observations on the initial report of Finland, UN Doc CRPD/C/FIN/CO/1 (2025).", "https://docs.un.org/en/CRPD/C/FIN/CO/1"),
 ("OHCHR, Universal Human Rights Index (UHRI).", "https://uhri.ohchr.org/en"),
 ("Łukasz Szoszkiewicz, ‘UHRI+: UN Human Rights Recommendations Dashboard’ (software, v1.0.0, Zenodo, 12 July 2026).", "https://doi.org/10.5281/zenodo.21319464"),
]
refs = "".join(f'<li>{escape(t)} {link("link" + f'<span class="sr-only"> to {escape(t[:80])}</span>', u)}</li>' for t, u in REFS)
slides.append(f'''
<section class="slide appendix" data-appendix data-title="Appendix: sources">
  <div class="kicker">Appendix</div>
  <h2>Sources</h2>
  <ol class="refs">{refs}</ol>
  <p class="small">Slides prepared with Claude (Anthropic) from the authors’ draft; figures and links checked against their sources on 1 December 2026.</p>
</section>''')

CSS = r'''
:root{--navy:#1B2A41;--ink:#4A5568;--acc:#A14B28;--card:#E9E4D8;--line:#D6D0C2;--bg:#F6F3EC;--blue:#C9D3E0;--peach:#E8B89A;
--serif:Cambria,"Cambria Math",Georgia,"Times New Roman",serif;--sans:Calibri,Carlito,"Segoe UI","Helvetica Neue",Arial,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:#111;overflow:hidden}
body{font-family:var(--sans);color:var(--ink)}
#stage{position:absolute;left:50%;top:50%;width:1600px;height:900px;transform-origin:center center}
.slide{position:absolute;inset:0;background:var(--bg);padding:56px 72px 0;display:none;flex-direction:column}
.slide.active{display:flex}
.kicker{font:700 17px/1 var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--acc);margin-bottom:16px}
.kicker.light{color:var(--peach)}
h1{font:700 76px/1.05 var(--serif);color:#fff;margin:110px 0 22px}
h2{font:700 46px/1.15 var(--serif);color:var(--navy);max-width:1420px;margin-bottom:30px}
h3{font:700 27px/1.2 var(--serif);color:var(--navy);margin-bottom:10px}
p{font-size:24px;line-height:1.4}
.lead{font-size:25px;color:var(--navy);margin-bottom:18px}
.lead.wide{max-width:1300px}
.note{font-size:20px;line-height:1.4}
.small{font-size:17px;margin-top:10px}
.card{background:var(--card);border-radius:10px;padding:24px 26px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:32px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}
footer.src{position:absolute;left:72px;right:250px;bottom:26px;font-size:15px;line-height:1.35;color:var(--ink);border-top:1px solid var(--line);padding-top:10px}
footer.src a{color:var(--navy);text-decoration:underline;text-decoration-color:var(--acc);text-underline-offset:2px}
.pageno{position:absolute;right:72px;bottom:28px;font:600 16px var(--sans);color:var(--ink)}
.dark .pageno{color:#C9D3E0}
/* title */
.dark{background:var(--navy);color:#E8ECF2}
.title .logos{position:absolute;top:44px;right:72px;background:#fff;border-radius:8px;padding:12px 18px;display:flex;gap:18px;align-items:center}
.title .logos img{height:74px;width:auto}
.subtitle{font-size:32px;color:#E8ECF2;max-width:1100px;margin-bottom:52px}
.authors{font-size:25px;line-height:1.5;color:#fff;margin-bottom:22px}
.event{font-size:21px;color:var(--peach);margin-bottom:46px}
.grant{font-size:15px;line-height:1.4;color:#C9D3E0;max-width:1300px}
/* slide 2 */
.stats{display:flex;flex-direction:column;gap:24px}
.stat .big{font:700 84px/1 var(--serif);color:var(--acc);margin-bottom:10px}
.stat .big .of{font-size:42px;color:var(--navy)}
.stat .big .sep{color:var(--line)}
.stat p{font-size:23px}
blockquote{font:italic 23px/1.45 var(--serif);color:var(--navy);border-left:0;background:#fff;border-radius:10px;padding:20px 24px;margin-bottom:18px}
/* slide 3 */
.axis{display:flex;align-items:center;gap:16px;font:600 17px var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--ink);margin:-8px 0 14px}
.axis .line{flex:1;height:2px;background:linear-gradient(90deg,var(--acc),var(--navy));position:relative}
.axis .line:after{content:"";position:absolute;right:-2px;top:-6px;border:7px solid transparent;border-left:12px solid var(--navy)}
.way{position:relative;padding-top:22px}
.way .role{font:italic 23px/1.3 var(--serif);color:var(--acc);margin-bottom:10px}
.way p{font-size:22px}
.criteria{margin-top:26px;background:var(--navy);color:#E8ECF2;border-radius:10px;padding:18px 26px 20px}
.crit-title{font:700 22px var(--serif);color:var(--peach);margin-bottom:10px}
.criteria b{display:block;font:700 22px var(--serif);color:#fff;margin-bottom:4px}
.criteria span{font-size:19px;line-height:1.35;display:block}
/* slide 4 */
.radars{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:-14px}
.radar-fig{text-align:center}
.radar{width:100%;height:auto;display:block}
.radar .ring{fill:none;stroke:var(--line);stroke-width:1.2}
.radar .spoke{stroke:var(--line);stroke-width:1}
.radar .area{fill:rgba(27,42,65,.22);stroke:var(--navy);stroke-width:2.5;stroke-linejoin:round}
.radar .dot{fill:var(--navy)}
.radar .dot.low{fill:var(--acc)}
.radar .lab{font:15px var(--sans);fill:var(--ink)}
.radar .lab.low{fill:var(--acc);font-weight:700}
.radar .pct{font-weight:700}
figcaption{font-size:21px;color:var(--navy);margin-top:-6px}
figcaption .origin{color:var(--ink)}
figcaption .overall{display:block;font-size:19px;color:var(--ink)}
.below{margin-top:12px}
.below .note{font-size:18.5px}
.note.warn{border-left:0;background:#fff;border-radius:10px;padding:12px 16px;color:var(--navy)}
.below .note:first-child{padding:12px 0}
/* slide 5 */
.stats2{margin-top:6px}
.stats2 .stat .big{font-size:92px}
.band{margin-top:30px;background:var(--navy);color:#fff;border-radius:10px;padding:20px 26px;font:700 27px/1.3 var(--serif)}
/* slide 6 */
.flow{display:grid;grid-template-columns:1fr 34px 1fr 34px 1fr 34px 1fr;align-items:stretch;gap:8px;margin-top:-6px}
.step{border-radius:10px;padding:16px 18px;background:var(--card)}
.step.data{background:var(--blue)}
.step.model{background:#fff;border:2px dashed var(--acc)}
.step .who{display:block;font:700 14px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--acc);margin-bottom:6px}
.step b{display:block;font:700 24px var(--serif);color:var(--navy);margin-bottom:6px}
.step p{font-size:19px;line-height:1.35}
.arrow{align-self:center;text-align:center;font-size:32px;color:var(--acc)}
.status{margin-top:18px;font-size:19px}
/* slide 8 */
.end{grid-template-columns:1fr 1.05fr 1fr;margin-top:-4px}
.end p{font-size:20.5px;margin-bottom:10px}
.parts{list-style:none}
.parts li{display:grid;grid-template-columns:26px 1fr auto;gap:8px;align-items:center;font-size:18.5px;padding:4px 0;border-bottom:1px solid var(--line)}
.parts .pn{font:700 18px var(--serif);color:var(--acc)}
.parts .pt{color:var(--navy)}
.parts .ps{font:600 13px var(--sans);letter-spacing:.06em;text-transform:uppercase;padding:3px 8px;border-radius:20px;background:#fff}
.parts .ps.drafted{background:var(--navy);color:#fff}
.parts .ps.under-way{background:var(--acc);color:#fff}
.dark-card{background:var(--navy);color:#E8ECF2}
.dark-card h3{color:var(--peach)}
.qs{padding-left:22px}
.qs li{font-size:21px;line-height:1.35;margin-bottom:14px}
/* appendix */
.appendix h2{margin-bottom:14px}
.refs{columns:2;column-gap:44px;padding-left:24px;font-size:15.5px;line-height:1.35}
.refs li{margin-bottom:7px;break-inside:avoid}
.refs a{color:var(--navy)}

/* spacing pass: fill the 16:9 frame */
h1{margin-top:150px}
.slide:not(.title):not(.appendix) h2{margin-bottom:38px}
p{font-size:26px}
.grid2{gap:40px}
.stats{gap:32px}
.stat .big{font-size:112px;margin-bottom:14px}
.stat .big .of{font-size:52px}
.stat p{font-size:27px}
.card{padding:30px 32px}
.lead{font-size:28px;margin-bottom:24px}
blockquote{font-size:26px;padding:26px 30px;margin-bottom:24px}
.quote-col .note{font-size:23px}
.axis{margin:-10px 0 20px}
.way h3{font-size:32px}
.way .role{font-size:26px}
.way p{font-size:25px}
.criteria{margin-top:38px;padding:24px 30px 28px}
.crit-title{font-size:25px;margin-bottom:14px}
.criteria b{font-size:25px}
.criteria span{font-size:22px}
.radars{margin-top:-18px}
.radar .lab{font-size:19px}
.stats2{margin-top:16px}
.stats2 .stat .big{font-size:124px}
.band{margin-top:44px;font-size:32px;padding:26px 32px}
.flow{margin-top:4px}
.step{padding:20px 22px}
.step b{font-size:28px}
.step p{font-size:21.5px}
.status{margin-top:22px;font-size:20px}
.end h3{font-size:31px}
.end p{font-size:23.5px;margin-bottom:14px}
.parts li{font-size:21px;padding:7px 0}
.qs li{font-size:25px;margin-bottom:20px}
.refs{font-size:17px}

/* slide 3: four ways */
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.ways .way{padding:24px 24px 22px}
.ways .way h3{font-size:28px}
.ways .way .role{font-size:23px}
.ways .way p{font-size:21.5px;line-height:1.35}
.way.not-studied{background:transparent;border:2px dashed var(--line)}
.way.not-studied h3,.way.not-studied .role{color:var(--ink)}
.way .tag{display:inline-block;font:700 13px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:#fff;background:var(--ink);border-radius:20px;padding:4px 10px;margin-bottom:10px}
.ways .way p.why{font-size:18.5px;margin-top:10px;color:var(--navy)}
.grid5{display:grid;grid-template-columns:1.2fr repeat(3,1fr) 1.2fr;gap:16px}
.grid5 .way{padding:20px 20px 18px}
.grid5 .way h3{font-size:25px}
.grid5 .way .role{font-size:20.5px}
.grid5 .way p{font-size:19.5px}
.grid5 .way p.why{font-size:17px}
.way .tag.ev{background:var(--acc)}
/* slide 6: pilot */
.why-check{margin-top:16px;font-size:19px;color:var(--navy)}
.why-check + .status{margin-top:8px}
.flow3{grid-template-columns:1fr 40px 1fr 40px 1fr;margin-top:2px}
.flow3 .step p{font-size:21px}
.outcomes{margin-top:26px}
.out-title{font:700 22px var(--serif);color:var(--acc);margin-bottom:12px}
.outcomes .card{padding:20px 26px}
.outcomes .if{font-size:22px;margin-bottom:6px}
.outcomes .then{font:700 25px/1.3 var(--serif);color:var(--navy)}
/* prototype slide */
.proto{display:grid;grid-template-columns:1.05fr 1fr;gap:40px;margin-top:-8px}
.crit-head{font:700 20px var(--sans);color:var(--navy);margin-bottom:8px}
.groups{display:flex;flex-direction:column;gap:12px}
.grp{border-radius:10px;padding:12px 18px 10px}
.grp .gh{font:700 15px var(--sans);letter-spacing:.1em;text-transform:uppercase;margin-bottom:6px}
.grp ul{list-style:none;columns:2;column-gap:24px}
.grp li{display:flex;font-size:19.5px;line-height:1.3;padding:3px 0;break-inside:avoid;color:var(--navy)}
.grp .cn{flex:0 0 30px;font:700 18px var(--serif);color:var(--acc)}
.grp.tool{background:var(--navy)}
.grp.tool .gh,.grp.tool li,.grp.tool .cn{color:#fff}
.grp.ai{background:#fff;border:2px solid var(--acc)}
.grp.ai .gh{color:var(--acc)}
.grp.ppl{background:var(--card)}
.grp.ppl .gh{color:var(--ink)}
.wscode{font-size:19px;margin-top:4px;color:var(--navy)}
.wscode b{font-family:var(--sans);color:var(--acc)}
.jf{margin-top:16px;font-size:19px;line-height:1.35;color:var(--navy);background:#fff;border-radius:10px;padding:10px 16px}
.toolcard h3{font-size:30px;margin-bottom:14px}
.qrrow{display:grid;grid-template-columns:220px 1fr;gap:20px;align-items:center;margin-bottom:12px}
.qr svg{width:220px;height:220px;display:block;border-radius:6px}
.url{font:600 19px/1.35 var(--sans)}
.url a{color:var(--navy)}
.feat{padding-left:22px}
.feat li{font-size:19px;line-height:1.33;margin-bottom:8px}
/* fragments */
.frag{opacity:0;transition:opacity .35s}
.frag.shown{opacity:1}
/* help */
/* controls: previous, next, full screen; shown on mouse movement or keyboard focus */
#ctrl{position:absolute;right:28px;bottom:16px;display:flex;gap:6px;align-items:center;z-index:5}
#ctrl button{font:600 26px/1 var(--sans);color:var(--navy);background:rgba(255,255,255,.8);border:1.5px solid var(--line);border-radius:8px;width:40px;height:40px;padding:0;display:inline-flex;align-items:center;justify-content:center;cursor:pointer}
#ctrl button:hover{border-color:var(--navy)}
#ctrl button:disabled{opacity:.35;cursor:default}
#ctrl svg{width:20px;height:20px}
#ctrl #pg{font:600 16px var(--sans);color:var(--ink);min-width:62px;text-align:center}
#ctrl.on-dark button{color:#fff;background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.4)}
#ctrl.on-dark #pg{color:#C9D3E0}
#stage .pageno{display:none}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
a:focus-visible,button:focus-visible{outline:3px solid var(--acc);outline-offset:3px;border-radius:3px}
.dark a:focus-visible,#ctrl.on-dark button:focus-visible{outline-color:var(--peach)}
@media (prefers-reduced-motion:reduce){.frag{transition:none}}
/* reading view: phones and narrow or portrait screens get the slides stacked and reflowed, not scaled down */
@media screen{
.reading,.reading body{overflow:auto;height:auto;background:var(--bg)}
.reading #stage{position:static;transform:none!important;width:auto;height:auto}
.reading .slide{display:flex!important;position:relative;inset:auto;height:auto;padding:28px 16px 18px;border-bottom:6px solid #111}
.reading .frag{opacity:1}
.reading #ctrl{display:none}
.reading .kicker{font-size:12px;margin-bottom:8px}
.reading h1{font-size:34px;margin:24px 0 12px}
.reading h2{font-size:25px;margin-bottom:16px!important}
.reading h3,.reading .way h3,.reading .grid5 .way h3,.reading .end h3,.reading .toolcard h3{font-size:20px}
.reading p,.reading li{font-size:16px!important;line-height:1.45}
.reading .lead{font-size:17px!important}
.reading .card{padding:16px}
.reading .grid2,.reading .grid3,.reading .grid4,.reading .grid5,.reading .proto,.reading .flow,.reading .flow3,.reading .end,.reading .radars,.reading .qrrow{grid-template-columns:1fr!important;gap:12px}
.reading .stats{gap:12px}
.reading .stat .big,.reading .stats2 .stat .big{font-size:52px;margin-bottom:6px}
.reading .stat .big .of{font-size:26px}
.reading blockquote{font-size:17px;padding:14px 16px}
.reading .axis{font-size:11px;margin:0 0 10px}
.reading .way .role,.reading .grid5 .way .role{font-size:16px!important}
.reading .grid5 .way p.why,.reading .ways .way p.why{font-size:14px!important}
.reading .criteria{margin-top:16px;padding:14px 16px}
.reading .crit-title,.reading .criteria b{font-size:18px}
.reading .criteria span{font-size:15px}
.reading .band{font-size:19px;margin-top:16px;padding:14px 16px}
.reading .step b{font-size:19px}
.reading .arrow{transform:rotate(90deg);font-size:24px}
.reading .outcomes{margin-top:14px}
.reading .outcomes .then{font-size:18px!important}
.reading .out-title{font-size:17px}
.reading .status,.reading .why-check{font-size:15px!important}
.reading .parts li{font-size:15px!important}
.reading .qs li{font-size:16px!important}
.reading .refs{columns:1;font-size:14px}
.reading .refs li{font-size:14px!important}
.reading .grp ul{columns:1}
.reading .grp .gh{font-size:13px}
.reading .jf{font-size:15px!important}
.reading .qr svg{width:180px;height:180px}
.reading .url{font-size:15px!important}
.reading figcaption{font-size:16px;margin-top:0}
.reading figcaption .overall{font-size:14px}
.reading footer.src{position:static;margin-top:16px;font-size:13px}
.reading .pageno{display:block!important;position:static;margin-top:8px;font-size:13px;text-align:right}
.reading .title .logos{position:static;align-self:flex-start;margin-bottom:8px}
.reading .title .logos img{height:44px}
.reading .subtitle{font-size:19px!important;margin-bottom:20px}
.reading .authors{font-size:16px!important}
.reading .event{font-size:15px!important;margin-bottom:20px}
.reading .grant{font-size:12px!important}
}
@media print{
 @page{size:1600px 900px;margin:0}
 html,body{background:#fff;overflow:visible;height:auto}
 #stage{position:static;transform:none!important;width:1600px;height:auto}
 .slide{display:flex!important;position:relative;width:1600px;height:900px;page-break-after:always;break-after:page}
 .frag{opacity:1!important}
 #ctrl,#sr{display:none}
 #stage .pageno{display:block!important}
}
'''

JS = r'''
(function(){
 const root=document.documentElement, stage=document.getElementById('stage');
 const slides=[...document.querySelectorAll('.slide')];
 const total=slides.filter(s=>!s.hasAttribute('data-appendix')).length; // appendix not counted
 const code=new URLSearchParams(location.search).get('code'); if(code){const w=document.getElementById('ws-code'); if(w) w.textContent=code;}
 const label=i=>(i<total?'Slide '+(i+1)+' of '+total:'Appendix')+': '+slides[i].dataset.title;
 slides.forEach((s,i)=>{const n=document.createElement('div');n.className='pageno';n.setAttribute('aria-hidden','true');n.textContent=(i<total?(i+1)+' / '+total:'Appendix');s.appendChild(n);
  s.id='s'+(i+1);s.setAttribute('role','group');s.setAttribute('aria-roledescription','slide');s.setAttribute('aria-label',label(i))});
 const sr=document.getElementById('sr'), ctrl=document.getElementById('ctrl'), pg=document.getElementById('pg'), prevB=document.getElementById('prev'), nextB=document.getElementById('next'), fsB=document.getElementById('fs');
 let cur=0;
 // reading view on phones and narrow or portrait screens: slides stacked and reflowed
 const mq=matchMedia('(max-width: 820px), (max-aspect-ratio: 4/5)');
 const reading=()=>root.classList.contains('reading');
 function fit(){if(reading()){stage.style.transform='';return}const k=Math.min(innerWidth/1600,innerHeight/900);stage.style.transform=`translate(-50%,-50%) scale(${k})`}
 function mode(){root.classList.toggle('reading',mq.matches);fit()}
 function frags(i){return ONLINE_FLAG||reading()?[]:[...slides[i].querySelectorAll('.frag')]}
 function show(i,fromBack){cur=Math.max(0,Math.min(slides.length-1,i));slides.forEach((s,j)=>s.classList.toggle('active',j===cur));
  frags(cur).forEach(f=>f.classList.toggle('shown',!!fromBack));history.replaceState(null,'','#'+(cur+1));document.title=slides[cur].dataset.title+' · Assistance Without Surrender';
  if(!reading())sr.textContent=label(cur);prevB.disabled=cur===0;nextB.disabled=cur===slides.length-1;
  pg.textContent=cur<total?(cur+1)+' / '+total:'Appendix';ctrl.classList.toggle('on-dark',slides[cur].classList.contains('dark'))}
 function next(){const h=frags(cur).find(f=>!f.classList.contains('shown'));if(h){h.classList.add('shown');return}if(cur<slides.length-1)show(cur+1)}
 function prev(){const s=frags(cur).filter(f=>f.classList.contains('shown'));if(s.length){s[s.length-1].classList.remove('shown');return}if(cur>0)show(cur-1,true)}
 // full screen from the F key or the button (Safari uses the webkit names; the button is hidden where there is no full-screen mode, e.g. on iPhone)
 const fsEl=()=>document.fullscreenElement||document.webkitFullscreenElement;
 function toggleFS(){if(fsEl())(document.exitFullscreen||document.webkitExitFullscreen).call(document);else(root.requestFullscreen||root.webkitRequestFullscreen).call(root)}
 function fsState(){const t=fsEl()?'Exit full screen (F)':'Full screen (F)';fsB.setAttribute('aria-label',t.replace(' (F)',''));fsB.title=t}
 if(!(document.fullscreenEnabled||document.webkitFullscreenEnabled))fsB.hidden=true;
 fsB.addEventListener('click',toggleFS);document.addEventListener('fullscreenchange',fsState);document.addEventListener('webkitfullscreenchange',fsState);
 prevB.addEventListener('click',prev);nextB.addEventListener('click',next);
 addEventListener('keydown',e=>{
  if(e.key==='f'||e.key==='F'){toggleFS();return}
  const el=e.target.closest?e.target:document.body;
  if(reading()||(el.closest('a,button')&&[' ','Enter'].includes(e.key)))return;
  if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){e.preventDefault();next()}
  else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();prev()}
  else if(e.key==='Home')show(0);else if(e.key==='End')show(total-1)});
 addEventListener('click',e=>{if(reading()||(e.target.closest&&e.target.closest('a,button')))return;(e.clientX>innerWidth/3?next:prev)()});
 let tx=null;addEventListener('touchstart',e=>{tx=e.touches[0].clientX},{passive:true});
 addEventListener('touchend',e=>{if(tx===null||reading())return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>40)(d<0?next:prev)();tx=null});
 addEventListener('resize',fit);mq.addEventListener('change',()=>{mode();if(reading())slides[cur].scrollIntoView()});
 mode();
 const h=parseInt(location.hash.slice(1));show(isNaN(h)?0:h-1);
 if(reading()&&!isNaN(h))slides[cur].scrollIntoView();
})();
'''

html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Assistance Without Surrender</title>
<style>{CSS + ('.frag{opacity:1}' if ONLINE else '')}</style>{'<script src="../statystyki.js" defer></script>' if ONLINE else ''}</head>
<body><div id="stage">{"".join(slides)}<nav id="ctrl" aria-label="Slide controls"><button id="prev" aria-label="Previous slide" title="Previous slide (←)">‹</button><span id="pg" aria-hidden="true"></span><button id="next" aria-label="Next slide" title="Next slide (→ or space)">›</button><button id="fs" aria-label="Full screen" title="Full screen (F)"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></button></nav></div>
<p id="sr" class="sr-only" aria-live="polite"></p>
<script>{JS.replace('ONLINE_FLAG', 'true' if ONLINE else 'false')}</script></body></html>'''
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print(OUT, len(html))
