import streamlit as st

st.set_page_config(
    page_title="Dipshika | Developer Portfolio",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #f7f5fb; color: #25213a; }
.block-container { padding-top: 2.2rem; max-width: 1180px; }
.hero {
  background: linear-gradient(120deg,#211b3b 0%,#45336c 55%,#8064a8 100%);
  padding: 3.2rem 3rem; border-radius: 24px; color: white;
  box-shadow: 0 16px 40px rgba(42,30,73,.16);
}
.hero h1 { font-family: 'Playfair Display',serif; font-size: clamp(2.4rem,5vw,4.2rem); margin:0; color:white; }
.hero h3 { color:#e9dcff; font-weight:500; margin-top:.5rem; }
.hero p { color:#f3effa; max-width:760px; line-height:1.8; }
.pill { display:inline-block; padding:8px 14px; margin:5px 5px 0 0; border-radius:99px;
        background:#eee8fa; color:#49356d; font-size:.88rem; }
.section-title { font-family:'Playfair Display',serif; color:#30244c; margin-top:2.2rem; }
.project {
  background:white; border:1px solid #e9e3f2; border-radius:18px;
  padding:1.25rem 1.35rem; height:100%; box-shadow:0 6px 22px rgba(48,36,76,.045);
}
.project h3 { color:#45336c; margin-top:0; }
.muted { color:#6e687b; }
a { color:#684b98 !important; text-decoration:none; font-weight:600; }
div[data-testid="stMetric"] { background:white; padding:14px; border-radius:14px; border:1px solid #e9e3f2; }
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 💻 Dipshika")
    st.caption("Developer Portfolio")
    page = st.radio("Navigate", ["Home", "Projects", "Skills", "Experience", "Achievements", "Photography", "Contact"])
    st.divider()
    st.markdown("**Find me online**")
    st.markdown("[GitHub](https://github.com/dipshika0615-del)")
    st.markdown("[LinkedIn](https://www.linkedin.com/in/dipshika-p-974800340/)")

if page == "Home":
    st.markdown("""
    <div class="hero">
      <div style="letter-spacing:2px;text-transform:uppercase;font-size:.8rem;color:#d8c9f3">Hello, welcome to my portfolio</div>
      <h1>Hi, I'm Dipshika! 👋</h1>
      <h3>Aspiring AI/ML Engineer | Computer Science Engineering Student</h3>
      <p>I am a Computer Science Engineering student passionate about software development,
      artificial intelligence, and building technology-driven solutions to real-world problems.
      I enjoy exploring new technologies, developing innovative projects, and participating in
      hackathons that challenge me to think creatively and solve problems.</p>
      <div style="margin-top:1.2rem">
        <span class="pill">Artificial Intelligence</span><span class="pill">Software Development</span>
        <span class="pill">Python</span><span class="pill">Problem Solving</span>
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">A little about me</h2>', unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3)
    c1.metric("Focus", "AI / ML")
    c2.metric("Core language", "Python")
    c3.metric("Portfolio", "Projects & learning")
    st.write("📍 Chennai, India")
    st.markdown("### What I enjoy")
    st.write("Building practical applications, exploring data, learning AI concepts, collaborating in technical teams, and expressing creativity through photography.")

elif page == "Projects":
    st.markdown('<h2 class="section-title">Featured Projects 🚀</h2>', unsafe_allow_html=True)
    projects = [
        ("NAMBikkai Shield", "Digital Scam Detection Platform", "Python · Streamlit · NLP", "A digital safety concept designed to help identify suspicious messages, fraudulent links, and potential online threats."),
        ("Blink Brigade", "Real-Time Eye Blink Monitoring", "IR Sensors · BLE · Flutter", "A smart eye-monitoring system that tracks blink rate and eye-closure duration to identify unusual patterns."),
        ("EcoHabitra", "Gamified Sustainability Platform", "Flutter · Dart · Firebase", "A sustainability application that encourages eco-friendly habits through activity tracking, points, and rewards."),
        ("RecallOps", "Incident Management", "Software Development", "A project focused on incident tracking and structured information management."),
        ("Wind Resource Assessment", "Wind Data Analytics", "Python · Pandas · Jupyter · Windographer", "Analysis of NIWE Jafrabad meteorological data, including data quality checks, wind shear, turbulence intensity, and wind power density."),
    ]
    for i in range(0, len(projects), 2):
        cols = st.columns(2)
        for col, item in zip(cols, projects[i:i+2]):
            with col:
                st.markdown(f"""<div class="project"><h3>{item[0]}</h3><b>{item[1]}</b>
                <p class="muted">{item[2]}</p><p>{item[3]}</p></div>""", unsafe_allow_html=True)
        st.write("")

elif page == "Skills":
    st.markdown('<h2 class="section-title">Technical Skills ⚙️</h2>', unsafe_allow_html=True)
    groups = {
        "Programming Languages": ["Python", "Java", "C", "C++", "SQL"],
        "Web & Application Development": ["HTML", "CSS", "JavaScript", "Flutter"],
        "Frameworks & Backend": ["Node.js", "Express.js", "FastAPI", "Streamlit"],
        "Data Analysis & AI": ["Pandas", "NumPy", "Matplotlib", "Jupyter Notebook", "Machine Learning fundamentals"],
        "Databases & Cloud": ["Firebase", "Firestore"],
        "Developer Tools": ["Git", "GitHub", "Visual Studio Code", "Windographer"],
    }
    for heading, skills in groups.items():
        st.subheader(heading)
        st.markdown("".join(f'<span class="pill">{s}</span>' for s in skills), unsafe_allow_html=True)

elif page == "Experience":
    st.markdown('<h2 class="section-title">Internship Experience 💼</h2>', unsafe_allow_html=True)
    st.markdown("""<div class="project"><h3>National Institute of Wind Energy (NIWE)</h3>
    <b>Internship Trainee – Wind Resource Assessment & Data Analysis</b>
    <p class="muted">Renewable Energy · Wind Resource Assessment · Data Analytics</p>
    <ul>
      <li>Worked with wind resource measurement datasets for wind energy analysis.</li>
      <li>Performed data quality assessment, including missing-data analysis and physical-limit checks.</li>
      <li>Analysed wind-speed variations at different measurement heights.</li>
      <li>Calculated wind shear, turbulence intensity, and wind power density.</li>
      <li>Explored Weibull distribution and wind-speed frequency analysis.</li>
      <li>Generated statistical visualizations and analytical reports using Python and Pandas.</li>
    </ul></div>""", unsafe_allow_html=True)

elif page == "Achievements":
    st.markdown('<h2 class="section-title">Certifications & Achievements 🏆</h2>', unsafe_allow_html=True)
    st.subheader("Academic Achievements")
    st.markdown("- Subject topper in English, Computer Science, and Hindi – Kerala Board.\n- Scored 90% in Class 10 CBSE.")
    st.subheader("Certifications & Learning")
    st.markdown("- NPTEL – Joy of Computing using Python\n- NPTEL – Learning Analytics Tools\n- Add or update certification status as applicable.")
    st.subheader("Hackathons & Competitions")
    st.markdown("- Smart India Hackathon – EcoHabitra project.\n- Microsoft Hackathon – participation.\n- IEEE programming competitions and technical events.")

elif page == "Photography":
    st.markdown('<h2 class="section-title">Photography & Visual Storytelling 📸</h2>', unsafe_allow_html=True)
    st.write("Beyond technology and coding, photography is one of the ways I express my creativity. I enjoy capturing beautiful moments, exploring different perspectives, and finding stories in the little details around me.")
    cols = st.columns(4)
    for col, label, desc in zip(cols, ["🌿 Nature", "🌅 Landscapes", "🏙️ Travel & Street", "✨ Creative"], [
        "Capturing nature and its little details.", "Scenic views, skies, and sunsets.",
        "Places, cultures, and everyday moments.", "Experimenting with perspective, light, and composition."
    ]):
        with col:
            st.markdown(f'<div class="project"><h3>{label}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
    st.info("Add your own photographs to this section when you are ready to publish them.")

elif page == "Contact":
    st.markdown('<h2 class="section-title">Let’s Connect! 🤝</h2>', unsafe_allow_html=True)
    st.write("I'm always interested in exploring new technologies, collaborating on innovative projects, and connecting with people in the tech community.")
    st.markdown("""
    - 📧 Email: [dipshikaprakash.official@gmail.com](mailto:dipshikaprakash.official@gmail.com)
    - 💻 GitHub: [github.com/dipshika0615-del](https://github.com/dipshika0615-del)
    - 🔗 LinkedIn: [Dipshika P](https://www.linkedin.com/in/dipshika-p-974800340/)
    - 📍 Location: Chennai, India
    """)
    st.caption("Feel free to connect for opportunities, collaborations, and technical discussions.")

st.divider()
st.caption("© 2026 Dipshika P. Built with Python and Streamlit.")
