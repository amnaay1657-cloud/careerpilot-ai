import streamlit as st
from groq import Groq

client = Groq(api_key=st.secrets["GROQ_API_KEY"])
MODEL = "openai/gpt-oss-20b"


def ask(prompt):
    r = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "Always reply in clear, simple English."},
            {"role": "user", "content": prompt},
        ],
    )
    return r.choices[0].message.content


def analyze_profile(user_text):
    return ask(f"""Read this person's details and extract:
- Age
- Education level
- Field or interests
- Current skills
- Career goal (if mentioned)

If something is missing, write "Not mentioned".

Details: {user_text}""")


def find_gap(profile, goal):
    return ask(f"""Here is a person's profile:
{profile}

Their career goal: {goal}

1. List the key skills needed for this goal.
2. Compare with their current skills.
3. Show which skills they already have and which are missing.
Keep it simple and short.""")


def make_roadmap(profile, gap, goal):
    return ask(f"""Person's profile:
{profile}

Career goal: {goal}

Skill gap analysis:
{gap}

Create a simple 90-day roadmap with 3 parts:
- Days 1-30
- Days 31-60
- Days 61-90

For each part give 3-4 short action steps (what to learn and what to practice).
Keep it short and beginner-friendly.""")


def resume_tips(profile, goal):
    return ask(f"""Person's profile:
{profile}

Career goal: {goal}

Give resume help in simple words:
1. A 2-line professional summary they can use.
2. 4 resume points they should add or improve.
3. 2 things to avoid.
If the person is very young or has no experience, focus on projects, skills and education.""")


def interview_prep(profile, goal):
    return ask(f"""Person's profile:
{profile}

Career goal: {goal}

Prepare them for an interview in simple words:
1. 5 likely interview questions for this goal.
2. A short sample answer for each (2-3 lines).
3. 2 tips to feel confident.
If the person is a fresher, include questions about projects and learning.""")


st.set_page_config(page_title="CareerPilot AI", page_icon="🧭")
st.title("🧭 CareerPilot AI")
st.write("Tell us about yourself and get a personalized career roadmap. For every age and every field.")

about = st.text_area(
    "About you",
    placeholder="Your age, education, skills, interests...",
    height=140,
)
goal = st.text_input("Career goal", placeholder="e.g. Doctor, Designer, Digital Marketer")

if st.button("Generate", type="primary"):
    if not about.strip() or not goal.strip():
        st.warning("Please fill in both your details and your goal.")
    else:
        with st.spinner("CareerPilot is working on your plan..."):
            profile = analyze_profile(about)
            gap = find_gap(profile, goal)
            roadmap = make_roadmap(profile, gap, goal)
            resume = resume_tips(profile, goal)
            interview = interview_prep(profile, goal)

        tab1, tab2, tab3, tab4, tab5 = st.tabs(
            ["Profile", "Skill Gap", "Roadmap", "Resume", "Interview"]
        )
        with tab1:
            st.markdown(profile)
        with tab2:
            st.markdown(gap)
        with tab3:
            st.markdown(roadmap)
        with tab4:
            st.markdown(resume)
        with tab5:
            st.markdown(interview)
