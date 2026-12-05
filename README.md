<p align="center">
  <img src="docs/banner.png" alt="MindOverAI: digital safety and psychosocial support for young people facing deepfake abuse and cyberbullying" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-2b8a7e?logo=python&logoColor=white">
  <img alt="GUI" src="https://img.shields.io/badge/GUI-CustomTkinter-1f6d63">
  <img alt="Works offline" src="https://img.shields.io/badge/Works-offline-10303a">
  <img alt="Languages" src="https://img.shields.io/badge/Language-English%20%7C%20%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE-3b7ea1">
  <img alt="Status" src="https://img.shields.io/badge/Status-prototype-d98e04">
</p>

<p align="center">
  <a href="#-features">Features</a> ·
  <a href="#-how-it-helps">How it helps</a> ·
  <a href="#-getting-started">Getting started</a> ·
  <a href="#-toolkit">Toolkit</a> ·
  <a href="#-privacy--safety">Privacy</a> ·
  <a href="#-roadmap">Roadmap</a>
</p>

---

**MindOverAI** is a Python desktop application that helps young adults (ages 18–25) in Bangladesh respond calmly and safely after deepfake abuse or online harassment. It brings calming tools, a first-response plan, a private evidence log, and a psychosocial toolkit together in one offline app.

It was built as my capstone project for the **Global Mental Health Fellowship 2026 (Cohort 5)**.

> [!IMPORTANT]
> MindOverAI is peer education. It is not therapy, diagnosis, or professional advice.
> If you are in danger, call **999**. For help after online abuse or violence, call **109** (free, 24/7).
> Help numbers in the app must be verified with official sources before public release.

## 🎯 Purpose

- Give people a safe first step in the minutes and hours after an online shock
- Reduce shame by making clear that deepfake abuse is never the target's fault
- Make it easier to save evidence, report, and reach real help
- Support friends who want to help without making things worse

## 🧭 How It Helps

The app follows **PAC** (Pause, Awareness, Choice), a first-response model from the Fellowship:

```mermaid
flowchart LR
    A([😟 Online shock]) --> B[⏸️ Pause]
    B --> C[🧠 Awareness]
    C --> D{✅ Choice}
    D --> E[📓 Save evidence]
    D --> F[📞 Call 109 or 999]
    D --> G[🤝 Talk to someone you trust]
```

## ✨ Features

| | Feature | What it does |
|---|---|---|
| 🌿 | **Calm down now** | Guided 4-4-6 breathing animation, 5-4-3-2-1 grounding, and a short body scan |
| 🧭 | **PAC first response** | Pause, Awareness, Choice, with simple checklists |
| 📞 | **Help numbers and Dhaka help list** | Copy any number with one click |
| 📓 | **Evidence log** | Private notes and screenshots, saved only on the user's own device |
| 📄 | **Export** | Evidence notes as text or PDF, including screenshots |
| 📚 | **Learn and Activities** | Deepfakes, cyberbullying, digital safety, and Look, Listen, Link for supporting a friend |
| 🧰 | **Psychosocial toolkit** | A 21-page toolkit to read in the app or download as PDF or Word |
| 🖼️ | **Posters and pamphlet** | Printable pages for classrooms and clubs |
| 🌐 | **English and বাংলা** | Bangla interface (full Bangla content is in progress) |
| 🔞 | **Age gate** | The full app is for adults; under-18 users see child helpline information only |

## 🛠️ Technologies

- **Language:** Python
- **Interface:** CustomTkinter
- **Documents and images:** ReportLab, Pillow
- **Storage:** Local JSON file and image folder on the user's device
- **Tools:** Git, GitHub, VS Code

## 🚀 Getting Started

**Requirements:** Python 3.10 or newer (on Windows, tick "Add python.exe to PATH" when installing).

```bash
git clone https://github.com/mdshihabhossain726/MindOverAI.git
cd MindOverAI
pip install -r requirements.txt
python mindoverai.py
```

<details>
<summary><b>📁 Project structure</b></summary>

```text
MindOverAI/
├── mindoverai.py        # App window, pages, age gate, evidence log
├── exports.py           # PDF, pamphlet and poster generation
├── toolkit_data.py      # Toolkit text shown inside the app
├── assets/              # Designed toolkit files (PDF and Word) offered for download
├── docs/                # README banner and screenshots
├── requirements.txt
└── README.md
```

</details>

## 📖 Toolkit

The toolkit is written in plain language and can be read in the app or saved as a PDF.

| # | Chapter |
|---|---|
| 1 | Understanding online harm |
| 2 | How online harm can affect you |
| 3 | Calm down now |
| 4 | PAC: your first response |
| 5 | Evidence and reporting |
| 6 | Supporting a friend: Look, Listen, Link |
| 7 | Shame, body image and self-care |
| 8 | Digital safety habits |
| 9 | Laws and rights in Bangladesh |
| 10 | Help and support in Bangladesh |
| 11 | Pamphlet and posters |
| 12 | Safety, ethics and sources |

To update it, edit the Word file, export a PDF, and replace both files in `assets/` using the same file names. The text shown inside the app comes from `toolkit_data.py`.

## 🔒 Privacy & Safety

| Principle | What it means |
|---|---|
| **No accounts, no cloud** | Nothing is uploaded or shared |
| **Stays on the device** | Notes and screenshots are saved in a `.mindoverai` folder in the user's home directory |
| **Adults only** | Nothing is saved for users who say they are under 18 |
| **Safe content** | No graphic images and no real victim stories; all example characters are fictional |
| **Respectful language** | Written to be non-stigmatizing and free of blame |

## 📸 Screenshots

Screenshots will be added in `docs/screenshots/`.

<!-- Example once added:
<p align="center">
  <img src="docs/screenshots/home.png" width="48%">
  <img src="docs/screenshots/calm.png" width="48%">
</p>
-->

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

MindOverAI is part of my capstone for the Global Mental Health Fellowship 2026 (Cohort 5), under the theme of mental health skills and support. It follows the Fellowship's guidance on safe, respectful, and evidence-informed mental health work.

## 🤝 Connect With Me

- GitHub: [@mdshihabhossain726](https://github.com/mdshihabhossain726)
- Email: mdshihabhossain726@gmail.com
- LinkedIn: [Md Shihab Hossain](https://www.linkedin.com/in/mdshihabhossain726/)
- Website: [Visit Anytime](https://mdshihabhossain726.github.io/)

---

<p align="center"><i>Building small, safe tools that help young people take the next step.</i></p>
