#!/usr/bin/env python3
"""Build the classroom toolkit and seven independent, offline HTML activities."""
import base64
import json
import zipfile
from html import escape as h
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'learning/vibe-coding'
SRC = DEST / 'src'
URL = 'https://mguhlin.github.io/learning/vibe-coding/'
ICON = """<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23000B1E'/%3E%3Cpath d='M8 24Q8 7 25 7Q25 24 8 24' fill='%2360D8FC'/%3E%3C/svg%3E">"""

def svg(label, content):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="{h(label)}"><rect width="640" height="300" fill="#000B1E"/>{content}</svg>'

def shadow(noon=False):
    sun = '<circle cx="320" cy="40" r="26" fill="#60D8FC"/>' if noon else '<circle cx="80" cy="70" r="30" fill="#60D8FC"/>'
    ground = '<path d="M0 225Q320 190 640 225V300H0Z" fill="#60D8FC"/>'
    shade = '<ellipse cx="330" cy="245" rx="36" ry="10" fill="#303B48" opacity=".6"/>' if noon else '<path d="M314 240 550 263 540 275 304 246Z" fill="#303B48" opacity=".6"/>'
    tree = '<path d="M310 240V130" stroke="#FEFEFE" stroke-width="16"/><path d="M310 150 275 120M310 175 350 140" stroke="#FEFEFE" stroke-width="9"/><circle cx="310" cy="100" r="58" fill="#0084CC"/><circle cx="266" cy="124" r="35" fill="#0084CC"/><circle cx="352" cy="123" r="38" fill="#0084CC"/>'
    return svg('A high sun and a short tree shadow' if noon else 'A low sun at left and a long tree shadow stretching right', sun+ground+shade+tree)

def garden(n=4,total=8):
    parts=''
    for i in range(total):
        x=105+(i%4)*110;y=48+(i//4)*102
        parts+=f'<rect x="{x}" y="{y}" width="100" height="92" rx="5" fill="{"#60D8FC" if i<n else "#FEFEFE"}" stroke="#303B48" stroke-width="3"/>'
        if i<n:parts+=f'<path d="M{x+50} {y+70}v-40" stroke="#000B1E" stroke-width="5"/><path d="M{x+50} {y+52}q-35-3-28-26 29 0 28 26m0 0q35-3 28-26-29 0-28 26" fill="#004883"/>'
    parts+='<text x="320" y="281" text-anchor="middle" fill="#FEFEFE" font-family="sans-serif" font-size="19">Each rectangle is an equal-sized garden bed</text>'
    return svg(f'{n} of {total} equal garden beds planted',parts)

def particles(kind):
    positions={0:[(235+55*x,80+55*y) for y in range(3) for x in range(4)],1:[(225,165),(280,180),(335,150),(390,180),(250,225),(310,230),(365,220)],2:[(205,70),(400,100),(275,190),(430,235),(185,245)]}[kind]
    return svg(['Model of closely packed particles in a solid','Model of particles close together in a liquid','Model of widely spaced particles in a gas'][kind],'<rect x="165" y="30" width="310" height="240" rx="12" fill="none" stroke="#C1CCD6" stroke-width="4"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="17" fill="#60D8FC"/>' for x,y in positions))

def notebook(label='A notebook with evidence, revision marks, and a pencil'):
    return svg(label,'<rect x="160" y="25" width="300" height="250" rx="10" fill="#FEFEFE"/><path d="M205 25v250" stroke="#60D8FC" stroke-width="3"/><g stroke="#485360" stroke-width="7" stroke-linecap="round"><path d="M235 78h170M235 120h150M235 162h170M235 204h120"/></g><path d="M230 113h165" stroke="#9CA8B4" stroke-width="18" opacity=".55"/><path d="m485 60 20 10-65 150-25 24 5-35Z" fill="#60D8FC"/><path d="m415 244 10-11-6-5Z" fill="#303B48"/><g fill="#004883"><circle cx="183" cy="78" r="7"/><circle cx="183" cy="120" r="7"/><circle cx="183" cy="162" r="7"/><circle cx="183" cy="204" r="7"/></g>')

def kit():
    return svg('A field notebook, ruler, magnifying glass, and leaf','<rect x="60" y="58" width="170" height="200" rx="10" fill="#FEFEFE"/><path d="M95 105h100M95 140h100M95 175h80" stroke="#485360" stroke-width="6"/><rect x="255" y="210" width="310" height="40" rx="5" fill="#60D8FC"/><path d="M280 210v22m30-22v15m30-15v22m30-22v15m30-15v22m30-22v15m30-15v22m30-22v15m30-15v22" stroke="#000B1E" stroke-width="3"/><circle cx="370" cy="95" r="50" fill="#C1CCD6" stroke="#FEFEFE" stroke-width="12"/><path d="m407 132 48 49" stroke="#FEFEFE" stroke-width="18" stroke-linecap="round"/><path d="M500 135q-40-95 55-95 35 70-55 95" fill="#60D8FC"/><path d="m500 135 40-70" stroke="#000B1E" stroke-width="4"/>')

def habitat():
    content='<path d="M0 205Q320 160 640 205V300H0Z" fill="#C1CCD6"/><path d="M80 45h480M80 45v25m480-25v25" stroke="#60D8FC" stroke-width="3"/><text x="320" y="34" text-anchor="middle" fill="#FEFEFE" font-size="18" font-family="sans-serif">Your schoolyard plan</text>'
    for i in range(4):
        x=80+i*150
        content+=f'<g data-feature="1"><path d="M{x} 210v-55" stroke="#004883" stroke-width="10"/><circle cx="{x}" cy="140" r="43" fill="#0084CC"/><circle cx="{x-28}" cy="165" r="28" fill="#0084CC"/><circle cx="{x+28}" cy="165" r="28" fill="#0084CC"/></g>'
    for i in range(6):
        x=72+i*98
        content+=f'<g data-feature="0"><path d="M{x} 265v-37" stroke="#004883" stroke-width="5"/><circle cx="{x}" cy="226" r="15" fill="#9CA8B4"/><circle cx="{x}" cy="226" r="5" fill="#000B1E"/></g>'
    for i in range(2):
        content+=f'<g data-feature="2"><ellipse cx="{235+i*175}" cy="285" rx="48" ry="10" fill="#303B48"/><ellipse cx="{235+i*175}" cy="281" rx="42" ry="7" fill="#60D8FC"/></g>'
    return svg('A schoolyard with space for flower patches, shrubs, and shallow water dishes',content)

common = (' Build one complete standalone index.html with embedded CSS, JavaScript, and original inline SVG artwork. '
          'Use Nepantla Innovation’s website identity: Midnight Navy #000B1E, Porcelain White #FEFEFE, Deep Royal Blue #002454, Ocean Blue #004883, Innovation Blue #0084CC, Glacier Blue #60D8FC, Gunmetal #303B48, Slate Steel #485360, Polished Silver #C1CCD6, and Platinum #F0F3FA. Use Georgia headings and Aptos/Segoe UI body text, white reading surfaces, blue buttons, fine silver borders, and a navy header. Pair the activity with a relevant photorealistic opening image using an available image-generation tool or a teacher-supplied photo; ask for an image if neither is available. Embed the optimized photo as a data URI and identify generated imagery as illustrative. Keep assessment diagrams as precise SVGs. All interactions must work offline, '
          'with a keyboard and on a phone. Label controls, show visible focus, use at least 44-pixel touch targets, '
          'and announce feedback accessibly. Keep responses only in memory; do not use localStorage, cookies, accounts, '
          'analytics, APIs, external fonts, externally loaded images, scripts, or network requests. Include Reset or Restart. '
          'Return working HTML, not a mockup. After building, verify every answer, control, and reset path.')

items = [
 dict(id='shadow-detective', title='Shadow Detective', type='quiz', category='Exit tickets', grade='Grades 3–5', subject='Science',
      summary='Read a sun-and-shadow diagram, explain a pattern, and predict what changes by noon.', art=shadow(),
      intro='Study each illustration. Use the sun’s position and the shadow as evidence for your answer.',
      questions=[
        dict(question='The sun is low on the left. Which way does the tree’s shadow stretch?',options=['Toward the sun, to the left','Away from the sun, to the right','Straight upward'],answer=1,explanation='The tree blocks sunlight. Its shadow falls on the ground away from the sun.',art=shadow()),
        dict(question='When the sun is high overhead, what happens to this tree’s shadow?',options=['It becomes shorter','It always becomes longer','It points toward the sun'],answer=0,explanation='In this model, a higher sun makes the shadow shorter because the light reaches the ground at a steeper angle.',art=shadow(True)),
        dict(question='Which observation best supports the idea that sun position changes shadow length?',options=['The tree has green leaves','The tree is the same height in both views','The same tree has a long shadow with a low sun and a short shadow with a high sun'],answer=2,explanation='Comparing the same tree under two sun positions connects a change in the light source with a change in shadow length.',art=shadow())],
      reflection='Extend: How could you compare shadows at two times without looking directly at the sun?',
      brief='Create Shadow Detective, a three-question visual science exit ticket for grades 3–5. Illustrate a low sun at left casting a long tree shadow right, and a high sun casting a short shadow. Ask about direction, length, and evidence. Include immediate explanations, Back, Next, a results review, and an optional unscored reflection about comparing shadows safely. Never suggest looking directly at the sun.'),
 dict(id='fraction-garden',title='Fraction Garden',type='quiz',category='Exit tickets',grade='Grades 3–5',subject='Math',
      summary='Use equal garden beds to identify a fraction, compare amounts, and recognize equivalence.',art=garden(),
      intro='In the question diagrams, each rectangle represents an equal-sized garden bed. Blue beds are planted; white beds are empty.',
      questions=[
        dict(question='Four of eight equal beds are planted. What fraction is planted?',options=['4/8','4/4','8/4'],answer=0,explanation='The numerator counts the 4 planted beds. The denominator counts all 8 equal beds.',art=garden(4)),
        dict(question='Which fraction names the same planted amount as 4/8?',options=['1/4','1/2','3/4'],answer=1,explanation='Four out of eight equal beds is half of the garden, so 4/8 = 1/2.',art=garden(4)),
        dict(question='Six of eight beds are now planted. How does that compare with 4/8?',options=['6/8 is smaller','They are equal','6/8 is greater'],answer=2,explanation='With equal-sized beds and the same total of 8, six planted beds represent more area than four planted beds.',art=garden(6))],
      reflection='Connect: Why do the beds need to be equal-sized for these fraction models?',
      brief='Create Fraction Garden, a three-question math exit ticket for grades 3–5. Draw exactly eight equal garden beds in a two-by-four grid. Show four planted beds for 4/8 and equivalence to 1/2; then show six planted beds to compare 6/8 with 4/8. Count SVG partitions carefully. Include explanations, navigation, a score review, and an optional unscored reflection about equal-sized parts.'),
 dict(id='matter-sort',title='Matter Model Sort',type='sort',category='Sorting',grade='Grades 3–5',subject='Science',
      summary='Classify familiar materials as solids, liquids, or gases, using particle models as clues.',art=particles(0),
      intro='Classify each material in the stated classroom conditions. The pictures are simplified particle models, not photographs or particles drawn to scale.',
      categories=['Solid','Liquid','Gas'],entries=[
        dict(text='Ice cube, below freezing',category=0,art=particles(0),explanation='An ice cube is solid water: it keeps its own shape.'),
        dict(text='Water in a cup, room temperature',category=1,art=particles(1),explanation='Liquid water flows and takes the shape of the part of its container it occupies.'),
        dict(text='Air in a balloon',category=2,art=particles(2),explanation='Air is a mixture of gases that spreads out to fill its container.'),
        dict(text='Wooden block, room temperature',category=0,art=particles(0),explanation='The block is a solid with a stable shape.'),
        dict(text='Cooking oil, room temperature',category=1,art=particles(1),explanation='Cooking oil is a liquid that flows and takes its container’s shape.'),
        dict(text='Helium in a balloon',category=2,art=particles(2),explanation='Helium is a gas under these conditions.')],
      brief='Build Matter Model Sort for grades 3–5. Give six labeled cards: an ice cube below freezing, room-temperature water, air in a balloon, a room-temperature wooden block, room-temperature cooking oil, and helium in a balloon. Sort into Solid, Liquid, Gas using accessible select controls. Use original particle-model SVGs, explicitly labeled as simplified and not to scale. Include progress, Check my sort with a reason for every answer, correction, Reset, and Shuffle.'),
 dict(id='source-sense',title='Source Sense',type='sort',category='Sorting',grade='Grades 5–8',subject='Media literacy',
      summary='Distinguish an observation, an opinion, and a prediction in a fictional school-garden report.',art=notebook(),
      intro='These are invented statements from a school-garden report. Sort by what the sentence does: reports a recorded observation, expresses a preference, or forecasts a future event. Classification alone does not verify a claim.',
      categories=['Observation','Opinion','Prediction'],entries=[
        dict(text='Our log records three seedlings in Bed A today.',category=0,art=garden(3),explanation='This reports something recorded in a log. You would still inspect the log to verify it.'),
        dict(text='Sunflowers are the prettiest garden plants.',category=1,art=garden(4),explanation='“Prettiest” expresses a personal preference.'),
        dict(text='I expect the bean plant to grow taller next week.',category=2,art=garden(2),explanation='This forecasts a future change that can be tested later.'),
        dict(text='The ruler reading in our notebook is 12 centimeters.',category=0,art=kit(),explanation='This reports a recorded measurement, which can be checked against the notebook.'),
        dict(text='I think our class should choose purple flowers because I like them.',category=1,art=garden(6),explanation='This recommends a choice based on a personal preference.'),
        dict(text='We predict more seeds will sprout after the next watering.',category=2,art=garden(5),explanation='This makes a forecast. It needs later observations to evaluate it.')],
      brief='Create Source Sense, a media-literacy sorting activity for grades 5–8. Use six clearly fictional school-garden statements: two recorded observations, two personal opinions, and two future predictions. Provide the categories Observation, Opinion, Prediction with keyboard-friendly select controls. Explain that identifying a sentence type does not verify its truth. Add individual explanatory feedback, progress, Reset, Shuffle, and Check my sort. Avoid presenting fictional measurements as real research.'),
 dict(id='fieldwork-ready',title='Fieldwork Ready',type='check',category='Checklists',grade='Grades 4–7',subject='Science',
      summary='Plan a schoolyard observation with a focused question, useful tools, and a way to record evidence.',art=kit(),
      intro='Imagine investigating plant growth in a school garden. Use these checkpoints to prepare an observation plan with your teacher.',
      steps=[
        dict(title='I have a question I can investigate.',example='Instead of “Are plants interesting?”, ask “How does the height of the same bean seedling change over five school days?”'),
        dict(title='I know what to measure and keep consistent.',example='Measure from the soil surface to the highest growing point, using the same ruler and method each time. Record the units.'),
        dict(title='I selected tools that fit the question.',example='For plant height: a metric ruler and notebook. A magnifying glass can help describe leaves, but it does not measure height.'),
        dict(title='I have a place to record observations.',example='Draw a table with observation number, height in centimeters, and notes. Record what you see rather than what you hope will happen.'),
        dict(title='My teacher has approved the location and plan.',example='Agree on boundaries, accessible routes, and how to leave plants and animals undisturbed. Follow your school’s outdoor procedures.')],
      brief='Build Fieldwork Ready, a five-item science planning checklist for grades 4–7 investigating bean-seedling growth. Include an investigable question, a consistent measurement method, suitable tools, a recording table plan, and teacher approval of the location and procedures. Each checkbox needs a revealable, concrete example. Add completion progress, Reset, and a printable blank checklist. Keep it a preparation tool rather than a scored safety assessment.'),
 dict(id='revision-studio',title='Revision Studio',type='check',category='Checklists',grade='Grades 5–9',subject='Writing',
      summary='Move from a vague claim to a clear, supported explanation with five concrete revision checks.',art=notebook(),
      intro='Revise a paragraph arguing for a school garden. Open each example, then check the item when you have applied it to your own writing.',
      steps=[
        dict(title='My claim says something specific.',example='Before: “Gardens are good.” After: “A school garden would give our science classes a place to observe plant growth.”'),
        dict(title='I support my claim with relevant evidence.',example='Before: “Everyone learns better outside.” After: “In our class investigation, we recorded the same seedling’s height five times.” Use your actual results; do not invent measurements.'),
        dict(title='I explain how the evidence supports the claim.',example='Add: “Repeated measurements let us compare growth over time, which connects the garden to our science work.”'),
        dict(title='My ideas follow a clear order.',example='Try claim, evidence, explanation, then a closing sentence. Read the paragraph aloud to find jumps or repeated ideas.'),
        dict(title='I check clarity, punctuation, and source credit.',example='Replace an unclear “it” with “the seedling,” check sentence endings, and credit any outside information you actually used.')],
      brief='Create Revision Studio, a five-checkpoint writing self-assessment for grades 5–9. Use a school-garden argument to show concrete before-and-after examples for a specific claim, relevant evidence, explanation, organization, and editing/source credit. Never invent data or citations. Give each checkpoint a checkbox and Show example disclosure. Include completion progress, Reset, and a printable blank checklist. Do not automatically grade learners’ prose.'),
 dict(id='habitat-planner',title='Schoolyard Habitat Planner',type='habitat',category='Simulation',grade='Grades 5–8',subject='Science + math',
      summary='Spend a 12-token budget on flowers, shrubs, and water, then explain your design tradeoffs.',art=habitat(),
      intro='Explore a simple resource budget. Change the plan, inspect the illustration, and decide how to balance different habitat features.',
      brief='Build Schoolyard Habitat Planner for grades 5–8. Give learners 12 planning tokens and three labeled sliders: 0–6 flower patches at 1 token each, 0–4 shrubs at 2 tokens each, and 0–2 water dishes at 3 tokens each. Update an original SVG schoolyard and the budget immediately. Flag overspending and invite a mix of all three features without claiming it predicts wildlife numbers. Include an optional unscored rationale and Reset. Clearly call this a simplified planning model and suggest local research and adult approval for any real project.')
]

photo_descriptions = {
    'shadow-detective': 'A sunlit tree casts a long shadow across a school courtyard with blue architectural panels.',
    'fraction-garden': 'Eight equal blue planting trays, four with seedlings and four with bare soil, on a greenhouse bench.',
    'matter-sort': 'Water, ice, a wooden block, and an inflated blue balloon on a classroom science bench.',
    'source-sense': 'A bean seedling beside a notebook, ruler, pen, and laptop for checking observations.',
    'fieldwork-ready': 'A notebook, ruler, magnifying glass, pencil, and blue clipboard prepared for garden fieldwork.',
    'revision-studio': 'An adult educator revises a paragraph with a pencil beside a blue notebook and silver laptop.',
    'habitat-planner': 'A schoolyard garden with flowers, shrubs, a shallow water dish, and an accessible path.'
}

def photograph(item, embedded=False, eager=False):
    filename = f'images/{item["id"]}.webp'
    src = 'data:image/webp;base64,' + base64.b64encode((DEST / filename).read_bytes()).decode() if embedded else filename
    loading = 'eager' if eager else 'lazy'
    return f'<img src="{src}" alt="{h(photo_descriptions[item["id"]])}" width="1200" height="800" loading="{loading}" decoding="async">'

css = (SRC / 'activity.css').read_text()
js = (SRC / 'activity.js').read_text()
footer = '<footer><div class="wrap"><span>Miguel Guhlin · Vibe-Coding Classroom</span><a href="https://mguhlin.github.io/learning/vibe-coding/">Explore all seven examples</a></div></footer>'
for item in items:
    item['prompt'] = item['brief'] + common
    payload = json.dumps(item,ensure_ascii=False).replace('</','<\\/')
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(item['title'])} · Vibe-Coding Classroom</title><meta name="description" content="{h(item['summary'])}"><meta name="theme-color" content="#000B1E">
{ICON}<style>{css}</style></head><body><a class="skip" href="#activity">Skip to activity</a>
<header class="wrap topline"><a class="brand" href="{URL}">Vibe-Coding Classroom</a><span class="meta">Standalone HTML · Works offline</span></header>
<main class="wrap"><div class="activity-intro"><div class="intro"><p class="meta">{h(item['grade'])} · {h(item['subject'])}</p><h1>{h(item['title'])}</h1><p>{h(item['intro'])}</p></div><figure class="activity-photo">{photograph(item, embedded=True, eager=True)}<figcaption>AI-generated illustrative photograph.</figcaption></figure></div>
<section id="activity" class="panel" aria-label="Interactive activity" tabindex="-1"></section><div id="status" role="status" aria-live="polite"></div>
<p class="meta">No sign-in or tracking. Answers and notes stay in this tab and clear on reload.</p><noscript><p>This activity needs JavaScript for its local interactions. Enable it to begin; nothing is sent to a server.</p></noscript></main>{footer}
<script id="activity-data" type="application/json">{payload}</script><script>{js}</script></body></html>'''
    (DEST / 'examples' / f'{item["id"]}.html').write_text(html)

cards=[]
for item in items:
    filename=f'examples/{item["id"]}.html'
    cards.append(f'''<article class="example" data-category="{h(item['category'])}" id="{item['id']}">
<a class="example-art" href="{filename}" aria-label="Try {h(item['title'])}">{photograph(item)}</a>
<div class="example-body"><p class="category">{h(item['category'])}</p><h3>{h(item['title'])}</h3><p class="meta">{h(item['grade'])} · {h(item['subject'])}</p><p class="description">{h(item['summary'])}</p>
<div class="actions"><a class="button" href="{filename}">Try example</a><a class="download" href="{filename}" download>Download HTML</a></div>
<details class="prompt"><summary>View customization prompt</summary><p class="hint">Change the grade, topic, or language before pasting into your coding assistant.</p><pre id="prompt-{item['id']}">{h(item['prompt'])}</pre><button type="button" class="copy secondary" data-prompt="prompt-{item['id']}">Copy prompt</button></details></div></article>''')

filters=''.join(f'<button type="button" data-filter="{h(cat)}" aria-pressed="{str(cat=="All seven").lower()}">{h(cat)}</button>' for cat in ['All seven','Exit tickets','Sorting','Checklists','Simulation'])
main_css=(SRC/'toolkit.css').read_text()
main_js=(SRC/'toolkit.js').read_text()
html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Seven Standalone Vibe-Coding Examples · Miguel Guhlin</title>
<meta name="description" content="Seven image-rich classroom activities to try, download as standalone HTML, and customize with ready-to-copy vibe-coding prompts.">
<meta name="theme-color" content="#000B1E"><link rel="canonical" href="{URL}">
<meta property="og:type" content="website"><meta property="og:title" content="Seven Standalone Vibe-Coding Examples"><meta property="og:description" content="Try it. Download it. Make it your own. Seven visual classroom examples with customization prompts."><meta property="og:url" content="{URL}">
{ICON}<style>{css}\n{main_css}</style></head><body id="top"><a class="skip" href="#examples">Skip to examples</a>
<nav class="topnav" aria-label="Main navigation"><a class="brand" href="https://mguhlin.github.io/">MGuhlin.org</a><span>Vibe-Coding Classroom</span><a href="https://mguhlin.github.io/#projects">All creations</a></nav>
<header class="hero"><div class="hero-inner"><div class="hero-copy"><p class="context">A classroom toolkit by Miguel Guhlin</p><h1>Seven standalone<br>vibe-coding examples</h1>
<p class="hero-description">Start with something you can use. Explore a visual activity, download its single HTML file, then use the prompt to make it fit your learners.</p><div class="hero-actions"><a class="button" href="#examples">Explore the seven examples</a><a class="download" href="{URL}vibe-coding-classroom.zip" download>Download the full toolkit (.zip)</a></div>
<p class="hero-note">Two exit tickets · Two sorts · Two checklists · One simulation</p></div><figure class="hero-figure">{photograph(items[-1], eager=True)}<figcaption><span>Featured example</span><strong>Schoolyard Habitat Planner</strong><p>A small budget. A visual plan. A reason to explain your thinking.</p><a href="examples/habitat-planner.html">Try the planner</a></figcaption></figure></div></header>
<main><section class="how wrap" aria-labelledby="how-title"><h2 id="how-title">Try it. Download it. Make it your own.</h2><div class="how-grid"><p><strong>Explore an example.</strong> Test the activity and see how visuals, feedback, and reflection work together.</p><p><strong>Keep a copy.</strong> Download HTML and open it in a browser. Each activity works offline with everything included.</p><p><strong>Customize with AI.</strong> Copy a prompt into ChatGPT, Claude, Gemini, or another coding assistant. Review and test its output before sharing.</p></div></section>
<section id="examples" class="wrap examples" aria-labelledby="examples-title"><div class="section-head"><div><h2 id="examples-title">Choose a classroom starting point</h2><p>Different subjects. Four activity formats. Room for your ideas.</p></div><span id="count" role="status">7 examples</span></div>
<div class="toolbar" hidden><div class="filters" role="group" aria-label="Filter examples">{filters}</div><button type="button" id="collapse" class="secondary">Collapse prompts</button></div>
<div class="example-grid">{''.join(cards)}</div><p class="image-note">AI-generated photographs illustrate fictional classroom settings. Activity diagrams show the models used in the questions.</p><noscript><p>All seven examples, prompts, and downloads are available here. Enable JavaScript to use filters and copy buttons.</p></noscript></section>
<section class="wrap workshop" aria-labelledby="workshop-title"><h2 id="workshop-title">A 30-minute workshop</h2><div class="workshop-grid"><p><strong>5 minutes · Explore</strong><br>Try one example as a learner. Notice what the illustration helps you understand.</p><p><strong>15 minutes · Adapt</strong><br>Change a prompt’s topic, grade, or language. Ask your coding assistant to build the complete HTML.</p><p><strong>10 minutes · Test</strong><br>Check answers, keyboard controls, phone layout, offline use, and reset. Explain one change you made.</p></div><p class="privacy"><strong>Privacy by design.</strong> These seven activities use no accounts, tracking, or saved student responses. Generated adaptations need their own review. Share code rather than student information, and follow your school’s requirements.</p></section></main>
<footer><div class="wrap"><span class="brand">MGuhlin.org · Miguel Guhlin</span><div><a href="https://mguhlin.github.io/">All creations</a> · <a href="https://nepantlainnovation.com/branding/">Nepantla Innovation branding</a> · <a href="https://github.com/mguhlin/mguhlin.github.io/tree/main/learning/vibe-coding">Source</a></div></div></footer>
<a href="#top" id="back-to-top" aria-label="Back to top">↑</a><div id="copy-status" class="sr-only" role="status" aria-live="polite"></div><script>{main_js}</script></body></html>'''
(DEST/'index.html').write_text(html)
with zipfile.ZipFile(DEST/'vibe-coding-classroom.zip','w',zipfile.ZIP_DEFLATED) as archive:
    for filename in ['index.html',*[f'examples/{i["id"]}.html' for i in items],*[f'images/{i["id"]}.webp' for i in items]]:
        # Fixed archive metadata makes rebuilds reproducible; no maintenance date is displayed.
        info=zipfile.ZipInfo(filename);info.compress_type=zipfile.ZIP_DEFLATED
        archive.writestr(info,(DEST/filename).read_bytes())
print('Built toolkit, seven standalone activities, and ZIP download.')
