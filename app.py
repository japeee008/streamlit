import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import os
import base64
import textwrap

# -----------------------------
# Helpers
# -----------------------------
def img_to_base64(uploaded_or_path):
    if uploaded_or_path is None:
        return None

    if hasattr(uploaded_or_path, "getvalue"):  # uploaded file
        data = uploaded_or_path.getvalue()
    else:  # path
        with open(uploaded_or_path, "rb") as f:
            data = f.read()

    return base64.b64encode(data).decode("utf-8")


def guess_mime(filename: str) -> str:
    name = (filename or "").lower()
    if name.endswith(".png"):
        return "image/png"
    if name.endswith(".jpg") or name.endswith(".jpeg"):
        return "image/jpeg"
    if name.endswith(".webp"):
        return "image/webp"
    return "image/webp"


def find_default_profile():
    # Put ONE of these in the same folder as app.py when deploying
    candidates = ["profile.webp", "profile.png", "profile.jpg", "profile.jpeg"]
    for f in candidates:
        if os.path.exists(f):
            return f
    return None


# -----------------------------
# Page config + styling
# -----------------------------
st.set_page_config(page_title="My Portfolio", page_icon="✨", layout="wide")

st.markdown(
    """
<style>
.block-container {padding-top: 1.2rem; padding-bottom: 2rem;}

.card {
  border: 1px solid rgba(250,250,250,0.12);
  border-radius: 18px;
  padding: 18px;
  background: rgba(255,255,255,0.03);
}

.small {opacity: 0.8; font-size: 0.95rem;}

.tag {
  display: inline-block;
  padding: 6px 10px;
  border-radius: 999px;
  border: 1px solid rgba(250,250,250,0.14);
  margin: 4px 6px 0 0;
  font-size: 0.9rem;
}
</style>
""",
    unsafe_allow_html=True,
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("Portfolio")
section = st.sidebar.selectbox("Navigate", ["Home", "About", "Skills", "Projects", "Contact"], index=0)
st.sidebar.markdown("---")

with st.sidebar.expander("⚙️ Settings", expanded=True):
    accent = st.selectbox("Accent", ["Blue", "Purple", "Green", "Orange"])
    show_fun = st.toggle("Show fun extras", value=True)

    st.markdown("**Profile**")
    profile_img = st.file_uploader(
        "Upload a profile photo (optional)",
        type=["png", "jpg", "jpeg", "webp"]
    )

accent_map = {
    "Blue": "linear-gradient(90deg, #4facfe 0%, #00f2fe 100%)",
    "Purple": "linear-gradient(90deg, #a18cd1 0%, #fbc2eb 100%)",
    "Green": "linear-gradient(90deg, #43e97b 0%, #38f9d7 100%)",
    "Orange": "linear-gradient(90deg, #f6d365 0%, #fda085 100%)",
}

# -----------------------------
# Profile image source (upload OR bundled file)
# -----------------------------
img_b64 = None
img_mime = None

if profile_img is not None:
    img_b64 = img_to_base64(profile_img)
    img_mime = profile_img.type if getattr(profile_img, "type", None) else "image/webp"
else:
    default_path = find_default_profile()
    if default_path:
        img_b64 = img_to_base64(default_path)
        img_mime = guess_mime(default_path)

# -----------------------------
# HERO: [PFP] [Title + subtitle]
# IMPORTANT: use components.html so it won't render as a code block
# -----------------------------
if img_b64:
    pfp_html = f"""
    <img src="data:{img_mime};base64,{img_b64}"
         style="width:110px;height:110px;border-radius:16px;object-fit:cover;
                box-shadow:0 10px 25px rgba(0,0,0,0.25);" />
    """
else:
    pfp_html = """
    <div style="width:110px;height:110px;border-radius:16px;
                background:rgba(255,255,255,0.25);
                display:flex;align-items:center;justify-content:center;
                font-weight:800;">
        🙂
    </div>
    """

hero_html = f"""
<div style="
    background:{accent_map[accent]};
    padding:24px 28px;
    border-radius:18px;
    display:flex;
    align-items:center;
    gap:20px;
    color:#0b0f19;
">
    {pfp_html}
    <div style="flex:1;">
        <div style="font-size:42px;font-weight:800;line-height:1;margin:0;">
            👋 Hi, I'm Jeff
        </div>
        <div style="margin-top:10px;font-size:16px;opacity:0.9;">
            3rd Year IT Student • Building simple systems & learning Streamlit
        </div>
    </div>
</div>
"""

# ✅ This is the fix:
components.html(textwrap.dedent(hero_html), height=175)

st.write("")

# -----------------------------
# Summary row
# -----------------------------
c1, c2, c3 = st.columns(3)
c1.metric("Status", "Student", "3rd Year")
c2.metric("Focus", "Apps & Systems")
c3.metric("Interest", "QA / Testing")

st.write("")

# -----------------------------
# HOME
# -----------------------------
if section == "Home":
    left, right = st.columns([1, 2], gap="large")

    with left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### Quick Intro")
        st.write("I’m learning how to turn Python scripts into web apps using Streamlit.")
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("What you'll see here")
        st.write("✅ Autobiography • ✅ Skills • ✅ Projects • ✅ Contact")
        st.write("This is a sample portfolio for beginners")
        st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# ABOUT
# -----------------------------
elif section == "About":
    st.markdown("## 📖 About Me")
    colA, colB = st.columns([2, 1], gap="large")

    with colA:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.write("""
**Short autobiography**  
I’m an IT student who builds simple systems and improves apps through testing and feedback.
I’m currently exploring tools like Streamlit to create web apps using Python.
        """.strip())

        st.write("### Timeline")
        timeline = [
            {"Year": "2024", "Milestone": "Learning UI/UX planning"},
            {"Year": "2025", "Milestone": "Worked on system projects"},
            {"Year": "2026", "Milestone": "Learning Streamlit"},
        ]
        st.dataframe(pd.DataFrame(timeline), use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with colB:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.write("### Quick Facts")
        st.write("🎓 **Course:** BSIT")
        st.write("🏫 **School:** Cebu Institute of Technology - University")
        st.write("🧩 **Goal:** Learn more and improve skills")
        st.write("📍 **Location:** Philippines")
        st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# SKILLS
# -----------------------------
elif section == "Skills":
    st.markdown("## 💻 Skills")

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.write("### Skill tags")
    tags = ["Documentation", "Teamwork", "Manual Testing"]
    st.markdown("".join([f'<span class="tag">{t}</span>' for t in tags]), unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Technical Skills (with progress)")
    k1, k2, k3 = st.columns(3)

    with k1:
        st.write("Python")
        st.progress(30)
        st.write("Streamlit")
        st.progress(10)

    with k2:
        st.write("Java")
        st.progress(20)
        st.write("SQL / DB Basics")
        st.progress(30)

    with k3:
        st.write("JavaScript")
        st.progress(30)
        st.write("Testing / QA basics")
        st.progress(40)

    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# PROJECTS
# -----------------------------
elif section == "Projects":
    st.markdown("## 📂 Projects")
    tab1, tab2, tab3 = st.tabs(["Featured", "All Projects", "Project Data"])

    with tab1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 🌟 Scholaris (AI Learning Pathway System)")
            st.caption("AI-powered personalized study planner")
            st.write(
                "A learning pathway system where users create a study plan and get AI-based resource suggestions "
                "based on keywords, plus an AI quiz feature for each plan. I served as Product Owner, handling "
                "vision, features, and backlog prioritization."
            )

        with col2:
            st.markdown("### 💬 CARE (Chatbot Help Desk)")
            st.caption("Information hub for school concerns")
            st.write(
                "A web-based chatbot that answers common school questions using an admin-managed knowledge base "
                "for policies, facilities, and procedures."
            )

        st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Project Cards")
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### 🌟 Scholaris (AI Learning Pathway System)")
            st.caption("Study plan + AI resources + AI quiz")
            st.write("Users make study plans, AI suggests resources from keywords, and generates quizzes per plan.")

        with col2:
            st.markdown("#### 💬 CARE (Chatbot Help Desk)")
            st.caption("School FAQ chatbot")
            st.write("Chatbot answers school concerns with admin-updated content.")

        st.markdown("</div>", unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Projects Table")

        project_df = pd.DataFrame({
            "Project": ["Scholaris", "CARE Chatbot"],
            "Type": ["Web", "Web"],
            "Role": ["Product Owner", "Developer / Contributor"],
            "Status": ["Completed", "Completed"]
        })

        st.dataframe(project_df, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# CONTACT
# -----------------------------
elif section == "Contact":
    st.markdown("## 📩 Contact")
    left, right = st.columns([2, 1], gap="large")

    with left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Send me a message")

        with st.form("contact_form"):
            name = st.text_input("Name")
            email = st.text_input("Email")
            topic = st.selectbox("Topic", ["Collaboration", "Project Question", "Feedback", "Other"])
            message = st.text_area("Message", height=130)
            rating = st.slider("How was this portfolio?", 1, 10, 8)
            sent = st.form_submit_button("Send")

        if sent:
            st.success("✅ Message sent! (Demo only — no real email is sent.)")
            st.write("**Preview:**")
            st.json({"name": name, "email": email, "topic": topic, "rating": rating, "message": message})

        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Links")
        st.write("🔗 GitHub: https://github.com/japeee008")
        st.write("🔗 LinkedIn: (add your link)")
        st.write("📧 Email: jefflloyd.seloterio@cit.edu")

        st.write("---")
        st.subheader("Resume")
        resume_text = """Jeff Lloyd Seloterio
3rd Year IT Student

Skills:
- Python, Java, Streamlit
- Documentation, Testing, Teamwork

Projects:
- Scholaris (AI Learning Pathway System)
- CARE (Chatbot Help Desk)
"""
        st.download_button("⬇️ Download Resume (TXT)", resume_text, file_name="resume.txt")
        st.markdown("</div>", unsafe_allow_html=True)
