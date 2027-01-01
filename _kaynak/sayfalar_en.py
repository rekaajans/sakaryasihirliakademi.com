# -*- coding: utf-8 -*-
"""English pages. Built from sayfalar.py — do not run directly."""
from sablon import *

HL = 'class="hl"'


def ana_sayfa():
    planets = "".join(
        f'<a href="{url(p[0])}" class="planet" style="--a:{i*72}deg;--c:{p[3]}"><span>{ic(p[5])}<em>{short(p)}</em></span></a>'
        for i, p in enumerate(PROGS))
    cards_txt = {
        "matematik-ozel-dersi": "One-to-one and small-group lessons with our math teacher. Understanding, not memorising.",
        "ogrenci-koclugu": "A personal study plan, weekly follow-up and effective study habits.",
        "sihirli-okuma": "Sihirli Okuma: a speed-reading program that measures reading speed and comprehension and improves them level by level.",
        "sihirli-dikkat": "Sihirli Dikkat: a system that measures 13 cognitive areas and builds a personal list from 158 activities.",
        "sihirli-bilsem": "Sihirli Bilsem: original skill activities for grades 1–3 that spark curiosity and get children thinking.",
    }
    cards = "".join(
        f'''<a href="{url(p[0])}" class="card tilt reveal" style="--c:{p[3]}">
        <div class="card-ic">{ic(p[5])}</div><h3>{name(p)}</h3><p>{cards_txt[p[0]]}</p>
        <span class="more">Explore {ic("i-arrow")}</span></a>''' for p in PROGS)
    show = [
        ("matematik-ozel-dersi", 'Math is not something to fear, but a world to <span class="u">discover.</span>',
         "Our tutor is a math teacher. We first find the missing links, then fill them step by step in a language the student understands.",
         ["A personal lesson plan that starts with a level check", "Support for school math from primary to high school", "Preparation for the national LGS and YKS exams"]),
        ("ogrenci-koclugu", 'The right plan, regular follow-up, <span class="u">lasting success.</span>',
         "Working hard is not always enough; you need to work smart. We set goals, build the weekly plan together and stay by the student's side at every step.",
         ["A personal weekly study schedule", "Effective study techniques and time management", "Exam analysis and working together with parents"]),
        ("sihirli-okuma", 'Read faster, <span class="u">understand better.</span>',
         "Eye exercises, reading games and timed practice improve reading speed and comprehension together. A score after every exercise, a progress chart every week.",
         ["Beginner, Intermediate, Advanced and Professional levels", "Words-per-minute and comprehension tracking", "More time to spare in exams"]),
        ("sihirli-dikkat", 'Measure. Guide. <span class="u">Track.</span>',
         "Assessment batteries covering 13 cognitive areas show your child's strengths and areas to develop, and we prepare a personal activity list based on their needs.",
         ["3 assessment batteries, 158 activities", "Grades 1–12, content matched to grade level", "No labels, no made-up scores"]),
        ("sihirli-bilsem", 'Wonder. Try. <span class="u">Discover.</span>',
         "Original activities for grades 1–3 that build pattern recognition, visual thinking and problem solving in a playful way, for children curious about BİLSEM, Turkey's Science and Art Centres for gifted students.",
         ["Skill activities designed for grades 1–3", "Patterns, logic and visual-spatial thinking", "Exploring without fear of mistakes"]),
    ]
    rows = ""
    for i, (slug, h, t, bl) in enumerate(show):
        p = PROG[slug]
        vis = f'<img src="/assets/logo/{p[6]}.svg" alt="{name(p)}" class="lg-d"><img src="/assets/logo/{p[6]}-beyaz.svg" alt="" class="lg-l">' if p[6] else f'<div class="sc-ic">{ic(p[5])}</div><b>{name(p)}</b>'
        li = "".join(f"<li>{ic('i-check')}{x}</li>" for x in bl)
        rows += f'''<div class="srow{' rev' if i % 2 else ''}" style="--c:{p[3]};--c2:{p[4]}">
      <a href="{url(slug)}" class="svis reveal" aria-label="{name(p)}">
        <div class="svis-in">{vis}</div>
        <span class="sh1"></span><span class="sh2"></span><span class="sh3"></span>
      </a>
      <div class="stxt reveal">
        <span class="tag">{name(p)}</span>
        <h3>{h}</h3>
        <p>{t}</p>
        <ul class="feats">{li}</ul>
        <a href="{url(slug)}" class="btn btn-c">Learn more {ic("i-arrow","ic")}</a>
      </div>
    </div>'''
    why = [
        ("i-target", "We measure first", "We start with level tests and cognitive assessments, not guesswork."),
        ("i-user", "A personal plan", "Every child learns at their own pace. We fit the plan to the child, not the other way round."),
        ("i-layers", "Five programs, one place", "Math, coaching, reading, attention and Bilsem work together to support each other."),
        ("i-trend", "Visible progress", "Scores, charts and regular feedback let us follow progress together."),
        ("i-heart", "No labels, no pressure", "We never label children as “not good enough”; every attempt is a chance to learn."),
        ("i-users", "Working with parents", "We keep parents informed at every step and plan together what can be done at home."),
    ]
    why_html = "".join(f'<div class="icard tilt reveal"><div class="card-ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in why)
    words = ['Math', 'Student Coaching', 'Speed Reading', 'Attention', 'Bilsem', 'Confidence', 'Wonder. Try. Discover.'] * 2
    body = f"""<section class="hero" id="top">
  <canvas id="stars"></canvas>
  <div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div>
  <div class="container hero-in">
    <div class="hero-text">
      <h1 class="kicker reveal">Sihirli Akademi Sakarya · Speed Reading, Attention Training, Bilsem and Math</h1>
      <p class="h1 reveal">We grow your child's<br><span class="rotator" id="rotator"><span>reading speed</span></span><br>with a magic touch.</p>
      <p class="lead reveal">Math tutoring, student coaching, speed reading, attention training and Bilsem skills, all under one roof. We measure, we plan, we grow together.</p>
      <div class="hero-cta reveal">
        <a href="#programlar" class="btn btn-gold magnetic">Explore Programs {ic('i-arrow','ic')}</a>
        <a href="{wa_link('Hello, I would like to get information about Sihirli Akademi.')}" target="_blank" rel="noopener" class="btn btn-ghost btn-wa magnetic">{ic('i-wa','ic')} Message on WhatsApp</a>
      </div>
    </div>
    <div class="orbit-wrap reveal">
      <div class="orbit-ring r1"></div><div class="orbit-ring r2"></div>
      <div class="orbit-core"><img src="/assets/logo/akademi-beyaz.svg" alt=""></div>
      <div class="orbit">{planets}</div>
    </div>
  </div>
  <a href="#programlar" class="scroll-hint" aria-label="Scroll down"><span></span></a>
</section>

<div class="mq-kap"><div class="marquee" aria-hidden="true"><div class="marquee-track">
  {''.join('<span>' + w + '</span><i>✦</i>' for w in words)}
</div></div></div>

<section class="section" id="programlar">
  <div class="container">
    {sec_head('Our programs', f'Five programs, <span {HL}>one goal:</span> happy and successful children', 'Every child is different. First we get to know them, then we choose the best program together.')}
    <div class="cards">{cards}</div>
  </div>
</section>

<section class="section showcase">
  <div class="container">
    {sec_head('A closer look', f'Each program is <span {HL}>a world of its own</span>')}
    {rows}
  </div>
</section>

<section class="stats">
  <div class="container stats-in">
    <div class="stat reveal"><b data-count="5">0</b><span>programs under one roof</span></div>
    <div class="stat reveal"><b data-count="158">0</b><span>attention-training activities</span></div>
    <div class="stat reveal"><b data-count="13">0</b><span>cognitive areas measured</span></div>
    <div class="stat reveal"><b data-count="4">0</b><span>reading levels</span></div>
  </div>
</section>

<section class="section">
  <div class="container">
    {sec_head('Why Sihirli Akademi?', f'The difference is in <span {HL}>the approach</span>')}
    <div class="igrid">{why_html}</div>
  </div>
</section>

<section class="section soft" id="surec">
  <div class="container">
    {sec_head('How we work', f'A magic journey in <span {HL}>four steps</span>')}
    <div class="steps">
      <div class="step reveal"><b>01</b><h3>Meet</h3><p>We meet the parent and student and listen to their expectations.</p></div>
      <div class="step reveal"><b>02</b><h3>Measure</h3><p>Level tests and cognitive assessments show strengths and areas to develop.</p></div>
      <div class="step reveal"><b>03</b><h3>Plan</h3><p>Based on the results, we tailor the program and study plan to your child.</p></div>
      <div class="step reveal"><b>04</b><h3>Follow up</h3><p>With regular assessment and feedback we track progress and keep parents informed.</p></div>
    </div>
  </div>
</section>

{faq([
    ("Which age groups do you work with?", "It depends on the program. Sihirli Bilsem is for grades 1–3 and Sihirli Dikkat for grades 1–12. Math tutoring, student coaching and Sihirli Okuma are open to students from primary to high school."),
    ("How do I know which program suits my child?", "In the first meeting we get to know your child and, if needed, run a short level check. Then we recommend the most suitable program or combination of programs."),
    ("Can my child join more than one program?", "Yes. The programs complement each other; for example, a student taking math lessons can support calculation speed with Sihirli Dikkat and reading speed with Sihirli Okuma."),
    ("Do the Sihirli platforms need to be installed?", "No. Sihirli Okuma, Sihirli Dikkat and Sihirli Bilsem run in the browser with no installation. Student accounts are opened through our centre."),
    ("How much does it cost?", "Fees depend on the program and the number of lessons. Call us or message us on WhatsApp for up-to-date information."),
])}

{contact_block(sid="iletisim-form")}
"""
    return page("home", "Sihirli Akademi Sakarya | Speed Reading, Attention, Bilsem, Math",
                "Sihirli Akademi in Sakarya: math tutoring, student coaching, Sihirli Okuma (speed reading), Sihirli Dikkat and Sihirli Bilsem programs.",
                body)


def matematik():
    s = "matematik-ozel-dersi"
    body = phero(s, 'Math Tutoring in Sakarya<br><span class="grad">Discovery, not fear.</span>',
                 "One-to-one and small-group lessons with our math teacher, planned around each student's level, learning pace and goals.",
                 ["One-to-one & small group", "Primary to high school", "National exam preparation", "Regular updates for parents"],
                 "<span>Math Tutoring</span>")
    body += intro(
        f'Struggling with math is usually caused by <span {HL}>one small missing link.</span>',
        ["Math is like a chain of connected links. A student who hasn't fully grasped fractions struggles with ratios, and a student who struggles with ratios gets stuck on word problems. Over time these small gaps grow and the student starts saying “I can't do math”.",
         "At Sihirli Akademi we measure the student's level before the first lesson and find the missing links one by one. Then we fill them in the right order, in a language the student understands and with plenty of examples. Our goal is not just better grades; it is for the student to regain their confidence in math.",
         "Our tutor is a math teacher. Every lesson moves through explanation, solving together and independent practice. Students don't leave saying “I understood”; they leave saying “I can do it”."],
        "Three principles of our lessons",
        ["<b>No moving on without understanding:</b> We don't start a new topic until the last one is solid.",
         "<b>A sense of success in every lesson:</b> We move from easy to hard in steps the student can achieve.",
         "<b>Measured progress:</b> Regular check tests make progress concrete."])
    body += grid_cards("Who is it for?", f'The right support for <span {HL}>every grade</span>', None, [
        ("i-shapes", "Primary (grades 1–4)", "Number sense, the four operations, times tables and reading word problems. A solid foundation makes every following year easier."),
        ("i-layers", "Middle school (grades 5–8)", "Fractions, decimals, ratio and proportion, algebra and geometry. In grade 8, math preparation for the LGS (the national high-school entrance exam)."),
        ("i-award", "High school (grades 9–12)", "Support with school math, preparation for school exams and math for the YKS (the national university entrance exam, TYT and AYT sessions)."),
        ("i-trend", "Catching up & moving ahead", "Students who want to close gaps, as well as curious students who want to go beyond their level."),
    ], cls="who4")
    body += grid_cards("What it brings", f'Students who make <span {HL}>peace with math</span>', None, [
        ("i-layers", "A solid foundation", "Missing topics are filled in the right order, so new topics rest on firm ground."),
        ("i-search", "Problem-solving strategy", "The habit of reading the question, separating the data, choosing a method and checking the answer."),
        ("i-zap", "Speed and accuracy", "Mental-math practice builds speed and cuts careless mistakes."),
        ("i-clock", "Exam tactics", "Time management, question selection and practice-exam analysis for a calm head on exam day."),
        ("i-smile", "Confidence in math", "“I can't do it” gives way to “I can try”."),
        ("i-calendar", "A regular study habit", "With homework and review routines, math becomes part of daily life."),
    ], soft=True)
    body += timeline("How it works", f'Planned progress <span {HL}>lesson by lesson</span>', [
        ("Meeting and level check", "We get to know the student and use a short level test to identify strong and missing topics."),
        ("A personal lesson plan", "We plan the order of topics and lesson frequency around the gaps and the goal (school, LGS, YKS)."),
        ("Lessons: explain, solve together, practise", "Each topic is reinforced through a short explanation, solving with the teacher and independent practice."),
        ("Homework and review", "Topic-specific homework and spaced review make learning stick."),
        ("Check tests and exam analysis", "Regular tests measure progress and we update the plan accordingly."),
        ("Updates for parents", "We regularly share progress and points to watch with parents."),
    ])
    body += grid_cards("Lesson options", f'A lesson format that <span {HL}>suits you</span>', "We agree on the lesson format in the first meeting, based on the student's needs and goals.", [
        ("i-user", "One-to-one lessons", "Full attention on the student. The most efficient format, at the student's own pace and focused on their own gaps."),
        ("i-users", "Small-group lessons", "With students at a similar level, learning from each other and staying motivated together."),
        ("i-target", "Exam-season program", "Intensive review, practice exams and gap-closing before LGS and YKS."),
    ], cls="who3")
    body += demo(f'Warm up your brain: <span {HL}>Quick Math</span>',
                 "Calculation speed is the hidden hero of success in math. See how many questions you can answer correctly in a row. Play with your child: who can get the longest streak?<br><br>At our centre we can also measure calculation speed and accuracy with the <b>Calculation Battery</b> of <a href='/en/sihirli-dikkat/'>Sihirli Dikkat</a>.",
                 game_math())
    body += tips(f'Ways to make math <span {HL}>fun at home</span>', [
        ("i-shapes", "Math in daily life", "Work out the change when shopping, measurements in the kitchen and time left on a journey together."),
        ("i-heart", "Avoid “I never liked it either”", "That sentence tells children math is a hard burden they can't escape."),
        ("i-clock", "Short but daily", "15–20 minutes of practice every day works far better than one long session a week."),
        ("i-refresh", "Mistakes are chances to learn", "Instead of being upset at a wrong answer, ask “where did you think differently?”."),
        ("i-search", "“Why?” instead of memorising", "Being curious about where a formula comes from makes it much harder to forget."),
        ("i-award", "Praise the effort", "Saying “you worked so patiently” instead of “you're so clever” builds resilience for hard problems."),
    ])
    body += faq([
        ("Where do the lessons take place?", f"Lessons take place at our centre in Alya İş Merkezi ({ADRES1}, Adapazarı)."),
        ("How many lessons a week are needed?", "It depends on the student's level, gaps and goals. We decide on lesson frequency together after the level check in the first meeting."),
        ("Is one-to-one or group better?", "One-to-one lessons suit students with clear gaps or who need to progress at their own pace; small groups suit students who are motivated by classmates at a similar level."),
        ("Is homework given?", "Yes. After each lesson we give homework at the student's level to reinforce the topic, and we check it together in the next lesson."),
        ("How will I follow my child's progress?", "We regularly share check-test results and the teacher's observations with you."),
    ])
    body += others(s)
    body += contact_block(s, f'Make peace with math, <span {HL}>starting today.</span>')
    return page(s, "Math Tutoring in Sakarya | LGS, YKS | Sihirli Akademi",
                "Math tutoring in Sakarya: one-to-one and small-group lessons with our math teacher, support from primary to high school, LGS and YKS math preparation.",
                body)


def kocluk():
    s = "ogrenci-koclugu"
    body = phero(s, 'Student Coaching in Sakarya<br><span class="grad">The right plan, lasting success.</span>',
                 "A partnership that teaches students not what to study but how to study: setting goals, planning and being by their side every week.",
                 ["Personal weekly plan", "One-to-one meetings", "Exam analysis", "Working with parents"],
                 "<span>Student Coaching</span>")
    body += intro(
        f'Working hard is not enough; you need to <span {HL}>work smart.</span>',
        ["Many students sit at their desk for hours and still don't get the results they want. The problem is usually not a lack of knowledge but a lack of planning, scattered studying, procrastination and lost motivation.",
         "That is exactly where student coaching comes in. A coach doesn't replace the teacher; they organise the student's learning journey. They clarify the goal, build a realistic plan, follow how it is applied and look for solutions together when obstacles appear.",
         "Through coaching, our students gradually become learners who can make their own plans, notice their own gaps and motivate themselves. For us, the greatest success is when a student needs us less and less."],
        "What does coaching change?",
        ["Vague goals become <b>measurable goals</b>",
         "Scattered studying becomes <b>a weekly plan</b>",
         "Procrastination becomes <b>small, regular steps</b>",
         "Anxiety becomes <b>a sense of control</b>",
         "Struggling alone becomes <b>student–coach–parent teamwork</b>"])
    body += grid_cards("Who is it for?", f'Do these sound <span {HL}>familiar?</span>', None, [
        ("i-clock", "“They just can't get started”", "We break procrastination by splitting work into small, doable steps."),
        ("i-refresh", "“They study a lot but see no results”", "We review their study method and replace unproductive habits with effective techniques."),
        ("i-target", "“It's exam year and there's no plan”", "For the national LGS and YKS exams we plan topic coverage, the practice-exam calendar and review."),
        ("i-phone", "“The phone always comes first”", "We set rules and routines together to manage distractions."),
        ("i-heart", "“Nerves stop them in exams”", "We work on ways to cope with exam anxiety and on an exam-day routine."),
        ("i-smile", "“Their motivation has dropped”", "By making small wins visible, we rebuild the student's belief in themselves."),
    ])
    body += grid_cards("What it brings", f'Skills that work at school <span {HL}>and in life</span>', None, [
        ("i-calendar", "Planning", "Making weekly and daily plans, sticking to them and updating them when needed."),
        ("i-clock", "Time management", "Balancing school, homework, review, social life and rest."),
        ("i-pen", "Effective study techniques", "Active recall, spaced repetition, note-taking and question-solving strategies."),
        ("i-shield", "Self-discipline", "Becoming a student who works for their own goals, not because of outside pressure."),
        ("i-heart", "Managing anxiety", "Staying calm before and during exams."),
        ("i-target", "Goal setting", "Breaking big goals into achievable small steps."),
    ], soft=True)
    body += timeline("How it works", f'Our coaching process, <span {HL}>step by step</span>', [
        ("Meeting and goal setting", "We listen to the student's goals, interests and expectations and set realistic, measurable goals."),
        ("Current-state analysis", "We look together at study habits, use of time, school grades and any practice-exam results."),
        ("A personal weekly schedule", "We prepare a workable weekly plan that fits the school timetable, social life and the student's energy."),
        ("Regular follow-up meetings", "We talk about how the plan went, find where they got stuck and build the next week together."),
        ("Exam and progress analysis", "We analyse practice-exam results topic by topic and feed the gap list back into the plan."),
        ("Parent meetings", "We share progress with parents and plan together how to support the student at home."),
    ])
    body += grid_cards("Techniques we learn together", f'Evidence-based <span {HL}>study methods</span>', "In coaching sessions we teach students to apply these techniques, found effective in learning research, to their own subjects.", [
        ("i-clock", "Pomodoro technique", "25 minutes of focused work, then a 5-minute break; a longer break after four rounds. Makes starting easier and reduces fatigue."),
        ("i-refresh", "Spaced repetition", "Reviewing a topic at growing intervals (1 day, 1 week, 1 month) greatly reduces forgetting."),
        ("i-search", "Active recall", "Closing the book and trying to remember, instead of re-reading, makes knowledge much more durable."),
        ("i-users", "Learning by teaching", "Being able to explain a topic simply, as if to someone else, shows whether it is really understood."),
        ("i-pen", "Mistake notebook", "Writing down wrong answers together with the reason prevents the same mistake from happening again."),
        ("i-layers", "Mixed practice", "Mixing different topics and question types prepares students for real exam conditions."),
    ], cls="who3", soft=True)
    body += demo(f'What does a coaching week <span {HL}>look like?</span>',
                 "In our coaching program every student has their own realistic weekly plan. Tasks are small and clear, and progress is visible. In the coach meeting at the end of the week we talk about what worked and what needs to change.",
                 game_plan())
    body += tips(f'Support the study environment <span {HL}>at home</span>', [
        ("i-home", "A fixed study spot", "Studying at the same desk every day helps the brain switch into “study mode” faster."),
        ("i-phone", "Phone in another room", "Just keeping the phone out of sight during study time improves focus."),
        ("i-moon", "Sleep comes first", "Learning is consolidated during sleep. Regular sleep is worth more than an extra hour of study."),
        ("i-award", "Praise effort, not results", "Recognising effort instead of grades helps children keep going when things get hard."),
        ("i-users", "Avoid comparisons", "Every child's journey is different. Comparisons lower motivation."),
        ("i-calendar", "Share the plan", "Putting the weekly plan on the fridge helps the whole family focus on the same goal."),
    ])
    body += faq([
        ("What is the difference between coaching and tutoring?", "Tutoring teaches the topics of a particular subject. Coaching organises how the student plans and studies all subjects and how they stay motivated. The two complement each other."),
        ("Which grades do you coach?", "We coach middle and high school students, especially those preparing for the national LGS (high-school entrance) and YKS (university entrance) exams. We also offer support for building study habits in the last years of primary school."),
        ("How often are the meetings?", "Follow-up meetings take place at regular intervals. We decide on the frequency together in the first meeting, based on the student's needs."),
        ("What is my role as a parent?", "Parents are an important part of the process. We keep you informed and plan together how you can support your child at home."),
        ("When will we see results?", "Every student is different. Changes in study habits are usually noticeable within the first weeks; academic results follow over time with regular practice."),
    ])
    body += others(s)
    body += contact_block(s, f'For a well-planned start, <span {HL}>message us.</span>')
    return page(s, "Student Coaching in Sakarya | Sihirli Akademi",
                "Student coaching in Sakarya: a personal weekly study schedule, effective study techniques, exam analysis and LGS / YKS preparation coaching.",
                body)


def okuma():
    s = "sihirli-okuma"
    body = phero(s, 'Speed Reading in Sakarya<br><span class="grad">Read faster, understand better.</span>',
                 "Sihirli Okuma is a speed-reading platform that measures reading speed and comprehension and improves them step by step with eye exercises, games and timed practice.",
                 ["4 levels", "Words-per-minute tracking", "Comprehension score", "Weekly progress chart"],
                 "<span>Speed Reading</span>")
    body += intro(
        f'Speed reading is not just speed; it is <span {HL}>smart reading.</span>',
        ["Reading is the key to every subject. A math problem, a science question and a Turkish paragraph all have to be read and understood first. A student who reads slowly or struggles to understand can run out of time in an exam even when they know the material.",
         "Sihirli Okuma is a speed-reading platform that measures reading speed and comprehension and develops the two together. Students start with a short placement test, and the system places them at the Beginner, Intermediate, Advanced or Professional level. They then progress through focus exercises, eye-span work, comprehension tests and timed reading practice.",
         "Speed reading isn't only about moving the eyes faster. Skimming a text, catching keywords, finding the main idea quickly and not getting stuck on unnecessary detail are all part of the skill. In Sihirli Okuma, speed and comprehension are always measured together."],
        "Measured after every exercise",
        ["<b>Reading speed</b> (words per minute)", "<b>Comprehension</b> percentage", "<b>Daily score</b>",
         "A personal scoreboard and <b>weekly charts</b>", "A <b>Level Test</b> at the end of each stage"])
    lv = [("1", "Beginner", "Eye exercises and focus work build the basic reading habits."),
          ("2", "Intermediate", "The eye span widens and reading word by word gives way to reading word groups."),
          ("3", "Advanced", "Timed reading and comprehension tests balance speed and understanding."),
          ("4", "Professional", "Fluent reading of long, demanding texts with high speed and high comprehension.")]
    lv_html = "".join(f'<div class="lvl reveal"><b>{n}</b><h3>{t}</h3><p>{d}</p></div>' for n, t, d in lv)
    body += f"""<section class="section soft">
  <div class="container">
    {sec_head('Levels', f'Step-by-step progress across <span {HL}>four levels</span>', 'Students start at the level that matches their placement test. The Level Test at the end of each stage decides the move to the next level.')}
    <div class="levels-big">{lv_html}</div>
  </div>
</section>"""
    body += grid_cards("Exercise types", f'All-round practice for <span {HL}>eyes, focus and understanding</span>', None, [
        ("i-target", "Focus exercises", "Work that helps keep attention on the text and read without drifting."),
        ("i-eye", "Eye-span widening", "Exercises that help the eye take in more words at a glance."),
        ("i-refresh", "Eye-muscle exercises", "Work that speeds up eye movements and reduces tiredness while reading."),
        ("i-clock", "Timed reading", "Reading practice against the clock to measure and increase speed."),
        ("i-search", "Comprehension tests", "Questions about the text to measure how much was understood."),
        ("i-smile", "Reading games", "Activities that turn reading into a game children enjoy."),
    ])
    body += grid_cards("Who is it for?", f'For every student <span {HL}>who reads</span>', None, [
        ("i-book", "Primary school students", "Children who have learned to read and want to read fluently, accurately and with understanding."),
        ("i-layers", "Middle school students", "Students preparing for the LGS high-school entrance exam who lose time on long paragraph questions."),
        ("i-award", "High school students", "Students looking for a speed and comprehension edge in the Turkish section of the university entrance exam and in long-text questions."),
        ("i-heart", "Reluctant readers", "Children who have drifted away from books because reading feels slow and tiring."),
    ], cls="who4", soft=True)
    body += f"""<section class="section exam">
  <div class="container exam-in">
    <div class="reveal">
      <span class="eyebrow">Exam advantage</span>
      <h2>In exams, time is won by <span {HL}>reading speed.</span></h2>
      <p>Time is what students struggle with most in exams, and it runs out fastest on paragraph questions. When reading speed goes up, the time needed to read the same text goes down, and the time saved can go into more questions and checking answers.</p>
      <p>Students trained in speed reading analyse questions faster and catch the main idea without getting stuck on details. Strategies such as skimming, spotting keywords and quickly eliminating options matter as much as raw speed.</p>
    </div>
    <div class="exam-cards">
      <div class="xc reveal">{ic('i-clock')}<b>Time</b><span>Less time on paragraph questions</span></div>
      <div class="xc reveal">{ic('i-search')}<b>Strategy</b><span>Skimming, keywords, elimination</span></div>
      <div class="xc reveal">{ic('i-target')}<b>Focus</b><span>Reading long texts without drifting</span></div>
      <div class="xc reveal">{ic('i-trend')}<b>Progress</b><span>Visible growth in weekly charts</span></div>
    </div>
  </div>
</section>"""
    body += timeline("How it works", f'The journey in <span {HL}>Sihirli Okuma</span>', [
        ("Placement test", "The student logs in and takes a short placement test. The system sets their level based on reading speed and comprehension."),
        ("Level placement", "The student is placed at Beginner, Intermediate, Advanced or Professional and starts with the matching sections."),
        ("Exercises", "They work through focus exercises, eye-span widening, comprehension tests and timed practice, section by section."),
        ("Scores and charts", "After every exercise, speed, comprehension and a daily score are calculated; progress is tracked on a personal scoreboard and weekly charts."),
        ("Level test", "A Level Test at the end of each stage recalculates the level and the student moves up a step."),
    ])
    body += demo(f'Feel your <span {HL}>reading speed</span>',
                 "Words will appear one at a time in the centre of the screen. Use the slider to speed up and see at how many words per minute you can still follow. The exercises in Sihirli Okuma help the eyes and mind get used to higher speeds step by step.",
                 game_read())
    body += tips(f'Building a reading habit: <span {HL}>what you can do at home</span>', [
        ("i-book", "Read together every day", "A shared 15–20 minute reading time is one of the strongest habits you can build."),
        ("i-heart", "Books that match their interests", "Dinosaurs, space, football… Books on topics they love turn reading into a pleasure."),
        ("i-users", "Ask them to retell", "Asking “what did you like most?” after reading strengthens understanding and expression."),
        ("i-phone", "Balance screen time", "Keeping screens off during reading time makes it easier to focus."),
        ("i-home", "A reading corner", "A comfy cushion and an easy-to-reach bookshelf make reading inviting."),
        ("i-award", "Lead by example", "Children of parents who read see reading as a natural habit."),
    ])
    body += faq([
        ("Doesn't speed reading reduce comprehension?", "In Sihirli Okuma, speed and comprehension are always measured together. After every exercise a comprehension percentage is calculated alongside reading speed; the aim is to improve both."),
        ("How is the student's reading level improved?", "With reading texts, eye-muscle exercises and games. The student works on sections that match their level and takes a Level Test at the end of each stage."),
        ("How does the scoring system work?", "The system automatically produces an evaluation based on the student's performance on the reading texts. Progress appears on the personal scoreboard and weekly charts."),
        ("At what age can a child start?", "Students who have learned to read and have basic reading skills can start. We assess suitability together in the first meeting."),
        ("How soon will we see results?", "Every student is different, but students who practise regularly can see clear progress within a few weeks. The weekly charts make this progress visible."),
    ])
    body += others(s)
    body += contact_block(s, f'Sign up for the placement test <span {HL}>today.</span>')
    return page(s, "Speed Reading Course in Sakarya | Sihirli Okuma | Sihirli Akademi",
                "Sihirli Okuma, Sakarya franchise: a 4-level speed-reading program that measures reading speed (words per minute) and comprehension, with eye exercises, reading games and weekly progress charts.",
                body)


def dikkat():
    s = "sihirli-dikkat"
    body = phero(s, 'Attention Training in Sakarya<br><span class="grad">Measure. Guide. Track.</span>',
                 "Sihirli Dikkat is an educational platform that measures attention and cognitive skills, prepares a personal activity list based on each child's needs and tracks their progress.",
                 ["13 cognitive areas", "158 activities", "3 assessment batteries", "Grades 1–12"],
                 "<span>Attention Training</span>")
    body += intro(
        f'Not random activities, but a personal plan <span {HL}>based on assessment.</span>',
        ["Every child's attention, memory and thinking skills develop differently. One child may be very quick at processing but struggle with working memory; another may excel at verbal skills but need to develop planning.",
         "Sihirli Dikkat lets us see these differences. The child first completes the assessment batteries. Based on the results, the areas where they need the most support are identified and a personal activity list is opened for them. So the study list is built from assessment results, not at random. Children with strong areas also get study suggestions.",
         "The platform runs in the browser, with no download, installation or app store. All activities are in Turkish and cover grades 1–12; children are only offered activities that match their own grade level."],
        "Sihirli Dikkat's principles",
        ["<b>No made-up scores:</b> No score is produced for a skill that hasn't been measured.",
         "<b>No labels:</b> Children see their results as stars and encouraging words, not number grades.",
         "<b>Respect for screen time:</b> Short sessions, no endless feed.",
         "<b>History is kept:</b> Change can be tracked across repeat assessments.",
         "<b>Privacy:</b> Results are visible only to the child's teacher and their centre."])
    bat = [("01", "Academic Level Analysis", "Measures math at the child's grade level.", "10 sections", "i-sigma"),
           ("02", "Cognitive Development Battery", "Measures 13 cognitive areas. Split into three short sessions; if interrupted, it continues where it left off.", "23 sections · 3 sessions", "i-layers"),
           ("03", "Calculation Battery", "Measures speed and accuracy in the four operations, skip counting and times tables.", "7 sections", "i-zap")]
    bat_html = "".join(f'<div class="bat tilt reveal"><span class="bn">{n}</span><div class="card-ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p><em>{m}</em></div>' for n, t, d, m, i in bat)
    body += f"""<section class="section soft">
  <div class="container">
    {sec_head('Step 1: Measure', f'Three assessment <span {HL}>batteries</span>', 'Completed results are stored permanently; history is not deleted on repeat assessments.')}
    <div class="bats">{bat_html}</div>
  </div>
</section>"""
    groups = [
        ("Core Functions", [("Attention", "Focusing on a task and sustaining that focus."), ("Processing Speed", "Handling simple information quickly and accurately."), ("Motor", "Hand–eye coordination and movement control.")]),
        ("Executive Functions", [("Fluid Reasoning", "Seeing relationships in a new problem and reaching a conclusion."), ("Planning & Strategy", "Thinking ahead about the steps toward a goal."), ("Inhibition", "Stopping impulsive responses and choosing the right one."), ("Cognitive Flexibility", "Adapting when the rules change.")]),
        ("Storage & Memory", [("Working Memory", "Holding information in mind while working with it."), ("Visual Memory", "Remembering what has been seen."), ("Verbal Memory", "Remembering what has been heard or read.")]),
        ("Crystallised Intelligence", [("Verbal Comprehension", "Understanding words and verbal relationships."), ("Reading", "Understanding and interpreting what is read."), ("Quantitative Knowledge", "Knowledge of numbers and mathematical concepts.")]),
    ]
    g_html = ""
    for gname, items in groups:
        li = "".join(f"<li><b>{a}</b><span>{d}</span></li>" for a, d in items)
        g_html += f'<div class="agroup reveal"><h3>{gname}</h3><ul>{li}</ul></div>'
    body += f"""<section class="section">
  <div class="container">
    {sec_head('Skills measured', f'13 cognitive areas, <span {HL}>4 main groups</span>', 'The Cognitive Development Battery measures these areas, and the activities target the same areas. In math there is also work on number sense, calculation strategies and mathematical thinking.')}
    <div class="agroups">{g_html}</div>
  </div>
</section>"""
    body += timeline("How it works", f'Measure, guide, <span {HL}>track</span>', [
        ("Measure", "The child completes the Cognitive Development Battery in three short sessions, followed by the Calculation Battery and, if needed, the Academic Level Analysis."),
        ("Guide", "Based on the results, up to three areas needing the most support are chosen and a personal list of up to six activities per area is opened."),
        ("Practise", "The child logs in from the browser with their own username and password and works through their list in short sessions."),
        ("Track", "The teacher sets assignments (for example, practising an activity three times), sets a due date and monitors study time. Weekly progress is tracked."),
        ("Re-measure", "Repeat assessments at intervals show the change; because history isn't deleted, progress can be compared."),
    ])
    body += demo(f'Test your <span {HL}>focus</span>',
                 "This grid is a classic exercise for attention and visual scanning. Find the numbers from 1 to 16 in order as fast as you can. Shuffle and try to beat your time!<br><br><small>This example does not replace the assessments on the Sihirli Dikkat platform; it is just a fun try-out.</small>",
                 game_schulte())
    body += tips(f'Daily habits that <span {HL}>support attention</span>', [
        ("i-moon", "Regular sleep", "Enough regular sleep is the most basic fuel for attention and memory."),
        ("i-target", "One thing at a time", "Keeping the TV and phone off during homework makes focusing easier."),
        ("i-clock", "Short study blocks", "Short sessions with breaks work better than long, tiring ones."),
        ("i-shapes", "Attention games", "Puzzles, memory cards, spot-the-difference and strategy games train attention in a fun way."),
        ("i-heart", "Movement and nature", "Outdoor play and physical activity help the mind rest and recharge."),
        ("i-phone", "Limit screen time", "Make time for calm activities instead of fast-moving screen content."),
    ])
    body += faq([
        ("Is Sihirli Dikkat a diagnostic tool?", "No. Sihirli Dikkat is an educational and developmental tool; it does not make medical diagnoses, does not claim to treat anything and does not replace an expert assessment. Results are an educational output only."),
        ("Does it need to be installed?", "No. Everything opens in the browser with the child's username and password. No installation, app store or extension is needed."),
        ("What if an assessment is interrupted?", "The battery continues where it left off. However, progress between sessions is stored in the browser, so if the device changes the battery starts again. Completed results are stored permanently."),
        ("Who can see the results?", "Only the child's teacher and their centre, that is, us. Teachers see only their own students."),
        ("How is an account opened?", "Student accounts are opened through authorised centres. As the Sakarya franchise, our centre sets up the account. Accounts are time-limited and close automatically when the period ends."),
        ("What if my child is strong in every area?", "Children who perform strongly also receive study suggestions, so their strengths are supported even further."),
    ])
    body += others(s)
    body += contact_block(s, f'Book an <span {HL}>assessment.</span>')
    return page(s, "Attention Training in Sakarya | Sihirli Dikkat | Sihirli Akademi",
                "Sihirli Dikkat, Sakarya franchise: 3 batteries measuring 13 cognitive areas, 158 activities and a personal study list. Grades 1–12, runs in the browser, no installation.",
                body)


def bilsem():
    s = "sihirli-bilsem"
    body = phero(s, 'Bilsem Skills in Sakarya<br><span class="grad">Wonder. Try. Discover.</span>',
                 "Sihirli Bilsem offers original skill activities for grades 1–3 that build pattern recognition, visual thinking, logic and problem solving in a playful way. BİLSEM is the name of Turkey's state Science and Art Centres for gifted children.",
                 ["Grades 1–3", "Original skill activities", "Learning through play", "Every attempt is a chance to learn"],
                 "<span>Bilsem Skills</span>")
    body += intro(
        f'Activities that feed curiosity and <span {HL}>get children thinking.</span>',
        ["The first years of primary school are when children's thinking skills grow fastest. At this age, seeing relationships between shapes, noticing patterns, breaking a whole into parts and trying different approaches are core skills that will help in every subject later on.",
         "Sihirli Bilsem offers original skill-building activities designed for students in grades 1–3. The activities are designed to spark curiosity and the desire to explore without putting the child under exam pressure. Here, a mistake is not a failure; every new attempt is a new chance to learn.",
         "An important note: Sihirli Bilsem is not an official exam application. The BİLSEM identification process is run by the Ministry of National Education. Our aim is to support children in developing their thinking skills in a fun and balanced way."],
        "With Sihirli Bilsem your child",
        ["learns to <b>notice</b> patterns and relationships",
         "practises <b>rotating and combining</b> shapes in their mind",
         "approaches problems in <b>different ways</b>",
         "explores <b>without fear</b> of mistakes",
         "comes to love thinking <b>like a game</b>"])
    body += grid_cards("Skills we work on", f'Big skills for <span {HL}>young minds</span>', None, [
        ("i-shapes", "Patterns and relationships", "Finding the rule in a sequence of shapes, colours and numbers and predicting what comes next."),
        ("i-refresh", "Visual-spatial thinking", "Rotating, folding and combining shapes in the mind."),
        ("i-search", "Visual attention", "Spotting differences and details between similar images."),
        ("i-layers", "Part and whole", "Finding the parts that make up a whole, and the missing piece."),
        ("i-sigma", "Numerical reasoning", "Discovering relationships between numbers and applying simple rules."),
        ("i-bulb", "Logic and problem solving", "Reaching conclusions from clues and trying different solutions."),
    ], soft=True)
    body += grid_cards("Who is it for?", f'Made for <span {HL}>grades 1–3</span>', None, [
        ("i-star", "Grade 1", "Curious children who have just started school and love learning through play."),
        ("i-star", "Grade 2", "Children who want to strengthen their thinking skills and discover new things."),
        ("i-star", "Grade 3", "Students interested in pattern, logic and visual-thinking activities."),
        ("i-heart", "Curious minds", "Children who never stop asking “Why?” and “How?” and love playing with puzzles."),
    ], cls="who4")
    body += f"""<section class="section info-sec">
  <div class="container info-in">
    <div class="reveal">
      <span class="eyebrow">Information for parents</span>
      <h2>How does the BİLSEM identification process <span {HL}>generally work?</span></h2>
      <p>Science and Art Centres (BİLSEM) are institutions of Turkey's Ministry of National Education (MEB) that aim to develop the talents of gifted students. In recent years the identification process has been carried out for students in grades 1, 2 and 3 of primary school, in the areas of general intellectual ability, art and music.</p>
      <p class="note" style="--c:#3B82F6">Dates and details are set each year in the “BİLSEM Student Identification and Placement Guide” published by MEB. Always follow the current guide and your school for up-to-date information.</p>
    </div>
    <ol class="mini-steps">
      <li class="reveal"><b>1</b><div><h3>Nomination</h3><p>The student is nominated by their class teacher based on the teacher's observations.</p></div></li>
      <li class="reveal"><b>2</b><div><h3>Preliminary assessment</h3><p>Nominated students take a group screening on a tablet.</p></div></li>
      <li class="reveal"><b>3</b><div><h3>Individual assessment</h3><p>Students who succeed in the preliminary assessment take a face-to-face individual assessment.</p></div></li>
      <li class="reveal"><b>4</b><div><h3>Results and enrolment</h3><p>Students who earn the right to enrol at BİLSEM are determined by the assessment results.</p></div></li>
    </ol>
  </div>
</section>"""
    body += timeline("How it works", f'The Bilsem journey at <span {HL}>Sihirli Akademi</span>', [
        ("Meet", "We get to know the child and family and listen to the child's interests and expectations."),
        ("Skill observation", "Through simple, fun activities we observe where the child is comfortable and where they need support."),
        ("Activity program", "We create a balanced activity program suited to the child's age and grade."),
        ("Explore and grow", "We work regularly with pattern, visual-thinking and logic activities, turning every attempt into a chance to learn."),
        ("Feedback", "We regularly share the child's progress and supportive activities that can be done at home with parents."),
    ])
    body += demo(f'Can you find <span {HL}>the pattern?</span>',
                 "In this little puzzle, shapes, colours and directions follow a rule. Work out which shape should replace the question mark. Every correct answer brings a new puzzle!",
                 game_puzzle())
    body += tips(f'For a curious mind: <span {HL}>what you can do at home</span>', [
        ("i-chat", "Welcome their questions", "Listen patiently to “Why?”; finding the answer together is worth more than the answer itself."),
        ("i-refresh", "Let them make mistakes", "Children who aren't afraid to try learn more. Instead of correcting, ask “how else could it be?”."),
        ("i-shapes", "Play thinking games", "Tangram, building blocks, puzzles and simple strategy games support visual and logical thinking."),
        ("i-heart", "Don't add pressure", "BİLSEM is not a race. Your child feeling valued matters more than any result."),
        ("i-search", "Observe nature", "Leaf shapes, clouds, insects… Nature is the richest classroom for patterns and curiosity."),
        ("i-pen", "Room to draw and create", "Free drawing, origami and inventing their own games feed creativity."),
    ])
    body += faq([
        ("Is Sihirli Bilsem the BİLSEM exam?", "No. Sihirli Bilsem is not an official exam application. It is a program of original activities aimed at developing the thinking skills of students in grades 1–3."),
        ("Who applies to BİLSEM?", "In the identification process, the student is nominated by their class teacher. The process and dates are set each year in the guide published by MEB."),
        ("Which grades can take part?", "Sihirli Bilsem activities are designed for students in grades 1–3."),
        ("Does Sihirli Bilsem guarantee a place at BİLSEM?", "No; no program can give such a guarantee. Sihirli Bilsem aims to develop children's pattern recognition, visual thinking, logic and problem-solving skills in a fun way."),
        ("Can my child join if they weren't nominated?", "Of course. The activities are suitable for all students in grades 1–3 who want to develop their thinking skills, independently of the BİLSEM process."),
    ])
    body += others(s)
    body += contact_block(s, f'Start the journey of discovery <span {HL}>today.</span>')
    return page(s, "Bilsem Preparation in Sakarya | Sihirli Bilsem | Sihirli Akademi",
                "Sihirli Bilsem, Sakarya franchise: original activities for grades 1–3 that develop pattern recognition, visual-spatial thinking, logic and problem solving.",
                body)


def iletisim():
    body = phero(None, 'Contact<br><span class="grad">We would love to meet you.</span>',
                 "Let's choose the best program for your child together. Call us, message us on WhatsApp or visit our centre in Alya İş Merkezi.",
                 [TEL, "Alya İş Merkezi", "Adapazarı / Sakarya"],
                 "<span>Contact</span>")
    body = body.replace('href="#basvuru"', 'href="#form-alani"')
    body += contact_block(None, f'Get in <span {HL}>touch.</span>', sid="form-alani", profiller=True)
    body += f"""<section class="section">
  <div class="container">
    {sec_head('Our programs', f'Which program <span {HL}>interests you?</span>')}
    <div class="ogrid">{prog_links()}</div>
  </div>
</section>"""
    return page("iletisim", "Contact | Sihirli Akademi Sakarya",
                f"Contact Sihirli Akademi Sakarya: {TEL}, {ADRES1} {ADRES2}.", body)


def hakkimizda():
    return hakkimizda_sayfasi({
        "title": "About Us | Tuğçe Kasa | Sihirli Akademi Sakarya",
        "desc": "Tuğçe Kasa, founder of Sihirli Akademi: a Sakarya University mathematics graduate, math teacher and speed reading and comprehension trainer in Sakarya.",
        "h1": 'About Us<br><span class="grad">There is magic in every child.</span>',
        "lead": "Sihirli Akademi is an education centre in Sakarya that brings math teaching together with speed reading and comprehension training to accompany students on their learning journey.",
        "facts": ["Math teaching", "Speed reading & comprehension training", "Sihirli Okuma · Dikkat · Bilsem Sakarya franchise"],
        "crumb": "About Us",
        "role": "Founder · Math Teacher · Speed Reading and Comprehension Trainer",
        "jobtitle": "Math Teacher, Speed Reading and Comprehension Trainer",
        "creds": [("i-award", "Sakarya University, Faculty of Arts and Sciences, Department of Mathematics (2013)"),
                  ("i-sigma", "Math teacher"),
                  ("i-book", "Speed reading and comprehension trainer")],
        "f_eyebrow": "From our founder",
        "f_title": 'Beyond teaching lessons: <span class="hl">discovering potential</span>',
        "paras": ["I graduated from the Department of Mathematics at Sakarya University's Faculty of Arts and Sciences in 2013. For many years I have combined my teaching experience as a math teacher and as a speed reading and comprehension trainer to accompany students on their learning journey.",
                  "My aim is not just to teach lessons or to help students turn pages faster; it is for every student to discover their own potential, understand what they read in depth and move forward with confidence.",
                  "By bringing analytical thinking together with strong focus and effective reading techniques, I help build a solid foundation for both school success and exam preparation."],
        "sign": "Founder",
        "p_eyebrow": "Our approach",
        "p_title": 'Three skills, <span class="hl">one result</span>',
        "p_sub": "Success doesn't come from a single subject. When we strengthen thinking, focus and reading together, students start to believe in themselves.",
        "pillars": [("i-sigma", "#7C3AED", "Analytical thinking", "Built through math: the habit of breaking a problem down, seeing connections and reasoning to a conclusion."),
                    ("i-eye", "#2BB3A3", "Strong focus", "Being able to gather and sustain attention, the precondition for learning that lasts."),
                    ("i-book", "#E4572E", "Effective reading", "Reading fast but deeply; understanding the question correctly and using time well.")],
        "result": ("Confidence", "A solid foundation at school and in exams, and a student who discovers their own potential."),
        "w_eyebrow": "Our values",
        "w_title": 'How <span class="hl">we work</span>',
        "why": [("i-target", "We measure first", "We start with level tests and cognitive assessments, not guesswork."),
                ("i-user", "A personal plan", "Every child learns at their own pace. We fit the plan to the child."),
                ("i-heart", "No labels, no pressure", "Every attempt is a chance to learn."),
                ("i-trend", "Visible progress", "Scores, charts and regular feedback let us follow progress together."),
                ("i-users", "Working with parents", "We keep parents informed at every step and plan together what can be done at home."),
                ("i-smile", "Learning with joy", "Games and activities turn learning into discovery, not a burden.")],
        "o_eyebrow": "What we do",
        "o_title": 'Five programs, <span class="hl">one roof</span>',
        "o_sub": "Alongside math tutoring and student coaching, we represent three education platforms in Sakarya.",
        "dealer": "Sihirli Akademi is the Sakarya franchise of the <b>Sihirli Okuma</b>, <b>Sihirli Dikkat</b> and <b>Sihirli Bilsem</b> programs.",
        "contact_h": 'Get in touch to <span class="hl">meet us.</span>',
    })


def tesekkurler():
    return tesekkur_sayfasi({
        "title": "Thank you | Sihirli Akademi Sakarya",
        "desc": "We've received your message.",
        "h1": 'Thank you!<br><span class="grad">We\'ve received your message.</span>',
        "lead": "We'll call you back as soon as possible. If you'd rather not wait, call us now or message us on WhatsApp.",
        "s_eyebrow": "What happens next", "s_title": 'What to <span class="hl">expect</span>',
        "adimlar": [("We call you", "We review your message and call you back on the number you gave."),
                    ("First meeting", "We listen to your child's needs and your expectations and answer your questions."),
                    ("Level check", "If needed, a short level check shows your child's strengths and areas to develop."),
                    ("Personal plan", "Together we choose the best program and study plan for your child.")],
        "p_eyebrow": "Meanwhile", "p_title": 'Get to know <span class="hl">our programs</span>',
    })


def gizlilik():
    return gizlilik_sayfasi({
        "title": "Privacy Policy | Sihirli Akademi Sakarya",
        "desc": "Privacy policy of Sihirli Akademi Sakarya and information notice under the Turkish Personal Data Protection Law (KVKK).",
        "h1": 'Privacy Policy<br><span class="grad">and data protection notice</span>',
        "lead": "How we collect your personal data, why we use it and what your rights are.",
        "facts": ["Turkish data protection law (KVKK)", "Data controller: Sihirli Akademi Sakarya", "info@sakaryasihirliakademi.com"],
        "crumb": "Privacy Policy",
        "tarih": "Last updated: 1 January 2027. The Turkish version of this notice prevails.",
        "bolumler": [
            ("1. Data controller", f"<p>This notice is issued by <b>Sihirli Akademi Sakarya</b> as data controller under Turkish Law No. 6698 on the Protection of Personal Data (KVKK).</p><p>Address: {ADRES1}, {ADRES2}<br>Phone: {TEL}<br>Email: <a href=\"mailto:info@sakaryasihirliakademi.com\">info@sakaryasihirliakademi.com</a></p>"),
            ("2. What we collect", "<ul><li><b>Information form:</b> parent's full name, phone number, student's grade, program of interest and your message.</li><li><b>Site usage data:</b> via Google Analytics: pages viewed, visit duration, device and browser, approximate location and clicks on the site (phone, WhatsApp, form submission).</li><li><b>Technical logs:</b> IP address and access time kept by the server for security.</li><li><b>Educational games:</b> the nickname, colour and grade the player chooses, and the game score. See section 10.</li></ul><p>We do not collect students' identity details, health data or any other special category of personal data through this site.</p>"),
            ("3. Why we use it", "<ul><li>To respond to your request and arrange a first meeting,</li><li>To recommend a suitable program,</li><li>To measure site usage and improve our content and services,</li><li>To keep the site secure and prevent misuse.</li></ul>"),
            ("4. Legal grounds", "<p>Your data is processed on the legal grounds set out in Article 5 of the KVKK: necessity for entering into a contract, our legitimate interest and, where required, your explicit consent.</p>"),
            ("5. Transfers", "<p>Form submissions reach us through the servers that provide our hosting and email. Site usage data is transferred to Google LLC as part of the Google Analytics service and may be processed on servers abroad. Otherwise your data is not shared with or sold to third parties; it may only be disclosed to competent authorities where required by law.</p>"),
            ("6. Cookies", "<p>We use Google Analytics cookies to measure visits <strong>only with your explicit consent</strong>. You can accept or decline in the bar shown on your first visit; if you decline, these cookies are never loaded. You can change your choice at any time via “Cookie settings” at the bottom of every page. Browser storage is used to remember your preferences (cookie choice, dark/light theme). You can also delete or block cookies in your browser settings; the site's basic functions will keep working.</p>"),
            ("7. Retention", "<p>Your data is kept for as long as the purpose requires and for the periods set by law, after which it is deleted, destroyed or anonymised. Leaderboard entries are deleted after 1 year without play.</p>"),
            ("8. Your rights", "<p>Under Article 11 of the KVKK you have the right to learn whether your data is processed, to request information about it, to learn the purpose of processing, to know the third parties it is transferred to, to request correction, deletion or destruction, to request that third parties be notified of these, to object to a result against you arising solely from automated analysis, and to claim compensation for damage caused by unlawful processing.</p>"),
            ("9. Contact", "<p>Send your requests to <a href=\"mailto:info@sakaryasihirliakademi.com\">info@sakaryasihirliakademi.com</a> or in writing to the address above. Requests are answered free of charge within 30 days at the latest.</p>"),
            ("10. Educational games and leaderboard", "<p>Our educational games do not ask for an account, real name, phone number or email. The player chooses a nickname and a grade.</p><ul><li><b>Public information:</b> when a player is added, the nickname, colour, grade and score are saved to the leaderboard and can be seen by anyone visiting the site. Please make sure your child does not use their real name, surname or school as a nickname.</li><li><b>Purpose:</b> this information is used only to show the leaderboard. It is not used for advertising or sold to third parties.</li><li><b>Security:</b> to prevent misuse, a digest generated from the IP address is kept temporarily and is not added to the leaderboard entry.</li><li><b>Stored on your device:</b> game progress and the sound setting are kept in your own browser and are removed if you clear your browser data.</li><li><b>Leaving the leaderboard:</b> the “Beni yarıştan çıkar ve kaydımı sil” (remove me and delete my record) button on the leaderboard deletes the entry. If you cannot reach it, a parent can send the nickname to <a href=\"mailto:info@sakaryasihirliakademi.com\">info@sakaryasihirliakademi.com</a> and we will delete it.</li></ul>"),
            ("11. Changes", "<p>This notice may be updated when needed. The current version is always published on this page.</p>"),
        ],
    })


def hepsi(yaz):
    yaz("home", ana_sayfa())
    yaz("matematik-ozel-dersi", matematik())
    yaz("ogrenci-koclugu", kocluk())
    yaz("sihirli-okuma", okuma())
    yaz("sihirli-dikkat", dikkat())
    yaz("sihirli-bilsem", bilsem())
    yaz("iletisim", iletisim())
    yaz("hakkimizda", hakkimizda())
    yaz("tesekkurler", tesekkurler())
    yaz("gizlilik", gizlilik())
