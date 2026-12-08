from pathlib import Path
from html import escape
p=Path('.')
services=[('artificial-intelligence','Artificial Intelligence Solutions','Bring intelligence into the decisions and processes that matter.','Decision support, knowledge discovery and intelligent workflows.'),('generative-ai','Generative AI','Turn information into useful new possibilities.','Content assistance, knowledge retrieval and creative exploration.'),('machine-learning','Machine Learning & Deep Learning','Find patterns that make complex data more useful.','Classification, forecasting and anomaly detection.'),('ai-agents','AI Agents & Intelligent Assistants','Coordinate tasks with purposeful digital assistance.','Research assistance, guided support and workflow coordination.'),('automation','Intelligent Process Automation','Give repetitive work a more thoughtful flow.','Document processing, routing and operational workflows.'),('nlp','Natural Language Processing','Make human language more accessible to systems.','Search, summarization and language classification.'),('computer-vision','Computer Vision','Help systems interpret visual information.','Inspection, image organization and visual analysis.'),('data-intelligence','Predictive Analytics & Data Intelligence','Bring a clearer perspective to future decisions.','Illustrative forecasting, trends and decision support.'),('custom-development','Custom AI Application Development','Build focused applications around real needs.','Internal tools, intelligent interfaces and tailored experiences.'),('consulting','AI Consulting & Digital Transformation','Translate ambition into an actionable roadmap.','Opportunity discovery, prioritization and implementation planning.'),('integration','Enterprise AI Integration','Connect intelligent capabilities to existing systems.','Data exchange, application integration and workflow orchestration.'),('responsible-ai','Responsible AI & Governance','Build thoughtful oversight into the technology.','Human review, risk assessment and governance practices.')]
nav=[('index.html','Home'),('about.html','About Us'),('services.html','Services'),('contact.html','Contact Us')]
def shell(title,desc,body,active):
 links=''.join(f'<a href="{u}" '+('aria-current="page"' if active==u else '')+f'>{n}</a>' for u,n in nav)
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | Adroit AI</title><meta name="description" content="{desc}"><meta property="og:title" content="{title} | Adroit AI"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><link rel="icon" href="assets/images/mark.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700;800&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/css/variables.css"><link rel="stylesheet" href="assets/css/site.css"><script defer src="assets/js/main.js"></script><link rel="stylesheet" href="assets/css/editorial.css"><noscript><style>@media(max-width:900px){{.header{{height:auto;display:block;padding-top:20px;padding-bottom:20px}}.header nav{{display:flex;position:static;padding:20px 0 0}}.menu-toggle{{display:none}}}}</style></noscript></head><body><a class="skip" href="#main">Skip to content</a><header class="header"><a class="brand" href="index.html" aria-label="Adroit AI home"><img src="assets/images/mark.svg" alt="" width="34" height="34"><span>adroit<span class="brand-ai">ai</span><small>INTELLIGENCE, APPLIED.</small></span></a><button class="menu-toggle" aria-expanded="false" aria-controls="navigation">Menu <span>☰</span></button><nav id="navigation" aria-label="Main navigation">{links}<a class="nav-cta" href="contact.html">Let’s Talk AI <span>↗</span></a></nav></header><main id="main">{body}</main><footer><div class="footer-top wrap"><div><a class="brand footer-brand" href="index.html"><img src="assets/images/mark.svg" alt="" width="38" height="38"><span>adroit<span class="brand-ai">ai</span></span></a><p>Intelligence with intention.<br>Possibility in motion.</p></div><div><span class="eyebrow">EXPLORE</span>{links}</div><div><span class="eyebrow">FIND US</span><p>8 The Green #27586<br>Dover, DE 19901<br>United States</p><a href="https://maps.google.com/?q=8+The+Green+%2327586+Dover+DE+19901" target="_blank" rel="noopener">View on map ↗</a></div></div><div class="footer-bottom wrap"><span>© 2026 Adroit AI LLC</span><span>Made for what’s next.</span><a href="#top">Back to top ↑</a></div></footer></body></html>'''
def cta(): return '''<section class="cta-section"><div class="wrap cta-inner"><div><span class="eyebrow light">THE NEXT CHAPTER</span><h2>The future is intelligent.<br><em>Let’s build it together.</em></h2></div><a class="button button-light" href="contact.html">Start a conversation <span>↗</span></a></div></section>'''
intro='''<section class="section intro wrap"><div class="section-label"><span class="eyebrow">01 / OUR PERSPECTIVE</span><span class="fine">THE HUMAN SIDE OF AI</span></div><div class="intro-grid"><h2>Intelligence<br>with <em>purpose.</em></h2><div><p class="lead">The most meaningful technology starts with a better question.</p><p>We explore the intersection of artificial intelligence, automation and human ambition—helping organizations imagine practical ways to turn complexity into opportunity.</p><a class="text-link" href="about.html">Get to know us <span>↗</span></a></div></div></section>'''
sol=''.join(f'<a href="services.html#{id}"><span>{i:02}</span>{name}<b>↗</b></a>' for i,(id,name,_,_) in enumerate([services[x] for x in [1,3,2,4,6,7]],1))
home=f'''<section class="hero" id="top"><div class="hero-art" aria-hidden="true"></div><div class="hero-shade"></div><div class="hero-content wrap"><div class="hero-copy"><span class="eyebrow light"><span class="spark">✳</span> A MORE INTELLIGENT TOMORROW</span><h1>Intelligence.<br><em>Beyond</em> ordinary<span class="period">.</span></h1><p>Explore how artificial intelligence, automation and data-driven technology can turn complex business challenges into intelligent possibilities.</p><div class="actions"><a class="button" href="services.html">Explore our solutions <span>↗</span></a><a class="hero-link" href="contact.html">Discuss your project <span>↗</span></a></div></div><div class="hero-bottom"><span>SCROLL TO EXPLORE <span>↓</span></span><span>INTELLIGENCE IN LIVING COLOR</span></div></div></section><div class="ribbon" aria-label="Our capabilities"><div>ARTIFICIAL INTELLIGENCE <i>✳</i> GENERATIVE AI <i>✳</i> AI AGENTS <i>✳</i> INTELLIGENT AUTOMATION <i>✳</i> DATA INTELLIGENCE</div></div>{intro}<section class="section solutions"><div class="wrap"><div class="section-label"><span class="eyebrow">02 / WHAT WE DO</span><span class="fine">POSSIBILITY, MADE PRACTICAL</span></div><div class="solutions-heading"><h2>Built for the<br><em>world ahead.</em></h2><p>From the first idea to the systems that bring it to life, explore intelligent capabilities designed around real business needs.</p></div><div class="solutions-grid"><div class="visual-panel"><div class="orbital"><span></span><span></span><span></span><div class="orb-core"></div></div><div class="visual-caption"><span>THE INTELLIGENCE<br>ECOSYSTEM</span><span>01 — 06</span></div></div><div class="service-list">{sol}<a class="all-services" href="services.html">Explore all services <b>↗</b></a></div></div></div></section><section class="section journey wrap"><div class="section-label"><span class="eyebrow">03 / HOW WE THINK</span><span class="fine">FROM AMBITION TO ACTION</span></div><div class="journey-head"><h2>Progress is a<br><em>shared journey.</em></h2><p>Thoughtful transformation is built step by step. Our proposed approach keeps the business goal in view from the first conversation onward.</p></div><div class="steps">{''.join(f'<div><span>0{i}</span><h3>{n}</h3><p>{d}</p></div>' for i,(n,d) in enumerate([('Discover','Understand the challenge and its context.'),('Strategize','Define a focused direction together.'),('Develop','Shape and build the right solution.'),('Integrate','Connect intelligence to the way work happens.'),('Evolve','Learn, refine and improve over time.')],1))}</div></section><section class="industries section"><div class="wrap industries-grid"><div><span class="eyebrow light">04 / IMAGINE THE IMPACT</span><h2>Better questions.<br><em>Broader horizons.</em></h2><p>Intelligence can open new possibilities across industries. These are examples of where thoughtful applications could make a difference.</p><a class="text-link light-link" href="services.html">Discover the possibilities ↗</a></div><div class="industry-list"><div><span>01</span><h3>Healthcare</h3><p>Support information discovery and administrative workflows.</p></div><div><span>02</span><h3>Financial services</h3><p>Explore patterns and support informed decisions.</p></div><div><span>03</span><h3>Retail & logistics</h3><p>Connect insights, experiences and operations.</p></div><div><span>04</span><h3>Manufacturing & education</h3><p>Imagine more responsive systems and learning experiences.</p></div></div></div></section>{cta()}'''
def photograph(name, alt):
    return f'<img class="campaign-photo" src="assets/images/{name}.webp" width="1440" height="960" alt="{alt}" fetchpriority="high">'

def feature(label, heading, summary, image, alt, action, href, theme):
    return f"""
    <section class="feature {theme}" id="top">
      <div class="wrap feature-grid">
        <div class="feature-copy">
          <span class="kicker">{label}</span>
          <h1>{heading}</h1><p>{summary}</p>
          <a class="feature-link" href="{href}">{action} <span aria-hidden="true">↗</span></a>
        </div>
        {photograph(image, alt)}
      </div>
    </section>"""

map_url = "https://maps.google.com/?q=8+The+Green+%2327586+Dover+DE+19901"
address = "<address>8 The Green #27586<br>Dover, DE 19901<br>United States</address>"
values = [
    ("Innovation", "Test a new idea against a real problem before scaling it."),
    ("Integrity", "Be clear about what a system can do and where it needs oversight."),
    ("Intelligent thinking", "Ask which evidence would change the decision."),
    ("Responsibility", "Consider who a decision affects and how they can challenge it."),
    ("Collaboration", "Design with the people who will use and maintain the system."),
    ("Continuous evolution", "Use feedback from everyday work to guide improvements."),
]
value_rows = "".join(f"<li><h3>{title}</h3><p>{detail}</p></li>" for title, detail in values)
about = feature("About Adroit AI", "Driven by curiosity.<br><em>Defined by intelligence.</em>",
    "Based in Dover, Delaware, Adroit AI LLC explores how artificial intelligence can support the people making decisions and doing the work.",
    "human-perspective", "Concept portrait of a designer facing a ceramic humanoid robot across a glass panel.",
    "Our perspective", "#perspective", "feature-blush")
about += f"""
<section class="spread wrap" id="perspective">
  <div><span class="kicker">Our perspective</span><h2>Intelligence with<br><em>a purpose.</em></h2></div>
  <div class="editorial-rows">
    <article><h3>Our mission</h3><p>Turn complex AI capabilities into tools that help people solve specific problems in their work.</p></article>
    <article><h3>Our vision</h3><p>Make intelligent systems easier to understand, evaluate and use with confidence.</p></article>
  </div>
</section>
<section class="tinted"><div class="wrap spread">
  <div><span class="kicker">Our values</span><h2>What guides<br><em>our work.</em></h2></div>
  <ul class="principles">{value_rows}</ul>
</div></section>
<section class="wrap spread"><div><span class="kicker">Responsible AI</span><h2>People stay<br><em>in the loop.</em></h2></div>
  <div><p class="deck">Who reviews a recommendation? What happens when the system is uncertain?</p>
    <p>We start with questions like these to define human review, privacy boundaries and ways to evaluate a solution over time.</p>
    <a class="text-link" href="services.html#responsible-ai">Explore AI governance ↗</a>
  </div>
</section>
<section class="location-band"><div class="wrap location-row"><h2>Our headquarters</h2>{address}<a class="feature-link" href="{map_url}">View Dover on the map ↗</a></div></section>
""" + cta()

groups = [
    ("Language & interaction", "Help people find information and act on it.", [1, 5, 3]),
    ("Learning & perception", "Turn observations into evidence for decisions.", [2, 6, 7]),
    ("Applications & automation", "Build intelligence into the tools teams use.", [0, 4, 8]),
    ("Strategy & governance", "Plan how systems fit, scale and stay accountable.", [9, 10, 11]),
]
servicespage = feature("Services", "Intelligent solutions<br>for a world <em>in motion.</em>",
    "Explore twelve capabilities spanning language, perception, automation and governance. Start with the challenge your team needs to solve.",
    "robot-optics", "Precision robotic fingers holding a translucent orchid prism.",
    "Browse capabilities", "#explore", "feature-dark")
servicespage += '<section class="wrap catalog" id="explore"><span class="kicker">Capabilities</span><h2>Explore our <em>services.</em></h2>'
for category, description, indexes in groups:
    servicespage += f'<section class="catalog-group"><div><h3>{category}</h3><p>{description}</p></div><div class="catalog-items">'
    for i in indexes:
        slug, name, detail, uses = services[i]
        servicespage += f"""
          <details id="{slug}"><summary>{escape(name)}<span aria-hidden="true"></span></summary>
          <div class="service-copy"><p>{detail}</p><p><strong>Potential applications</strong><br>{uses}</p>
          <a class="text-link" href="contact.html?service={slug}">Discuss this service ↗</a></div></details>"""
    servicespage += '</div></section>'
servicespage += '</section>' + cta()

options = ''.join(f'<option value="{slug}">{escape(name)}</option>' for slug, name, _, _ in services)
contact = f"""
<section class="wrap enquiry" id="top">
  <div class="enquiry-title"><span class="kicker">Contact us</span>
    <h1>Great intelligence begins<br>with a <em>conversation.</em></h1></div>
  <div class="enquiry-grid">
    <div class="enquiry-form"><h2>Project enquiry</h2><p>Tell us what your team is working on. Fields marked * are required.</p>
      <div class="notice" role="status">Message delivery is currently unavailable.</div>
      <form id="contact-form"><div class="form-grid">
        <label>First name *<input name="firstName" autocomplete="given-name" required></label>
        <label>Last name *<input name="lastName" autocomplete="family-name" required></label>
        <label>Email address *<input type="email" name="email" autocomplete="email" required></label>
        <label>Phone number<input type="tel" name="phone" autocomplete="tel"></label>
        <label>Company<input name="company" autocomplete="organization"></label>
        <label>Service of interest<select name="service"><option value="">Select a service</option>{options}</select></label>
        <label class="full">Project details *<textarea name="message" rows="4" required></textarea></label>
      </div><button class="button dark-button" type="submit" disabled>Send your message ↗</button>
      <p class="form-status" aria-live="polite"></p></form>
    </div>
    <aside class="enquiry-aside">
      {photograph("human-robot-handoff","A human hand passing a peach glass cube to a robotic palm.")}
      <div><span class="kicker">Our headquarters</span><h2>Dover, Delaware</h2>{address}
      <a class="feature-link" href="{map_url}">View on map ↗</a></div>
    </aside>
  </div>
</section>"""

for file,title,desc,body in [('index.html','Intelligence beyond ordinary','Explore intelligent possibilities with Adroit AI.',home),('about.html','About Us','Get to know the perspective and principles of Adroit AI.',about),('services.html','Services','Explore proposed AI, automation and data intelligence services.',servicespage),('contact.html','Contact Us','Start a conversation with Adroit AI.',contact)]: p.joinpath(file).write_text(shell(title,desc,body,file),encoding='utf-8')
p.joinpath('assets/images/mark.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><defs><linearGradient id="a" x2="1" y2="1"><stop stop-color="#8F2EFF"/><stop offset=".55" stop-color="#D946EF"/><stop offset="1" stop-color="#FF6B57"/></linearGradient></defs><path d="M3 31 16 5h7L10 31z" fill="url(#a)"/><path d="m18 31 8-16 11 16h-8l-3-5-3 5z" fill="#FFB38A"/></svg>''',encoding='utf-8')
