# MindOverAI

### Digital Safety & Psychosocial Support Desktop App for Young People Facing Deepfake Abuse and Cyberbullying

MindOverAI is a Python desktop application that helps young adults (ages 18–25) in Bangladesh respond calmly and safely after deepfake abuse or online harassment. It combines calming tools, a first-response plan, a private evidence log, and a psychosocial toolkit in one offline app.

It was built as my capstone project for the **Global Mental Health Fellowship 2026 (Cohort 5)**.

> ⚠️ **Important:** MindOverAI is peer education. It is not therapy, diagnosis, or professional advice.
> If you are in danger, call **999**. For help after online abuse or violence, call **109** (free, 24/7).
> Help numbers in the app must be verified with official sources before public release.

## 🎯 Purpose

- Give people a safe first step in the minutes and hours after an online shock
- Reduce shame by explaining that deepfake abuse is never the target's fault
- Make it easier to save evidence, report, and reach real help
- Support friends who want to help without making things worse

## ✨ Features

- 🌿 **Calm down now:** guided 4-4-6 breathing animation, 5-4-3-2-1 grounding, and a short body scan
- 🧭 **PAC first response:** Pause, Awareness, Choice, with simple checklists
- 📞 **Emergency numbers and Dhaka help list:** copy any number with one click
- 📓 **Evidence log:** private notes and screenshots, saved only on the user's own device
- 📄 **Export:** evidence notes as text or PDF (including screenshots)
- 📚 **Learn and Activities:** deepfakes, cyberbullying, digital safety, and the Look, Listen, Link method for supporting a friend
- 🧰 **Psychosocial toolkit:** a 21-page toolkit that can be read in the app or saved as PDF or Word
- 🖼️ **Posters and pamphlet:** printable pages for sharing in classrooms and clubs
- 🌐 **Interface languages:** English and বাংলা (Bangla interface; full Bangla content is in progress)
- 🔞 **Age gate:** the full app is for adults; under-18 users see child helpline information only

## 🛠️ Technologies

- **Language:** Python
- **Interface:** CustomTkinter
- **Documents and images:** ReportLab, Pillow
- **Storage:** Local JSON file and image folder on the user's device
- **Tools:** Git, GitHub, VS Code

## 🚀 Getting Started

**Requirements:** Python 3.10 or newer (tick "Add python.exe to PATH" when installing on Windows).

```bash
git clone https://github.com/mdshihabhossain726/MindOverAI.git
cd MindOverAI
pip install -r requirements.txt
python mindoverai.py
```

## 📁 Project Structure

```text
MindOverAI/
├── mindoverai.py        # App window, pages, age gate, evidence log
├── exports.py           # PDF, pamphlet and poster generation
├── toolkit_data.py      # Toolkit text shown inside the app
├── assets/              # Designed toolkit files (PDF and Word) offered for download
├── requirements.txt
└── README.md
```

## 🔒 Privacy & Safety

- No accounts, no cloud, and nothing is uploaded
- Notes and screenshots are saved in a `.mindoverai` folder in the user's home directory
- Nothing is saved for users who say they are under 18
- No graphic images and no real victim stories; all example characters are fictional
- Language is written to be respectful and non-stigmatizing

## 📖 Toolkit

The psychosocial toolkit covers: understanding online harm, how it affects mind and body, calming tools, PAC first response, evidence and reporting, supporting a friend, shame and self-care, digital safety habits, laws and rights in Bangladesh, and where to get help.

To update it, edit the Word file, export a PDF, and replace both files in `assets/` with the same file names. The text inside the app comes from `toolkit_data.py`.

## 📸 Screenshots

Screenshots will be added in `docs/screenshots/`.

## 🗺️ Roadmap

- [x] Core desktop app with calming tools, PAC, help numbers, and evidence log
- [x] Evidence export (text and PDF) with screenshot import
- [x] Psychosocial toolkit (PDF and Word)
- [ ] Full Bangla content
- [ ] Verify all helpline numbers and Dhaka service details
- [ ] Practitioner, language, and legal review of the toolkit
- [ ] Pilot with university students and collect anonymous feedback
- [ ] Windows installer

*Status: Prototype / in development.*

## 📚 Context

MindOverAI is part of my capstone for the Global Mental Health Fellowship 2026 (Cohort 5), under the theme of mental health skills and support. The project follows the Fellowship's guidance on safe, respectful, and evidence-informed mental health work.

## 🤝 Connect With Me

- GitHub: [@mdshihabhossain726](https://github.com/mdshihabhossain726)
- Email: mdshihabhossain726@gmail.com
- LinkedIn: [Md Shihab Hossain](https://www.linkedin.com/in/mdshihabhossain726/)
- Website: [Visit Anytime](https://mdshihabhossain726.github.io/)

---

*Building small, safe tools that help young people take the next step.*
