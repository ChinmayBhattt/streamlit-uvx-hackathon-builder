import streamlit as st
import pandas as pd

st.title("Hacker's Unity")
st.subheader("India's Fastest Growing Community")
st.write(">Hackers Unity is a tech-innovation community dedicated to empowering students with real-world skills through hackathons, workshops, and hands-on learning experiences. We bring together developers, creators, startups, and industry experts to build a culture of innovation and problem-solving. Our mission is to create India’s strongest youth tech ecosystem where ideas become impact.")

mode = st.selectbox("Choose Your Hackathon Mode", ["Online","Offline (On-Venue)"])
st.write(f"Your Hackathon Mode is {mode}")
# st.success(f"{mode}")

theme = st.radio("Choose Your Hackathon Theme", ["AI","GenAI","Gaming","IOT","Space","Blockchain","Healthcare","Cybersecurity","Automation","other"])

final_theme = theme

if theme == "other":
    custom_theme = st.text_input("Enter Your Custom theme")

    if custom_theme:
        final_theme = custom_theme

if st.button("Save"):
    st.success(f"Your Theme is {final_theme}")


st.number_input("How Many Participants in Your Team", min_value=1, max_value=6)

st.subheader("Your Team Details")

name = st.text_input("Enter Your Name:")

date = st.date_input("Enter Date of Your Participations")


if st.button("Complete"):
    st.success("Your Information are Save")

col1, col2 = st.columns(2)


with col1:
    st.header("First Hackathon")
    st.image("https://msftstories.thesourcemediaassets.com/sites/45/2019/07/Teamshacking@Microsoft2019hackathon_-960x630.jpg", width=190)
    st.write("""
             >For First-Time Hackers

Welcome to your first hackathon! It's all about learning, collaborating, and having fun. Follow these basic guidelines:

- Set a Small, Achievable Goal: Choose a small and practical problem. Don't try to build the next big social network on day one. Focus on a solid Minimum Viable Product (MVP).

- Choose Your Team Wisely: If teams are allowed, work with people who are cooperative and possess complementary skills (e.g., one person handles design, another handles backend).

- Stick to Your Comfort Zone (Tech Stack): Use the tools and programming languages you are already comfortable with. Avoid learning a brand new framework right before or during the event.

- Take Regular Breaks: Continuous coding leads to burnout. Take a short break every 2-3 hours, stretch, and refresh your mind.

- Leverage Mentors: If you get stuck, remember that mentors are there to help. Don't hesitate to ask them for guidance or clarity.

    """)
    
with col2:
    st.header("Veterans Hacker's")
    st.image("https://codeforpakistan.org/sites/default/files/styles/large/public/2025-06/Hackathon%202017.jpg?itok=k0yeo96i", width=190)
    st.write(""">For Experienced Hackers


You've done this before! Now, focus on elevating your game and impact:

- Embrace a Mentorship Role: If you have time and expertise, guide newbie teams. This improves your leadership skills and strengthens the community.
- Be Ambitious and Relevant: Tackle a significant problem with real-world impact. Try integrating advanced technology like complex machine learning models or sophisticated cloud services.
- Master the "Pitch": Your presentation should not just be a demo. Highlight the Business Value (Why does it matter?) and the Technical Depth (How challenging was the implementation?) of your project.
- Prioritize Deployment and Automation: Don't just build the project; deploy it. Mention setting up a CI/CD pipeline or using serverless functions in your presentation.
- Maintain High Code Quality: Focus on clean, well-documented, and maintainable code. This makes future development or scaling much easier.
""")

# name = st.sidebar.write("Enter Your Name: ")


with st.expander("General Hackathon Rules and Instructions"):
    st.write("""

1. Maintain Originality: The project must be started during the hackathon; pre-existing code is not allowed.

2. Adhere to Team Size: Strictly limit your team members to the maximum allowed size (e.g., max 4).

3. Be Respectful: Follow the Code of Conduct and ensure a polite and inclusive environment.

4. Submit On Time: Upload your complete project to the designated platform before the deadline.

5. Bring Your Own Gear: Remember to bring your own laptop, charger, and necessary tools.

             """)
    
st.markdown(">The best way to predict the future is to create it. Go hack!")

# sidebar = st.sidebar.subheader("Start Building")


st.title("Section 2: Upload Details")

resume = st.file_uploader("Upload Your Resume", type=['csv'])

if resume:
    df = pd.read_csv(resume, sep='|')
    st.subheader("Resume Preview")
    st.dataframe(df)

if resume:
    st.subheader("Summary Stats")
    st.write(df.describe())

if resume:
    edu = df["Category"].unique()
    selected_edu = st.selectbox("Filter by education", edu)
    filtered_data = df[df["Category"] == selected_edu]
    st.dataframe(filtered_data)
    