#!/usr/bin/env python3
"""Builds every page of the site. Edit the content in this file, then run:  python3 build.py
(The generated .html files are plain HTML and can also be edited directly.)"""
import os, html

L = {
  'email': 'sanaz.motie@mail.polimi.it',
  'linkedin': 'https://www.linkedin.com/in/sanaz-motie/',
  'github': 'https://github.com/sanazmotie',
  'paper': 'https://doi.org/10.1016/j.autcon.2025.106316',
  'mehdi': 'https://github.com/itsSMehdiM',
  'galaxy': 'https://github.com/sanazmotie/galaxy-morphology-classification',
  'polimi': 'https://www.polimi.it/en',
  'iust': 'https://en.wikipedia.org/wiki/Iran_University_of_Science_and_Technology',
}
E = html.escape
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
EXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'
TROPHY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0zM17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/></svg>'
MEDAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="15" r="5"/><path d="M8.5 11.5 6 3h4l2 5 2-5h4l-2.5 8.5"/></svg>'
CAP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/></svg>'

NAV = [('index.html','Home'),('about.html','About'),('research.html','Research'),('projects.html','Projects'),('experience.html','Experience'),('competitions.html','Competitions')]

def page(fname, title, desc, body, active=None):
    p = '../' if '/' in fname else ''
    nav = ''.join(f'<a href="{p}{h}"{" aria-current=page" if h==active else ""}>{t}</a>' for h,t in NAV)
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="Multi-page personal portfolio website of a robotics and control engineering student, with pages for research, projects, experience and robotics competitions. Indigo night hero sections with live robot-arm, SLAM and humanoid-walking animations, light lavender content sections with photo cards and galleries.">
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:image" content="{p}assets/img/hero-polimi.jpg">
<link rel="icon" href="{p}assets/img/avatar.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&family=Sora:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}css/style.css">
</head>
<body>
<header class="top"><div class="w">
 <a class="logo" href="{p}index.html">Sanaz Motie</a>
 <button class="menu" aria-label="Open menu" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
 <nav class="nav" aria-label="Main">{nav}<a class="cta" href="#contact">Contact</a></nav>
</div></header>
<main>
{body.replace("{P}", p)}
</main>
{footer(p)}
<dialog class="lb" aria-label="Photo viewer"><button class="x" aria-label="Close">×</button><img alt=""><p></p></dialog>
<script src="{p}js/main.js"></script>
</body>
</html>'''
    os.makedirs(os.path.dirname(fname) or '.', exist_ok=True)
    open(fname, 'w').write(doc)

def footer(p):
    return f'''<footer class="foot" id="contact"><div class="w">
 <p class="sub">Contact</p>
 <h2>Happy to talk about robotics, control, research positions and internships.</h2>
 <a class="mail" href="mailto:{L['email']}">{L['email']}</a>
 <div class="btns"><a class="btn solid" href="{L['linkedin']}" style="background:#fff;color:var(--garnet);border-color:#fff">LinkedIn {EXT}</a><a class="btn" href="{L['github']}" style="color:#fff;border-color:rgba(255,255,255,.35)">GitHub {EXT}</a></div>
 <div class="cols">
  <div><b>Pages</b>{''.join(f'<a href="{p}{h}">{t}</a>' for h,t in NAV)}</div>
  <div><b>Featured work</b><a href="{p}projects/tetris-robot.html">Vision-guided Tetris robot</a><a href="{p}projects/galaxy-classification.html">Galaxy classification</a><a href="{p}projects/robot-arm.html">Voice-controlled robot arm</a><a href="{p}projects/field-robotics.html">Field robotics in Berlin</a><a href="{p}projects/slam-robot.html">Camera-based SLAM robot</a><a href="{p}projects/rescue-maze.html">Rescue maze robot</a></div>
  <div><b>Profiles</b><a href="{L['linkedin']}">LinkedIn</a><a href="{L['github']}">GitHub</a><a href="mailto:{L['email']}">Email</a></div>
  <div><b>Places</b><a href="{L['polimi']}">Politecnico di Milano</a><a href="{L['iust']}">Iran University of Science and Technology</a><a href="{L['paper']}">Paper in Automation in Construction</a></div>
 </div>
 <small>© <span id="yr">2026</span> Sanaz Motie · Milan, Italy</small>
</div></footer>'''

def gal(items):
    return '<div class="gal">' + ''.join(f'<button class="{c} reveal" data-d="{i*60}"><img src="{{P}}assets/img/{f}" alt="{E(a)}" loading="lazy"></button>' for i,(f,a,c) in enumerate(items)) + '</div>'

def card(href, img, meta, title, text, more='Read the case study', cat='', video=None, d=0, pos=None):
    st = f' style="object-position:{pos}"' if pos else ''
    media = (f'<div class="media"><video src="{{P}}assets/video/{video}" poster="{{P}}assets/img/{img}" muted loop playsinline autoplay preload="metadata"></video></div>' if video
             else f'<div class="media"><img src="{{P}}assets/img/{img}" alt=""{st} loading="lazy"></div>' if img else '')
    tag = 'a' if href else 'div'
    hr = f' href="{href}"' if href else ''
    mo = f'<span class="more">{more} {ARROW}</span>' if href else ''
    dc = f' data-cat="{cat}"' if cat else ''
    return f'<{tag} class="card reveal"{hr}{dc} data-d="{d}">{media}<div class="body"><span class="meta">{E(meta)}</span><h3>{E(title)}</h3><p>{E(text)}</p>{mo}</div></{tag}>'

def rows(items):  # (when, title, org_html, text_html)
    return '<ul class="rows">' + ''.join(f'<li class="reveal"><span class="when">{E(w)}</span><div><h3>{E(t)}</h3>{f"<div class=org>{o}</div>" if o else ""}{f"<p>{x}</p>" if x else ""}</div></li>' for w,t,o,x in items) + '</ul>'

# ---------------- Content ----------------
PUBS = f'''<ul class="rows"><li class="reveal"><span class="when">2025</span><div>
 <h3 style="font-size:22px">Bluetooth Low Energy for indoor positioning: challenges, algorithms and datasets</h3>
 <div class="org" style="color:var(--mute)">M. Ghaemifar, <b style="color:var(--ink)">S. Motie</b>, <a href="{L['mehdi']}">S. M. Moosaviun</a>, Y. Nemati, S. Ebadollahi</div>
 <p><i>Automation in Construction</i>, Elsevier, 2025. A survey of BLE-based indoor positioning: how the technology evolved, the challenges BLE localisation faces, and the algorithms and datasets proposed to solve them.</p>
 <div class="btns"><a class="btn" href="{L['paper']}">Read the paper {EXT}</a></div></div></li></ul>'''

AWARDS = [('1st place','RoboCup Asia-Pacific 2018, Rescue Maze League','Dec 2018',1),('Best team technical challenge','RoboCup Asia-Pacific 2018, Rescue Maze League','Dec 2018',0),('Best hardware solution','RoboCup Asia-Pacific 2018, Rescue Maze League','Dec 2018',0),('2nd place','RoboCup Iran Open 2018, Rescue Maze League','Apr 2018',1),('Best presentation','RoboCup Iran Open 2018, Rescue Maze League','Apr 2018',0),('Top 0.5% in the national university entrance exam','Mathematics and physics, of 155,250 candidates','2020',2)]
AWARDS_HTML = '<div class="grid">' + ''.join(f'<div class="card reveal" data-d="{i%3*60}"><div class="body award"><i class="{"gold" if g==1 else ""}">{TROPHY if g==1 else CAP if g==2 else MEDAL}</i><div><span class="meta">{E(d)}</span><h3 style="margin:4px 0 4px">{E(t)}</h3><p>{E(o)}</p></div></div></div>' for i,(t,o,d,g) in enumerate(AWARDS)) + '</div>'

COMMITTEES = [
 ('Spring 2025','Co-chair, technical committee','FIRA RoboWorld Cup 2025, Tehran','Co-led the technical committee of the world cup edition held in Tehran.','fira-2025.jpg'),
 ('Nov 2024','Organizing committee and HuroCup co-chair','FIRA Eurasia Open 2024, Van, Turkey','Helped organise the open and co-chaired HuroCup, the humanoid robot league.','fira-eurasia.jpg'),
 ('Fall 2024','Organization committee','FIRA RoboWorld Cup at Techolympics','Organised the FIRA competitions held at the Techolympics event.','techolympics.jpg'),
 ('May 2024','Technical committee','Z-Tech 2024 AI and Robotics Innovation, FIRA RoboWorld Cup, Canada','Evaluated and scored teams and checked the technical quality of the event.','ztech-group.jpg'),
 ('2023','Technical committee, Mission Impossible league','FIRA Cup 2023','Set up and judged the Mission Impossible league.','fira-2023.jpg'),
 ('2021 – 2024','Technical committee, Rescue and In-Situ leagues','RoboCup IranOpen','Rule development, scenario design and performance evaluation in line with RoboCup standards.','iranopen-2024.jpg'),
]
COMM_HTML = '<div class="grid">' + ''.join(f'<button class="card reveal gal-card" data-d="{i%3*60}" style="text-align:left;border:0;padding:0;cursor:zoom-in;font:inherit"><div class="media" style="aspect-ratio:4/3"><img src="{{P}}assets/img/{img}" alt="{E(o)}" loading="lazy"></div><div class="body"><span class="meta">{E(d)}</span><h3>{E(t)}</h3><p><b style="color:var(--ink);font-weight:600">{E(o)}</b><br>{E(x)}</p></div></button>' for i,(d,t,o,x,img) in enumerate(COMMITTEES)) + '</div>'

TEACH = f'''<div class="split" style="align-items:start;grid-template-columns:minmax(0,3fr) minmax(0,2fr)">
 <div class="reveal">
  <div class="card" style="margin-bottom:28px"><div class="media" style="aspect-ratio:16/8"><img src="{{P}}assets/img/digital-lab.jpg" alt="Digital Control Lab class at Iran University of Science and Technology" loading="lazy"></div>
   <div class="body"><span class="meta">Fall 2024 and Spring 2025 · with Arian Hajizadeh</span><h3>Course instructor, Digital Control Lab</h3>
   <p>Iran University of Science and Technology. Digital controllers on the Arduino Due, controllers in continuous and discrete time including dead-beat control, and system identification.</p></div></div>
  <div style="overflow-x:auto"><table class="ct"><thead><tr><th>Course</th><th>Role</th><th>When</th></tr></thead><tbody>{''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>' for a,b,c in [('Linear Control','Teaching assistant · Dr. Ebadollahi, Dr. Ganjefar','Spring 2023, Spring 2024'),('Linear Algebra','Teaching assistant · Dr. Ebadollahi','Fall 2023, Fall 2024'),('Electrical Circuits II','Teaching assistant · Dr. Darestani Farahani','Spring and Fall 2024'),('Instrumentation','Teaching assistant','Spring 2024'),('Linear Control Lab','Lab assistant','2024'),('Industrial Control Lab','Lab assistant','2024')])}</tbody></table></div></div>
 <div class="reveal" data-d="100"><p class="sub">Outside the university</p>
  <div style="display:grid;gap:16px">{''.join(f'<div class="card"><div class="body award"><i>{ic}</i><div><span class="meta">{E(w)}</span><h3 style="margin:4px 0">{E(a)}</h3><p>{E(b)}</p></div></div></div>' for ic,a,b,w in [(CAP,'Robotics teacher','Novin Zehn','Summer 2024'),(CAP,'Python bootcamp instructor','scikit-learn, Matplotlib and SymPy','Spring 2024')])}</div></div>
</div>'''

# ---------------- Home ----------------
home = f'''
<section class="hero"><div class="w split">
 <div>
  <p style="font:600 16px/1.4 var(--h);color:#d9daf7;margin:0 0 22px">M.Sc. Automation and Control Engineering at <a href="{L['polimi']}" style="color:#fff">Politecnico di Milano</a></p>
  <h1 style="font-size:clamp(38px,4.8vw,64px)">I build robots that learn, balance and find their way.</h1>
  <p class="lead">I'm Sanaz Motie. I like building robots end to end: the PCB, the controller, the perception and, lately, the learning. My work covers SLAM and localization, model-based control, hardware-in-the-loop simulation and imitation learning on real robot arms.</p>
  <div class="btns" style="margin-top:30px"><a class="btn solid" href="{{P}}projects.html">See my projects {ARROW}</a><a class="btn" href="#contact">Get in touch</a></div>
 </div>
 <figure class="stage" style="margin:0;justify-self:center;width:auto"><img src="{{P}}assets/img/hero-polimi.jpg" alt="Sanaz in front of the main building of Politecnico di Milano" style="height:min(80vh,700px);width:auto;max-width:100%;object-fit:contain"></figure>
</div></section>

<section class="sec white"><div class="w">
 <div class="head reveal"><div><p class="sub">Selected work</p><h2>From robot arms to rescue mazes</h2></div><a class="btn" href="{{P}}projects.html">All projects {ARROW}</a></div>
 <div class="grid two">
  {card('{P}projects/robot-arm.html','robot-arm.jpg','Nov 2026 · Mosaico Physical AI hackathon','Voice-controlled robot arm with imitation learning','An SO-101 arm trained with LeRobot ACT to pack a figurine and stack cubes, with a voice agent that checks its own work.',video='robot-arm.mp4')}
  {card('{P}projects/field-robotics.html','berlin-bootcamp.jpg','Oct 2026 · TU Berlin and ATB','Field robotics on an agricultural robot','Path planning, path following and obstacle avoidance with ROS 2 on a real farm robot.',d=80,pos='50% 60%')}
  {card('{P}projects/slam-robot.html','thesis-defense.jpg','Sep 2024 · B.Sc. thesis','Two-wheeled robot with camera-based SLAM','An ESP32 robot that maps unknown spaces in real time, detects AprilTags and moves precisely with a PD controller.')}
  {card('{P}projects/rescue-maze.html','maze-robot-poster.jpg','2017 – 2018 · RoboCup Rescue Maze','Autonomous maze-solving rescue robot','Explores a maze, finds victims, drops rescue kits and returns home by the shortest path. 1st place at RoboCup Asia-Pacific 2018.',d=80,video='maze-robot.mp4')}
 </div>
</div></section>

<section class="sec dark"><div class="w split">
 <div class="reveal"><p class="sub">Now</p><h2>M.Sc. Automation and Control Engineering</h2>
  <p class="lead" style="margin-top:18px">Since 2025 I've been studying Automation and Control Engineering at <a href="{L['polimi']}">Politecnico di Milano</a>, after a B.Sc. in Electrical Engineering at Iran University of Science and Technology.</p>
  <div class="btns" style="margin-top:24px"><a class="btn solid" href="{{P}}about.html">About me {ARROW}</a></div></div>
 <div class="grid" style="grid-template-columns:minmax(0,1fr)">{''.join((f'<a class="card reveal" href="{{P}}projects/{"galaxy-classification" if "Neural" in b else "tetris-robot"}.html" data-d="{i*80}"><div class="body"><span class="meta">{a}</span><h3>{b}</h3><p>{c}</p><span class="more">Read the case study {ARROW}</span></div></a>' if 'Neural' in b or 'Laboratory' in b else f'<div class="card reveal" data-d="{i*80}"><div class="body"><span class="meta">{a}</span><h3>{b}</h3><p>{c}</p></div></div>') for i,(a,b,c) in enumerate([('Team project','Robotics Laboratory','Vision-guided Tetris robot: a camera finds six figures and the arm puts each one in its matching seat.'),('Course project','Humanoid Robotics','Balance and walking of a Unitree G1 in Python and MuJoCo: ZMP, support polygons and stability.'),('Course project','Dynamics of Electrical Machines and Drives','Speed control of a DC motor drive for tramway traction, modelled and simulated in MATLAB and Simulink.'),('Team project','Artificial Neural Networks and Deep Learning','Galaxy morphology classification for the course’s Kaggle challenge, with a weighted F1 of 0.881.')]))}</div>
</div></section>

<section class="sec" id="papers"><div class="w">
 <div class="head reveal"><div><p class="sub">Research</p><h2>Publications</h2></div><a class="btn" href="{{P}}research.html">Research {ARROW}</a></div>
 {PUBS}
</div></section>

<section class="sec white"><div class="w">
 <div class="head reveal"><div><p class="sub">Recognition</p><h2>Awards</h2></div></div>
 {AWARDS_HTML}
</div></section>

<section class="sec"><div class="w">
 <div class="head reveal"><div><p class="sub">Teaching</p><h2>Teaching at university and beyond</h2><p class="lead">Course instructor for the Digital Control Lab at Iran University of Science and Technology, plus teaching and lab assistant roles in six courses.</p></div></div>
 {TEACH}
</div></section>

<section class="sec white"><div class="w">
 <div class="head reveal"><div><p class="sub">Robotics competitions</p><h2>On the other side of the arena</h2><p class="lead">Since 2021 I've helped run robotics competitions: writing rules, designing scenarios and judging teams. Click a photo to enlarge it.</p></div></div>
 {COMM_HTML}
</div></section>
'''
page('index.html','Sanaz Motie · Robotics and control','Sanaz Motie, M.Sc. student in Automation and Control Engineering at Politecnico di Milano: robotics, control, SLAM and robot learning.',home,'index.html')

# ---------------- About ----------------
skills = [('Control and estimation','PID, Kalman filter, data fusion, Smith predictor, system identification'),('Modeling and simulation','MATLAB, Simulink, Simscape, hardware-in-the-loop, SLDRT, MuJoCo'),('Robotics and vision','ROS 2, SLAM, OpenCV, LiDAR, LeRobot, imitation learning'),('Embedded and hardware','STM32, ESP32, Arduino, PLC, Altium Designer'),('Programming','Python, C, C++, MATLAB, Git, LaTeX'),('Languages','English (TOEFL iBT 98), Persian')]
certs = [('Field Robotics Bootcamp','Technische Universität Berlin','Oct 2026'),('Physical AI Hackathon, Physical Education Vol. 1','Mosaico','Nov 2026'),('Automotive Career Competition','Politecnico di Milano','Apr 2026'),('AI Career Competition','Politecnico di Milano','Apr 2026'),('TOEFL iBT 98','Listening 30, reading 24, speaking 23, writing 21','Jan 2025'),('Technical committee certificate','Z-Tech 2024, FIRA RoboWorld Cup','May 2024'),('Understanding Prompt Engineering','DataCamp','Sep 2024'),('Intermediate Python','DataCamp','Aug 2024'),('Supervised Learning with scikit-learn','DataCamp','Aug 2024'),('AI Hackathon','MTN Irancell','Dec 2023'),('Best video presentation of summer internship','Iran University of Science and Technology','Sep 2023'),('MATLAB','University of Tehran','2021')]
about = f'''
<section class="hero"><div class="w split">
 <div><div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><span>About</span></div>
  <h1>Engineer, builder, teacher.</h1>
  <p class="lead">M.Sc. student in Automation and Control Engineering at Politecnico di Milano, with a B.Sc. in Electrical Engineering from Iran University of Science and Technology.</p></div>
 <div class="stage" style="max-width:400px;justify-self:end"><img src="{{P}}assets/img/tech-clash.jpg" alt="Sanaz at the Reply Student Tech Clash 2026" style="width:100%;aspect-ratio:4/5;object-fit:cover;object-position:50% 30%"></div>
</div></section>

<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">My story</p><h2>From a rescue maze in 2018 to robot learning in Milan</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px">
  <p>I started with robotics competitions in high school: with my teammate I designed and built a maze-solving rescue robot that won 1st place at RoboCup Asia-Pacific 2018. I've stayed close to competitions ever since, now on the other side, writing rules and judging teams for RoboCup and FIRA events.</p>
  <p>At Iran University of Science and Technology I studied electrical engineering and finished among the top four students. In the Control and Artificial Intelligence Lab with Dr. Saeed Ebadollahi I worked on SLAM, computer vision and Bluetooth indoor positioning, and co-authored a survey published in <i>Automation in Construction</i>. I also taught: I was course instructor for the Digital Control Lab and a teaching assistant in several control courses.</p>
  <p>Now I'm at Politecnico di Milano, in the electronics and control team of Green Mecc's Shell Eco-marathon car, and working with humanoids, field robots and imitation learning on real robot arms.</p>
 </div>
</div></section>

<section class="sec"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">Education</p><h2>Two universities, one direction</h2>
  {rows([('2025 – now','M.Sc. Automation and Control Engineering',f'<a href="{L["polimi"]}">Politecnico di Milano</a>','Courses include humanoid robotics, electrical machines and drives, and control.'),('2020 – 2025','B.Sc. Electrical Engineering',f'<a href="{L["iust"]}">Iran University of Science and Technology</a>','Top 4 student. Thesis on a two-wheeled robot with camera-based SLAM, supervised by Dr. Saeed Ebadollahi.')])}</div>
 <figure class="reveal" data-d="100" style="margin:0"><img src="{{P}}assets/img/thesis-defense.jpg" alt="Defending the B.Sc. thesis at Iran University of Science and Technology" style="border-radius:20px;width:100%;max-height:560px;object-fit:cover"><figcaption style="font:500 14px/1.4 var(--h);color:var(--mute);margin-top:10px">Defending my B.Sc. thesis at Iran University of Science and Technology.</figcaption></figure>
</div></section>

<section class="sec white"><div class="w">
 <div class="head reveal"><div><p class="sub">Toolbox</p><h2>Skills</h2></div></div>
 <div class="grid">{''.join(f'<div class="card reveal" data-d="{i%3*70}"><div class="body"><h3>{E(a)}</h3><p>{E(b)}</p></div></div>' for i,(a,b) in enumerate(skills))}</div>
</div></section>

<section class="sec"><div class="w">
 <div class="head reveal"><div><p class="sub">Always learning</p><h2>Certificates</h2></div></div>
 <div class="grid">{''.join(f'<div class="card reveal" data-d="{i%3*60}"><div class="body"><span class="meta">{E(o)} · {E(y)}</span><h3 style="font-size:17px">{E(t)}</h3></div></div>' for i,(t,o,y) in enumerate(certs))}</div>
</div></section>
'''
page('about.html','About · Sanaz Motie','About Sanaz Motie: story, education, skills and certificates.',about,'about.html')

# ---------------- Research ----------------
research = f'''
<section class="hero"><div class="w split">
 <div><div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><span>Research</span></div>
  <h1>Robots that know where they are.</h1>
  <p class="lead">At the Control and Artificial Intelligence Lab at Iran University of Science and Technology I worked on localization: camera-based SLAM for real-time robotics and Bluetooth Low Energy for indoor positioning.</p>
  <div class="btns" style="margin-top:28px"><a class="btn solid" href="#papers">Publications {ARROW}</a></div></div>
 <div class="stage"><canvas id="slam" role="img" aria-label="Animation: a robot explores an unknown floor, builds an occupancy map from its sensor and detects AprilTags on the walls"></canvas>
  <div class="cap"><span><b style="background:#a9a2ff"></b>Mapped walls</span><span><b style="background:rgba(255,255,255,.3)"></b>Free space</span><span><b style="background:#ff9b7a"></b>Robot path and tags</span></div></div>
</div></section>

<section class="sec white"><div class="w">
 <div class="head reveal"><div><p class="sub">Feb 2023 – Jul 2025</p><h2>Research assistant, Control and Artificial Intelligence Lab</h2><p class="lead">Iran University of Science and Technology, with Dr. Saeed Ebadollahi.</p></div></div>
 <div class="grid">{''.join(f'<div class="card reveal" data-d="{i*70}"><div class="body"><span class="meta">{a}</span><h3>{b}</h3><p>{c}</p></div></div>' for i,(a,b,c) in enumerate([('Vision','SLAM and computer vision','Camera-based SLAM and OpenCV for real-time robotics, which became my B.Sc. thesis robot.'),('Localization','Bluetooth Low Energy','Real-time indoor localization with BLE beacons and signal strength.'),('Survey','Published review','Co-authored a survey of BLE indoor positioning in Automation in Construction.')]))}</div>
</div></section>

<section class="sec"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">B.Sc. thesis · 2024</p><h2>Two-wheeled robot with camera-based SLAM</h2>
  <p class="lead" style="margin-top:16px">An ESP32 robot that maps unknown environments in real time with vision-based SLAM, detects AprilTags, and uses a PD controller for precise motion, with a web interface for remote control.</p>
  <div class="btns" style="margin-top:24px"><a class="btn solid" href="{{P}}projects/slam-robot.html">Case study {ARROW}</a><a class="btn" href="{L['github']}/Hybrid-Robot-VSLAM-and-AprilTags">Code on GitHub {EXT}</a></div></div>
 <img class="reveal" data-d="100" src="{{P}}assets/img/thesis-defense.jpg" alt="Thesis defense at Iran University of Science and Technology" style="border-radius:20px;width:100%">
</div></section>

<section class="sec white" id="papers"><div class="w">
 <div class="head reveal"><div><p class="sub">Publications</p><h2>Papers</h2></div></div>
 {PUBS}
</div></section>
'''
page('research.html','Research · Sanaz Motie','Research on SLAM and Bluetooth indoor positioning, and publications.',research,'research.html')

# ---------------- Projects ----------------
P = [
 ('projects/tetris-robot.html','tetris-robot.jpg','Dec 2026 · Politecnico di Milano','Vision-guided Tetris robot','A robot arm finds six figures with a camera and puts each one in its matching seat, with a 0.34 mm calibration error.','robotics','tetris-robot.mp4'),
 ('projects/galaxy-classification.html','galaxy-cover.jpg','Dec 2026 · Politecnico di Milano','Galaxy morphology classification with deep learning','Team Kaggle challenge for the AN2DL course: noisy-student ConvNeXt and CAFormer ensemble, weighted F1 0.881.','ml',None),
 ('projects/robot-arm.html','robot-arm.jpg','Nov 2026 · Mosaico hackathon','Voice-controlled robot arm with imitation learning','SO-101 arm trained with LeRobot ACT, with a voice agent that checks its own work.','robotics ml','robot-arm.mp4'),
 ('projects/field-robotics.html','berlin-bootcamp.jpg','Oct 2026 · TU Berlin and ATB','Field robotics on an agricultural robot','Path planning, path following and obstacle avoidance with ROS 2 on a real robot.','robotics',None),
 ('projects/slam-robot.html','thesis-defense.jpg','Sep 2024 · B.Sc. thesis','Two-wheeled robot with camera-based SLAM','ESP32 robot with vision SLAM, AprilTags and PD control.','robotics embedded',None),
 ('projects/rescue-maze.html','maze-robot-poster.jpg','2017 – 2018 · RoboCup','Autonomous maze-solving rescue robot','1st place at RoboCup Asia-Pacific 2018 in the Rescue Maze League.','robotics embedded','maze-robot.mp4'),
 (None,'humanoid-g1.jpg','Nov 2026 · Politecnico di Milano','Balance of a Unitree G1 humanoid in MuJoCo','ZMP, support polygons, the linear inverted pendulum and stability margins, in Python and MuJoCo.','robotics control',None),
 (L['github']+'/DC-Motor-Speed-Control-for-Tramway-Traction','tram-drive.jpg','Jul 2026 · Politecnico di Milano','DC motor speed control for tramway traction','PI controllers for armature current, excitation current and speed of a separately excited DC drive in Simulink.','control',None),
 (L['github']+'/Machine-Learning-for-Indoor-Localization-Using-WiFi-Signals',None,'Spring 2024','Indoor localization with ML on WiFi signals','Fingerprint positioning comparing SVM, decision tree, KNN and random forest.','ml',None),
 (L['github']+'/Accident-Alert-and-GPS-Tracker-with-SIM800L',None,'Winter 2024','Accident alert system with live GPS tracking','ESP32 with MPU6050 and SIM800L sending crash alerts to ThingsBoard.','embedded',None),
 (L['github']+'/Industrial-Control-System-Project',None,'Fall 2023','Industrial controller with PID and Smith predictor','Process model, PID tuning and dead-time compensation in MATLAB/Simulink.','control',None),
 (None,None,'Winter 2023','DC motor control with SLDRT and Arduino','Closed-loop speed control of a real motor from Simulink Desktop Real-Time.','control embedded',None),
 (L['github']+'/Self-Balancing-Robot',None,'Spring 2023','Self-balancing robot with PID control','MPU6050 and PID keep a two-wheeled robot upright, on its own Altium PCB.','control robotics embedded',None),
 (None,None,'Spring 2023','Signal generator with selectable waveforms','Function generator on an STM32.','embedded',None),
 (L['github']+'/Modern-Control-Paper-Simulation',None,'Advanced control','Modern control paper simulation','Reproduced a research paper on advanced control in MATLAB.','control',None),
 (L['github']+'/MATLAB-Project-Image-Encryption-and-Decryption',None,'Image processing','Image encryption and decryption','Image processing and encryption techniques in MATLAB.','ml',None),
 (L['github']+'/Markov-Chain-Probability-Calculation-and-Stationary-Distribution',None,'Probability','Markov chain probabilities','State probabilities after n steps and the stationary distribution, in Python.','ml',None),
]
NAMES = {'robotics':'Robotics','control':'Control','embedded':'Embedded','ml':'Machine learning'}
def pcard(x, i):
    href, img, meta, t, d, cat, vid = x
    if href and href.startswith('projects/'): href = '{P}' + href; more = 'Read the case study'
    elif href: more = 'Code on GitHub'
    else: more = ''
    if not img and not vid:
        n = ['#4a3fd6','#2c2490','#3b3fb8','#232565'][i % 4]
        cov = f'<div class="media" style="display:grid;place-items:center;background:radial-gradient(circle at 30% 20%,#7b6cff,{n})"><span style="font:700 15px/1.2 var(--h);color:rgba(255,255,255,.92);padding:0 20px;text-align:center">{NAMES[cat.split()[0]]}</span></div>'
        return card(href, None, meta, t, d, more, cat, d=i % 3 * 60).replace('<div class="body">', cov + '<div class="body">', 1)
    return card(href, img, meta, t, d, more, cat, video=vid, d=i % 3 * 60)
cats = [('all','All'),('robotics','Robotics'),('control','Control'),('embedded','Embedded'),('ml','Machine learning')]
projects = f'''
<section class="hero"><div class="w split">
 <div><div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><span>Projects</span></div>
  <h1>Things I've designed, built and tested.</h1>
  <p class="lead">Seventeen projects across robotics, control, embedded systems and machine learning. The first six have full case studies, and the code is on GitHub where it's public.</p></div>
 <div class="stage"><canvas id="zmp" role="img" aria-label="Animation: a humanoid's footsteps seen from above, with the centre of mass swaying and the zero moment point staying inside the support polygon"></canvas>
  <div class="cap"><span><b style="background:#ff9b7a"></b>Centre of mass</span><span><b style="background:#fff"></b>ZMP</span><span><b style="background:#a9a2ff"></b>Support polygon</span></div></div>
</div></section>
<section class="sec"><div class="w">
 <div class="filters" role="group" aria-label="Filter projects" style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:32px">{''.join(f'<button data-f="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in cats)}</div>
 <div class="grid">{''.join(pcard(x,i) for i,x in enumerate(P))}</div>
</div></section>
'''
page('projects.html','Projects · Sanaz Motie','Robotics, control, embedded and machine learning projects by Sanaz Motie.',projects,'projects.html')

# ---------------- Case studies ----------------
def case(fname, crumb, title, lead, facts, body, nxt):
    fx = ''.join(f'<div><span style="display:block;font:600 13px/1.3 var(--h);color:var(--mute-d)">{E(a)}</span><b style="font:700 16px/1.35 var(--h)">{b}</b></div>' for a,b in facts)
    doc = f'''
<section class="hero"><div class="w">
 <div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><a href="{{P}}projects.html">Projects</a><span>/</span><span>{E(crumb)}</span></div>
 <h1 style="max-width:14em">{E(title)}</h1>
 <p class="lead">{lead}</p>
 <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:20px;margin-top:40px;padding-top:28px;border-top:1px solid var(--line-d)">{fx}</div>
</div></section>
{body}
<section class="sec white"><div class="w" style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap"><a class="btn" href="{{P}}projects.html">All projects</a><a class="btn solid" href="{{P}}{nxt[0]}">Next: {E(nxt[1])} {ARROW}</a></div></section>'''
    page(fname, f'{title} · Sanaz Motie', lead, doc, 'projects.html')

def why(sub, h, paras, tags='', btn=''):
    return f'''<section class="sec white"><div class="w split" style="align-items:start">
 <div class="reveal"><p class="sub">{sub}</p><h2>{h}</h2></div>
 <div class="reveal" data-d="100" style="font-size:18px">{''.join(f"<p>{p}</p>" for p in paras)}{''.join(f'<span class="tag">{t}</span>' for t in tags.split(',') if t)}{btn}</div></div></section>'''

def steps(sub, h, items, two=True):
    return f'''<section class="sec"><div class="w"><div class="head reveal"><div><p class="sub">{sub}</p><h2>{h}</h2></div></div>
<div class="grid{' two' if two else ''}">{''.join(f'<div class="card reveal" data-d="{i%2*70}"><div class="body"><span class="meta">{a}</span><h3>{b}</h3><p>{c}</p></div></div>' for i,(a,b,c) in enumerate(items))}</div></div></section>'''

def video(src, poster, h, sub):
    return f'''<section class="sec dark"><div class="w"><div class="head reveal"><div><p class="sub">{sub}</p><h2>{h}</h2></div></div>
<div class="stage reveal"><video src="{{P}}assets/video/{src}" poster="{{P}}assets/img/{poster}" controls muted playsinline preload="metadata" style="width:100%"></video></div></div></section>'''

case('projects/robot-arm.html','Robot arm','Teaching a robot arm by showing it, not programming it',
 'At the Mosaico Physical AI hackathon in Milan, with Ana Vuksanović and Gabriele Boscarini, we trained an SO-101 arm with imitation learning to pack a figurine into a box and stack a cube tower, then gave it a voice.',
 [('Event','Mosaico Physical AI hackathon, Milan'),('When','November 2026'),('Stack','LeRobot ACT, Python, ElevenLabs'),('Code',f'<a href="{L["github"]}/voice-robot-arm-imitation-learning" style="color:#fff">GitHub</a>')],
 video('robot-arm.mp4','robot-arm.jpg','The arm at work','Demo') +
 why('What we built','Imitation learning plus a voice agent',['We recorded human demonstrations and trained a LeRobot ACT policy on the SO-101 arm. An ElevenLabs voice agent takes spoken commands, runs the right policy, and uses a camera to check whether the task actually succeeded.'],'Python,LeRobot ACT,Imitation learning,ElevenLabs,SO-101') +
 steps('What I learned','Three lessons from one weekend',[('Lesson 1','Data quality beats everything','Still frames at the start of our demonstrations taught the robot to freeze. Cleaning them fixed it.'),('Lesson 2','Teach recovery, not just success','Demonstrations that start from a mistake taught the robot to fix its own missed grasps.'),('Lesson 3','Shared data helps, but check it first','We merged another team’s data through Mosaico, after matching cameras and calibration.'),('Result','A robot you can talk to','The arm takes commands by voice and confirms with its camera that the job is done.')]),
 ('projects/field-robotics.html','Field robotics'))

case('projects/field-robotics.html','Field robotics','Field robotics on a real agricultural robot',
 'At the ENHANCE Field Robotics Bootcamp at Technische Universität Berlin, our team made an agricultural robot plan paths, follow them and avoid obstacles with ROS 2.',
 [('Where','TU Berlin and ATB'),('When','October 2026'),('Stack','ROS 2, LiDAR, costmaps'),('Thanks to','Prof. Cornelia Weltzien, Tjark Schütte')],
 why('The challenge','Simulation is easy. Real robots are not.',['We worked with robot localization and TF transformations, ROS 2 action servers, linear and angular velocity control, LiDAR data and costmaps. Problems that seem straightforward in simulation became much harder on a real robot in a real field, which is exactly what made it worth doing.'],'ROS 2,LiDAR,Path planning,Costmaps,TF') +
 f'<section class="sec"><div class="w">{gal([("berlin-bootcamp.jpg","Our team with the agricultural robot at ATB","full")])}</div></section>' +
 steps('How it works','From map to motion',[('Localization','Where am I?','Robot localization and TF transforms keep the robot’s pose consistent across its sensors.'),('Planning','Where should I go?','A path planner finds a route through the costmap built from LiDAR data.'),('Following','How do I get there?','Linear and angular velocity control keep the robot on the path, driven through ROS 2 action servers.'),('Safety','What if something is in the way?','Obstacles detected by the LiDAR update the costmap and the robot replans around them.')]),
 ('projects/slam-robot.html','Camera-based SLAM robot'))

case('projects/slam-robot.html','SLAM robot','A two-wheeled robot that maps the world with a camera',
 'My B.Sc. thesis at Iran University of Science and Technology, supervised by Dr. Saeed Ebadollahi: an ESP32 robot that builds a map of an unknown environment in real time with vision-based SLAM, and finds AprilTags along the way.',
 [('Where','Iran University of Science and Technology, Control and AI Lab'),('When','September 2024'),('Stack','C++, Python, OpenCV, ESP32'),('Code',f'<a href="{L["github"]}/Hybrid-Robot-VSLAM-and-AprilTags" style="color:#fff">GitHub</a>')],
 why('The idea','Map, localize and move precisely, on a small budget',['A low-cost two-wheeled robot with a camera explores an unknown space. Vision-based SLAM builds the map and keeps track of the robot within it, AprilTags give reliable landmarks, and a PD controller drives the wheels for precise motion and positioning. A web interface lets you drive and monitor it remotely.'],'C++,Python,OpenCV,SLAM,AprilTags,ESP32,PD control') +
 f'<section class="sec"><div class="w">{gal([("thesis-defense.jpg","Presenting the thesis at Iran University of Science and Technology","full")])}</div></section>',
 ('projects/rescue-maze.html','Rescue maze robot'))

case('projects/rescue-maze.html','Rescue maze robot','An autonomous rescue robot that won RoboCup Asia-Pacific',
 'In a team of two, we designed and built a robot that explores a maze, detects heat and visual victims, drops rescue kits, and returns to the start by the shortest path.',
 [('League','RoboCup Rescue Maze'),('When','2017 – 2018'),('Result','1st place, RoboCup Asia-Pacific 2018'),('Paper','<a href="{P}assets/files/rescue-maze-tdp.pdf" style="color:#fff">Team description (PDF)</a>')],
 video('maze-robot.mp4','maze-robot-poster.jpg','Exploring, rescuing, returning home','Demo') +
 why('The robot','Hardware, software and mechanics, all our own',['We designed the electronics in Altium, the mechanics in SolidWorks, and wrote the software in C and C#. An OpenMV camera reads the visual victims (letters on the walls) and heat sensors find the heated ones. The robot keeps a map of visited squares so that, once it has explored, it can return to the start by the shortest path.'],'C,C#,MPLAB,Altium,SolidWorks,OpenMV') +
 steps('Results','Five awards in one year',[('Dec 2018','1st place','RoboCup Asia-Pacific 2018, Rescue Maze League'),('Dec 2018','Best team technical challenge','RoboCup Asia-Pacific 2018'),('Dec 2018','Best hardware solution','RoboCup Asia-Pacific 2018'),('Apr 2018','2nd place and best presentation','RoboCup Iran Open 2018, Rescue Maze League')]),
 ('projects/tetris-robot.html','Vision-guided Tetris robot'))


case('projects/galaxy-classification.html','Galaxy classification','Classifying galaxies with deep learning',
 'A team project for Artificial Neural Networks and Deep Learning at Politecnico di Milano, built for the course’s Kaggle challenge: sort 256×256 galaxy images into 10 morphological classes, scored with weighted F1.',
 [('Course','Artificial Neural Networks and Deep Learning, 2026–27'),('Result','Weighted F1 0.881 on the Kaggle leaderboard'),('Stack','PyTorch, timm, scikit-learn'),('Code',f'<a href="{L["galaxy"]}" style="color:#fff">GitHub</a>')],
 why('Why it was hard','The test images did not look like the training images',['The 10 classes range from smooth and spiral to barred, edge-on, merging and disturbed galaxies, with pasta names such as Fusilli stretti, Riccioli and Spaghetti. On top of that, the data fought back in three ways.'],'PyTorch,timm,ConvNeXt,CAFormer,Noisy Student,Pseudo-labelling,TTA') +
 f"""<section class="sec"><div class="w"><div class="grid">{''.join(f'<div class="card reveal" data-d="{i*70}"><div class="body"><span class="meta">{a}</span><h3>{b}</h3><p>{c}</p></div></div>' for i,(a,b,c) in enumerate([('Challenge 1','Distribution shift','Many test images are blurred or downscaled, darker, or carry colour casts, coloured bars, patches and blanked regions.'),('Challenge 2','Noisy data','Unrelated images, near-duplicates, and corrupted copies whose labels are systematically swapped between similar classes.'),('Challenge 3','Few labels','About 4,000 labelled training images against almost 15,000 unlabelled test images, with imbalanced classes.')]))}</div></div></section>""" +
 f"""<section class="sec white"><div class="w"><div class="head reveal"><div><p class="sub">How we got to the final model</p><h2>Eight steps from raw data to the final ensemble</h2></div></div>
<div class="grid two">{''.join(f'<div class="card reveal" data-d="{i%2*70}"><div class="body"><span class="meta">Step {i+1}</span><h3>{a}</h3><p>{b}</p></div></div>' for i,(a,b) in enumerate([
 ('Audit and clean the data','Found off-task images by retrieval on pretrained features, near-duplicates by perceptual hashing, and corrected the systematically swapped labels instead of deleting the images.'),
 ('Build a validation we can trust','Grouped, stratified 5-fold cross-validation keeps near-duplicates in the same fold, scored on a clean subset. Gains smaller than run-to-run noise do not count.'),
 ('Measure the shift and simulate it','Compared sharpness, noise, colour and stripe statistics between train and test, confirmed the gap with adversarial validation, and turned each distortion into a training augmentation.'),
 ('Transfer learning','Fine-tuned ImageNet backbones from timm, from EfficientNet-B0 to ConvNeXt, CAFormer and SwinV2, with AdamW, cosine decay, label smoothing, EMA, MixUp/CutMix and drop path.'),
 ('Pseudo-labelling','A teacher model labels the unlabelled test images and a student trains on both, with class-proportional selection so rare classes are not left out.'),
 ('Noisy Student with soft labels','Every test image keeps the teacher’s full probability vector as a soft target. The student trains under strong noise, and the best student teaches the next round.'),
 ('Test-time augmentation','Each test image is predicted in several views (flips, rotations, a zoom) and the probabilities averaged. The views were chosen on out-of-fold predictions, not the leaderboard.'),
 ('Ensemble by diversity','A CAFormer was weaker alone than ConvNeXt but made different mistakes, so the final model averages a ConvNeXt-Base and a CAFormer-S36 noisy student.')]))}</div></div></section>""" +
 f"""<section class="sec dark"><div class="w"><div class="head reveal"><div><p class="sub">Results</p><h2>Weighted F1 of 0.881 on the leaderboard</h2><p class="lead">Most classes reach an F1 of 0.9 or more. The hardest is Spaghetti, the disturbed galaxies (F1 0.62), which look like loose spirals or smooth galaxies. Tight and loose spirals are also confused with each other.</p></div></div>
<div class="grid">{''.join(f'<div class="card reveal" data-d="{i*70}"><div class="body"><h3 style="font-size:clamp(30px,3.4vw,40px);font-weight:800">{a}</h3><p>{b}</p></div></div>' for i,(a,b) in enumerate([('0.881','Weighted F1 on the Kaggle public leaderboard'),('0.884 ± 0.007','5-fold out-of-fold weighted F1 on the clean training subset'),('10 classes','From 256×256 RGB images, with about 4,000 labels and 15,000 unlabelled test images')]))}</div></div></section>""",
 ('projects/robot-arm.html','Voice-controlled robot arm'))

def shot(img, alt, sub, h, paras, cls='white', flip=False):
    t = f'<div class="reveal"><p class="sub">{sub}</p><h2>{h}</h2><div style="font-size:18px;margin-top:16px">{"".join(f"<p>{p}</p>" for p in paras)}</div></div>'
    i = f'<img class="reveal" data-d="100" src="{{P}}assets/img/{img}" alt="{E(alt)}" loading="lazy" style="border-radius:20px;width:100%;max-height:620px;object-fit:contain;object-position:50% 0">'
    return f'<section class="sec {cls}"><div class="w split" style="align-items:center">{i + t if flip else t + i}</div></section>'

case('projects/tetris-robot.html','Tetris robot','A robot arm that solves a Tetris-like puzzle by sight',
 'A team project for the Robotics Laboratory course at Politecnico di Milano. Six figures lie anywhere on a board. A camera finds them, and the robot puts each one in the seat with the same shape and colour.',
 [('Course','Robotics Laboratory, 2026–27'),('When','December 2026'),('Hardware','Estun robot arm, HIKRobot machine vision system'),('Result','6 of 6 figures placed in 153.9 s'),('Accuracy','0.34 mm calibration error (rms)')],
 video('tetris-robot.mp4','tetris-robot.jpg','Pick, check, place, check again','Demo') +
 why('The challenge','About 1 mm of clearance on each side',['There are two squares, two triangles and two circles, one red and one green of each. The seats are only about 1 mm larger than the figures on each side, so a square fits only if its rotation error is below about 2.1°, and a triangle below about 1.8°.','The Estun robot arm does not know where anything is before it starts. Position and angle both have to come from one photo, taken by a HIKRobot machine vision system above the cell.'],'Computer vision,Camera calibration,Pick and place,Task planning,Estun,HIKRobot') +
 steps('How it works','One cycle for every figure',[('Step 1','Scene photo','The robot asks the PC which figure to pick. The PC takes a photo and answers with the seat number, X, Y and rotation.'),('Step 2','Pick and grip check','The robot picks the figure and shows it to the camera, so the PC can confirm it is in the gripper.'),('Step 3','Place and seated check','The robot turns the figure to match its seat and places it. A new photo confirms that it really is in place.'),('Step 4','Recover from mistakes','If a check fails, the robot tries again, at most twice per figure. Then it moves on, so one difficult figure never stops the run.')]) +
 shot('tetris-vision.jpg','Camera photo with the outline, centre and angle of each figure and the outlines of the six empty seats','Vision','Colour, shape, position and angle from one photo',['The PC separates red from green and reads the shape from the outline. It fits a circle to the white top of each figure to find its centre, and looks for the single angle that fits all the sides together.','On figures that did not move between photos, the largest change in position fell from 1.05 mm to 0.15 mm, and the largest change in angle from 10.4° to 0.15°.']) +
 shot('tetris-calibration.jpg','Automatic calibration photo: the red circle on a known point of the board with its centre marked','Calibration','The robot calibrates itself to 0.34 mm',['Calibration turns a point in the photo into X and Y for the robot. The robot does it on its own: it places a circle on nine known points of the board, and the PC measures its centre in each photo. Every point is measured twice, with the gripper turned by 180°, so the gripping error cancels out.','The typical error is 0.34 mm (rms), and the largest error on a point left out of the calculation is 0.67 mm.'],cls='',flip=True) +
 shot('tetris-plan.jpg','Time plan drawn on the camera photo: the chosen figure and its path in green, the other figures with their estimated times in yellow','Timed challenge','The fastest path, at the same robot speed',['The robot places as many figures as it can before a time limit, normally 120 s. We wanted to save time by finding the fastest path, without changing the speed of the robot. Before each move, the PC estimates the cycle time of every figure on the board and picks the one the robot can bring to its seat soonest.','We also removed one photo from every cycle by using the seated check as the next scene photo. The average time per figure went from about 28 s to about 25 s, with the same movements and the same speed. A cycle starts only if it can finish at least 5 s before the limit, so the robot never stops with a figure in the gripper.']) +
 f"""<section class="sec dark"><div class="w"><div class="head reveal"><div><p class="sub">Results</p><h2>All six figures in 153.9 seconds</h2><p class="lead">One complete run at 30% robot speed, with every check positive. Each photo was taken after a figure was placed.</p></div></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:16px">{''.join(f'<figure class="reveal" data-d="{i*50}" style="margin:0"><img src="{{P}}assets/img/tetris-run-{i+1}.jpg" alt="The board and the seats after placing the {a.lower()}" loading="lazy" style="width:100%;border-radius:14px;display:block"><figcaption style="margin-top:10px;font:600 14px/1.4 var(--h)">{a}<br><span style="color:var(--mute-d)">{b} s</span></figcaption></figure>' for i,(a,b) in enumerate([('Green circle','28.9'),('Red circle','54.2'),('Green square','79.9'),('Red square','104.7'),('Green triangle','129.4'),('Red triangle','153.9')]))}</div></div></section>""",
 ('projects/galaxy-classification.html','Galaxy classification'))

# ---------------- Experience ----------------
experience = f'''
<section class="hero"><div class="w">
 <div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><span>Experience</span></div>
 <h1 style="max-width:12em">Teams, labs and classrooms.</h1>
 <p class="lead">A student racing team in Milan, a research lab in Tehran, a power plant internship, and years of teaching.</p>
</div></section>
<section class="sec white"><div class="w">
 <div class="head reveal"><div><p class="sub">Work and research</p><h2>Experience</h2></div></div>
 {rows([('Sep 2025 – now','Electronics and Control Department, Team Green Mecc',f'<a href="{L["polimi"]}">Politecnico di Milano</a> · Shell Eco-marathon, battery-electric Urban Concept car','Real-time control and C++ for the team’s energy-efficient vehicle. Team result at Shell Eco-marathon Europe 2026: 3rd overall in Urban Concept Battery Electric and 2nd for the Off-Track Innovation Award. The only Europe-Africa team qualified for the 2027 world final in Qatar.'),
 ('Feb 2023 – Jul 2025','Research assistant, Control and Artificial Intelligence Lab',f'<a href="{L["iust"]}">Iran University of Science and Technology</a> · Dr. Saeed Ebadollahi','SLAM and computer vision with OpenCV for real-time robotics, Bluetooth Low Energy for indoor localization, and a co-authored survey on BLE indoor positioning. <a href="{{P}}research.html">Read more</a>'),
 ('Summer 2023','Intern, Shirvan Combined Cycle Power Plant','Power plant and energy systems','Won the best video presentation of the summer internship at Iran University of Science and Technology.')])}
</div></section>
<section class="sec"><div class="w">
 <div class="head reveal"><div><p class="sub">Teaching</p><h2>Teaching at university and beyond</h2><p class="lead">At Iran University of Science and Technology and outside it.</p></div></div>
 {TEACH}
</div></section>
'''
page('experience.html','Experience · Sanaz Motie','Work, research and teaching experience of Sanaz Motie.',experience,'experience.html')

# ---------------- Competitions ----------------
comp = f'''
<section class="hero"><div class="w">
 <div class="crumbs"><a href="{{P}}index.html">Home</a><span>/</span><span>Competitions</span></div>
 <h1 style="max-width:13em">From competitor to co-chair.</h1>
 <p class="lead">I won my first robotics awards in 2018 with a rescue maze robot. Since 2021 I've been on the organising side: writing rules, designing scenarios and judging teams for RoboCup and FIRA.</p>
</div></section>
<section class="sec white"><div class="w">
 <div class="head reveal"><div><p class="sub">As a competitor</p><h2>Awards</h2></div><a class="btn" href="{{P}}projects/rescue-maze.html">The rescue maze robot {ARROW}</a></div>
 {AWARDS_HTML}
</div></section>
<section class="sec"><div class="w">
 <div class="head reveal"><div><p class="sub">As an organiser and judge</p><h2>Committees</h2><p class="lead">Click a photo to enlarge it.</p></div></div>
 {COMM_HTML}
</div></section>
'''
page('competitions.html','Competitions · Sanaz Motie','Robotics awards and competition committees of Sanaz Motie: RoboCup and FIRA.',comp,'competitions.html')
print('built')
