# Hacker's Unity Dashboard

India's Fastest Growing Community for Tech Innovation & Hackathons

## 🎯 Overview

**Hacker's Unity** is a Streamlit-based web application designed to manage and streamline the hackathon experience. This platform provides an interactive interface for participants to register for hackathons, select their preferred mode and theme, manage team details, and access valuable guidance based on their experience level.

### Mission
Hackers Unity is a tech-innovation community dedicated to empowering students with real-world skills through hackathons, workshops, and hands-on learning experiences. We bring together developers, creators, startups, and industry experts to build a culture of innovation and problem-solving. Our mission is to create India's strongest youth tech ecosystem where ideas become impact.

## ✨ Features

### Core Functionality
- **Hackathon Mode Selection**: Choose between Online or Offline (On-Venue) participation modes
- **Theme Selection**: Select from 10 pre-defined hackathon themes or create custom ones
  - AI, GenAI, Gaming, IoT, Space, Blockchain, Healthcare, Cybersecurity, Automation, or Custom
- **Team Management**: Register team details including number of participants (1-6 members)
- **Participant Registration**: Capture participant names and event dates
- **Information Storage**: Save all registration details securely

### Educational Resources
- **First-Time Hacker Guide**: Best practices and tips for beginners
  - Setting achievable goals
  - Team selection strategies
  - Tech stack recommendations
  - Mentor guidance
  
- **Veteran Hackers Guide**: Advanced strategies for experienced developers
  - Mentorship opportunities
  - Ambitious project ideation
  - Pitch mastering techniques
  - Code quality and deployment focus

- **Hackathon Rules & Instructions**: Clear guidelines and code of conduct

## 🛠️ Tech Stack

- **Frontend Framework**: Streamlit (v1.52.1+)
- **Data Processing**: Pandas, NumPy
- **LLM Integration**: LangChain
- **Python**: >=3.14

## 📋 Requirements

All dependencies are listed in `requirement.txt`:
```
pandas
numpy
langchain
streamlit>=1.52.1
```

## 🚀 Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd dashboard-data
```

2. **Create a virtual environment**
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirement.txt
pip install streamlit>=1.52.1
```

## 🏃 Running the Application

Start the Streamlit server:
```bash
streamlit run main.py
```

The application will open in your default web browser at `http://localhost:8501`

## 📁 Project Structure

```
dashboard-data/
├── main.py              # Main Streamlit application
├── pyproject.toml       # Project metadata and dependencies
├── requirement.txt      # Python package requirements
├── resume_data.csv      # Sample/reference data
└── README.md           # This file
```

## 🎓 User Guides

### For First-Time Hackers
- Set small, achievable goals
- Choose teams with complementary skills
- Stick to familiar tech stacks
- Take regular breaks
- Leverage mentor support

### For Experienced Hackers
- Take on mentorship roles
- Tackle ambitious, real-world problems
- Master your pitch presentation
- Prioritize code quality and deployment
- Showcase business value and technical depth

## 📋 Hackathon Rules & Guidelines

1. **Originality**: All projects must be started during the hackathon
2. **Team Size**: Adhere to maximum team size limits (default: 4 members)
3. **Code of Conduct**: Maintain respectful and inclusive environment
4. **Submission**: Upload complete projects before the deadline
5. **Preparation**: Bring your own laptop, charger, and necessary tools

## 💡 Tagline

> "The best way to predict the future is to create it. Go hack!"

## 📧 Support

For issues, questions, or contributions, please reach out to the Hacker's Unity community or check our official channels.

## 📝 License

This project is part of the Hacker's Unity community initiative.

---

**Happy Hacking!** 🚀
