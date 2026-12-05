"""MindOverAI - desktop app (Python + CustomTkinter).
Run:  pip install customtkinter   then   python mindoverai.py
"""
import json
import shutil
import tkinter as tk
import uuid
import webbrowser
from pathlib import Path
from tkinter import filedialog

import customtkinter as ctk
from PIL import Image

from exports import evidence_pdf, pamphlet_pdf, save_posters, toolkit_pdf
from toolkit_data import TOOLKIT

INK, INK2, MIST, SAGE, SAGE_D, SAGE_L = "#10303a", "#1b4753", "#f2f6f5", "#2b8a7e", "#1f6d63", "#e1f1ee"
ALERT, ALERT_L, AMBER, LINE, TEXT, SOFT, WHITE = "#c0392b", "#fbe9e6", "#fff4d9", "#dbe5e3", "#1d2b2f", "#5b6e72", "#ffffff"
DATA = Path.home() / ".mindoverai" / "data.json"
EVDIR = DATA.parent / "evidence"
ASSETS = Path(__file__).resolve().parent / "assets"

# Bangla covers the interface; long content stays English until the translator's reviewed text is added.
T = {
    "en": dict(home="Welcome", calm="Calm down now", pac="PAC first response", help="Emergency numbers",
               near="Help near me (Dhaka)", learn="Learn: online safety", evidence="Evidence log", act="Activities",
               toolkit="Toolkit", laws="Laws and rights",
               sosA="In danger right now? Call 999", sosB="Talk to someone: Kaan Pete Roi +880 9612-119911",
               sosC="Violence or cyber abuse: 109", sosBtn="All help numbers",
               gateT="Before you start",
               gateP="MindOverAI is for people aged 18 to 25. It is peer education, not therapy, diagnosis or professional advice.\n\nAre you 18 or older?",
               yes="Yes, I am 18 or older", no="No, I am under 18", minorT="You are not alone",
               minorP="This app is for adults, but help is free for you.\n\nCall the child helpline 1098 and talk to an adult you trust. If you are in danger, call 999.",
               back="Go back"),
    "bn": dict(home="স্বাগতম", calm="এখনই শান্ত হই", pac="PAC প্রথম পদক্ষেপ", help="জরুরি নম্বর",
               near="কাছের সহায়তা (ঢাকা)", learn="শিখি: অনলাইন নিরাপত্তা", evidence="প্রমাণের খাতা", act="অনুশীলন",
               toolkit="টুলকিট", laws="আইন ও অধিকার",
               sosA="এখনই বিপদে? ৯৯৯ নম্বরে কল করুন", sosB="কথা বলুন: কান পেতে রই +880 9612-119911",
               sosC="সহিংসতা বা সাইবার নির্যাতন: ১০৯", sosBtn="সব সহায়তা নম্বর",
               gateT="শুরুর আগে",
               gateP="MindOverAI ১৮ থেকে ২৫ বছর বয়সীদের জন্য। এটি সমবয়সী শিক্ষা, থেরাপি বা চিকিৎসা পরামর্শ নয়।\n\nআপনার বয়স কি ১৮ বা তার বেশি?",
               yes="হ্যাঁ, আমার বয়স ১৮ বা বেশি", no="না, আমার বয়স ১৮-র কম", minorT="আপনি একা নন",
               minorP="এই অ্যাপ প্রাপ্তবয়স্কদের জন্য, তবে আপনার জন্য সহায়তা বিনামূল্যে।\n\nশিশু হেল্পলাইন ১০৯৮ নম্বরে কল করুন এবং বিশ্বস্ত কোনো বড়র সঙ্গে কথা বলুন। বিপদে থাকলে ৯৯৯ নম্বরে কল করুন।",
               back="ফিরে যাই"),
}
PAGES = ["home", "calm", "pac", "help", "near", "learn", "evidence", "act", "toolkit", "laws"]
TILES = {"calm": "Slow breathing and grounding", "pac": "Pause, Awareness, Choice", "help": "Copy a number",
         "evidence": "Private notes, on this device only", "learn": "Deepfakes, bullying, privacy",
         "act": "Support a friend, care for yourself"}
HELP = [
    ("National emergency (police, ambulance)", "999", "Immediate danger, urgent police or ambulance help."),
    ("Violence against women and children helpline", "109", "Free, 24/7. Legal and psychosocial support, including guidance on cyber violence."),
    ("Child helpline", "1098", "For a person under 18 who needs help."),
    ("Shastho Batayon", "16263", "Health advice. Not a crisis line."),
    ("Kaan Pete Roi (emotional support, suicide prevention)", "+880 9612-119911", "Trained volunteers listen. Listed hours: 3 PM to 3 AM. Check current hours."),
    ("Moner Bondhu", "01776632344", "Mental health and psychosocial support."),
    ("Ain o Salish Kendra (ASK)", "01724415677", "Legal help, shelter and mental health support. 9 am to 5 pm."),
]
NEAR = [
    ("National Institute of Mental Health (NIMH)", "Sher-e-Bangla Nagar, Dhaka-1207. Phone 02-223374409 / 02-223374410. Government hospital with outpatient, inpatient and emergency services."),
    ("One-Stop Crisis Centre, Dhaka Medical College Hospital", "Medical care, police help and counselling for survivors of violence."),
    ("Ain o Salish Kendra (ASK)", "Legal help, shelter and mental health support. 01724415677, 9 am to 5 pm."),
    ("Police Cyber Support for Women", "Through the Bangladesh Police Facebook page. Phone number to be confirmed."),
]
LEARN = [
    ("What is a deepfake?", "A deepfake is a photo, video or voice recording made or changed by AI to show something that never happened. Someone can make one of you without your permission.\n\nIf one of you is shared, it is never your fault. The person who made and shared it is responsible."),
    ("What is cyberbullying?", "Cyberbullying is repeated mocking, threats, exclusion or harassment online. It can also be blackmail, such as someone demanding money or more images.\n\n- Do not pay or send anything.\n- Do not answer the threats. Save evidence instead."),
    ("Protect your accounts and privacy", "- Use a different strong password for each important account.\n- Turn on two-step login.\n- Set photo albums and friend lists to private.\n- Review who can tag you and who can message you."),
    ("Spot a fake", "- Strange blinking, blurred edges around the face or hair, mismatched lighting.\n- A voice that does not match the lip movement.\n- A source you cannot trace. Ask: who posted it first?\n\nDo not forward a suspected fake, even to say \"look at this\"."),
]
LAWS = [
    ("Mental Health Act 2018", "Protects the rights of people with mental health problems."),
    ("Children Act 2013", "Protects children. This is why the app asks your age."),
    ("Rights and Protection of Persons with Disabilities Act 2013", "Supports accessibility."),
    ("Prevention of Women and Children Repression Act 2000 and Pornography Control Act 2012", "Relevant to image-based abuse and violence against women and children."),
    ("Cyber crime law", "The Cyber Security Act 2023 was repealed and replaced. The current law and its name must be confirmed before release."),
]
GROUND = ["Name 5 things you can see.", "Name 4 things you can touch.", "Name 3 things you can hear.",
          "Name 2 things you can smell.", "Name 1 thing you can taste. Then take one slow breath. Well done."]
PHASES = [("Breathe in", 4, 55, 92), ("Hold", 4, 92, 92), ("Breathe out", 6, 92, 55)]
WRAP = 780


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("light")
        self.title("MindOverAI")
        self.geometry("1180x760")
        self.minsize(960, 640)
        self.configure(fg_color=MIST)
        self.data = self.load()
        self.lang = self.data.get("lang", "en")
        self.page = "home"
        self.run = False
        self.after_id = None
        self.gate() if not self.data.get("adult") else self.build()

    # ---------- storage (adults only; nothing is saved for under-18 users) ----------
    def load(self):
        try:
            return json.loads(DATA.read_text(encoding="utf-8"))
        except Exception:
            return {}

    def save(self):
        DATA.parent.mkdir(exist_ok=True)
        DATA.write_text(json.dumps(self.data, ensure_ascii=False), encoding="utf-8")

    # ---------- helpers ----------
    def t(self, k):
        return T[self.lang].get(k) or T["en"][k]

    def font(self, size=15, bold=False):
        fam = "Nirmala UI" if self.lang == "bn" else "Segoe UI"
        return ctk.CTkFont(family=fam, size=size, weight="bold" if bold else "normal")

    def label(self, parent, text, size=15, bold=False, color=TEXT, wrap=WRAP, **kw):
        return ctk.CTkLabel(parent, text=text, font=self.font(size, bold), text_color=color, wraplength=wrap,
                            justify="left", anchor="w", **kw)

    def h1(self, text, lead=None):
        self.label(self.main, text, 28, True, INK).pack(anchor="w", padx=40, pady=(28, 4))
        ctk.CTkFrame(self.main, fg_color=SAGE, height=4, width=48, corner_radius=2).pack(anchor="w", padx=40, pady=(0, 8))
        if lead:
            self.label(self.main, lead, 16, color=SOFT, wrap=640).pack(anchor="w", padx=40, pady=(0, 14))

    def h2(self, text):
        self.label(self.main, text, 19, True, INK).pack(anchor="w", padx=40, pady=(20, 6))

    def card(self, title=None, body=None, parent=None):
        c = ctk.CTkFrame(parent or self.main, fg_color=WHITE, border_width=1, border_color=LINE, corner_radius=14)
        if parent is None:
            c.pack(fill="x", padx=40, pady=5)
        if title:
            self.label(c, title, 16, True, INK, wrap=WRAP - 40).pack(anchor="w", padx=20, pady=(14, 2))
        if body:
            self.label(c, body, 15, color="#34464a", wrap=WRAP - 40).pack(anchor="w", padx=20, pady=(2, 14))
        return c

    def note(self, text, red=False):
        c = ctk.CTkFrame(self.main, fg_color=ALERT_L if red else AMBER, corner_radius=10)
        c.pack(fill="x", padx=40, pady=12)
        self.label(c, text, 14, wrap=WRAP - 30).pack(anchor="w", padx=16, pady=12)

    def button(self, parent, text, cmd, kind="main", **kw):
        colors = dict(main=(SAGE, SAGE_D, WHITE), soft=(SAGE_L, "#c9e6e1", SAGE_D), warn=(ALERT, "#9c2d22", WHITE))[kind]
        return ctk.CTkButton(parent, text=text, command=cmd, fg_color=colors[0], hover_color=colors[1],
                             text_color=colors[2], corner_radius=10, height=38, font=self.font(15, True), **kw)

    def copy(self, text, btn=None):
        self.clipboard_clear()
        self.clipboard_append(text)
        if btn:
            old = btn.cget("text")
            btn.configure(text="Copied")
            self.after(1200, lambda: btn.winfo_exists() and btn.configure(text=old))

    # ---------- age gate ----------
    def gate(self, minor=False):
        for w in self.winfo_children():
            w.destroy()
        self.configure(fg_color=INK)
        box = ctk.CTkFrame(self, fg_color=WHITE, corner_radius=18, width=540, height=380)
        box.place(relx=0.5, rely=0.5, anchor="center")
        box.pack_propagate(False)
        self.label(box, self.t("minorT" if minor else "gateT"), 26, True, INK, wrap=460).pack(pady=(40, 12))
        self.label(box, self.t("minorP" if minor else "gateP"), 16, wrap=460).pack(padx=40)
        row = ctk.CTkFrame(box, fg_color="transparent")
        row.pack(pady=26)
        if minor:
            b = self.button(row, "Copy 1098", lambda: self.copy("1098", b), "warn")
            b.pack(side="left", padx=6)
            self.button(row, self.t("back"), lambda: self.gate(False), "soft").pack(side="left", padx=6)
        else:
            self.button(row, self.t("yes"), self.accept).pack(side="left", padx=6)
            self.button(row, self.t("no"), lambda: self.gate(True), "soft").pack(side="left", padx=6)

    def accept(self):
        self.data["adult"] = True
        self.save()
        self.configure(fg_color=MIST)
        self.build()

    # ---------- main layout ----------
    def build(self):
        for w in self.winfo_children():
            w.destroy()
        self.stop_breath()
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        sos = ctk.CTkFrame(self, fg_color=ALERT, corner_radius=0)
        sos.grid(row=0, column=0, columnspan=2, sticky="ew")
        self.label(sos, self.t("sosA"), 14, True, WHITE, wrap=0).pack(side="left", padx=(22, 16), pady=9)
        self.label(sos, self.t("sosB"), 13, color=WHITE, wrap=0).pack(side="left", padx=8)
        self.label(sos, self.t("sosC"), 13, color=WHITE, wrap=0).pack(side="left", padx=8)
        ctk.CTkButton(sos, text=self.t("sosBtn"), command=lambda: self.show("help"), fg_color=WHITE, text_color=ALERT,
                      hover_color=ALERT_L, corner_radius=99, height=28, width=130,
                      font=self.font(13, True)).pack(side="right", padx=18)
        side = ctk.CTkFrame(self, fg_color=INK, corner_radius=0, width=250)
        side.grid(row=1, column=0, sticky="ns")
        side.grid_propagate(False)
        self.label(side, "MindOverAI", 21, True, WHITE).pack(anchor="w", padx=22, pady=(24, 18))
        self.navs = {}
        for p in PAGES:
            b = ctk.CTkButton(side, text="  " + self.t(p), anchor="w", height=40, corner_radius=10,
                              fg_color="transparent", hover_color=INK2, text_color="#cfe3e0",
                              font=self.font(15), command=lambda p=p: self.show(p))
            b.pack(fill="x", padx=12, pady=2)
            self.navs[p] = b
        lang = ctk.CTkSegmentedButton(side, values=["English", "বাংলা"], command=self.set_lang, fg_color=INK2,
                                      selected_color=WHITE, selected_hover_color=WHITE, unselected_color=INK2,
                                      text_color=INK, font=self.font(14))
        lang.set("বাংলা" if self.lang == "bn" else "English")
        lang.pack(side="bottom", fill="x", padx=16, pady=20)
        self.main = ctk.CTkScrollableFrame(self, fg_color=MIST, corner_radius=0)
        self.main.grid(row=1, column=1, sticky="nsew")
        self.show(self.page)

    def set_lang(self, v):
        self.lang = "bn" if v == "বাংলা" else "en"
        self.data["lang"] = self.lang
        self.save()
        self.build()

    def show(self, page):
        self.stop_breath()
        self.page = page
        for p, b in self.navs.items():
            on = p == page
            b.configure(fg_color=SAGE if on else "transparent", text_color=WHITE if on else "#cfe3e0")
        for w in self.main.winfo_children():
            w.destroy()
        getattr(self, "p_" + page)()
        self.main.update_idletasks()
        self.main._parent_canvas.yview_moveto(0)

    # ---------- pages ----------
    ACC = {"calm": "#2b8a7e", "pac": "#3b7ea1", "help": "#c0392b", "evidence": "#8a6bbf", "learn": "#d98e04", "act": "#d6577a"}

    def p_home(self):
        hero = ctk.CTkFrame(self.main, fg_color=INK, corner_radius=20)
        hero.pack(fill="x", padx=40, pady=(28, 8))
        self.label(hero, "You are safe here.", 34, True, WHITE).pack(anchor="w", padx=34, pady=(30, 4))
        self.label(hero, "If someone shared a fake image of you, or is bullying you online, take it one small step at a time. Start with one slow breath.", 16, color="#cfe3e0", wrap=600).pack(anchor="w", padx=34)
        row = ctk.CTkFrame(hero, fg_color="transparent")
        row.pack(anchor="w", padx=34, pady=(22, 30))
        ctk.CTkButton(row, text=self.t("calm"), command=lambda: self.show("calm"), fg_color=WHITE, text_color=INK, hover_color=SAGE_L,
                      height=44, corner_radius=12, font=self.font(15, True)).pack(side="left", padx=(0, 10))
        ctk.CTkButton(row, text=self.t("help"), command=lambda: self.show("help"), fg_color="transparent", border_width=2,
                      border_color="#cfe3e0", text_color=WHITE, hover_color=INK2, height=44, corner_radius=12,
                      font=self.font(15, True)).pack(side="left")
        self.note("Content note: this app talks about online abuse, shame and distress. There are no graphic images or real victim stories. You can stop at any time.")
        grid = ctk.CTkFrame(self.main, fg_color="transparent")
        grid.pack(fill="x", padx=34, pady=4)
        for i, (p, sub) in enumerate(TILES.items()):
            c = ctk.CTkFrame(grid, fg_color=WHITE, border_width=1, border_color=LINE, corner_radius=14)
            c.grid(row=i // 2, column=i % 2, padx=6, pady=6, sticky="ew")
            ctk.CTkFrame(c, fg_color=self.ACC[p], width=7, corner_radius=4).pack(side="left", fill="y", padx=(10, 0), pady=12)
            ctk.CTkButton(c, text=f"{self.t(p)}\n{sub}", anchor="w", height=84, fg_color="transparent", hover_color=SAGE_L,
                          text_color=INK, font=self.font(15, True), command=lambda p=p: self.show(p)).pack(side="left", fill="x", expand=True, padx=4, pady=4)
        grid.grid_columnconfigure((0, 1), weight=1)

    def p_calm(self):
        self.h1(self.t("calm"), "Take your time. You do not need to do anything else right now.")
        box = ctk.CTkFrame(self.main, fg_color="#e8f3f1", border_width=1, border_color=LINE, corner_radius=14)
        box.pack(fill="x", padx=40, pady=6)
        self.cv = tk.Canvas(box, width=360, height=290, bg="#e8f3f1", highlightthickness=0)
        self.cv.pack(pady=10)
        self.draw_orb(55, "Press start")
        row = ctk.CTkFrame(self.main, fg_color="transparent")
        row.pack(anchor="w", padx=40, pady=8)
        self.button(row, "Start breathing", self.start_breath).pack(side="left", padx=(0, 8))
        self.button(row, "Stop", self.stop_breath, "soft").pack(side="left")
        self.label(row, "In for 4, hold for 4, out for 6.", 14, color=SOFT).pack(side="left", padx=14)
        self.h2("5-4-3-2-1 grounding")
        c = self.card()
        self.g = 0
        self.gl = self.label(c, "Look around you. Press next to begin.", 20, color=INK, wrap=WRAP - 40)
        self.gl.pack(anchor="w", padx=20, pady=(16, 8))
        self.button(c, "Next", self.next_ground, width=100).pack(anchor="w", padx=20, pady=(0, 16))
        self.h2("Body scan (2 minutes)")
        self.card(body="- Sit or lie comfortably. Feel your feet on the floor.\n- Move your attention slowly up: legs, stomach, chest, shoulders.\n- Notice any tightness. Breathe out and let it soften a little.\n- Finish with three slow breaths.")

    def next_ground(self):
        self.gl.configure(text=GROUND[self.g % 5])
        self.g += 1

    def draw_orb(self, r, text):
        self.cv.delete("all")
        cx, cy = 180, 130
        self.cv.create_oval(cx - r - 16, cy - r - 16, cx + r + 16, cy + r + 16, fill="#cfe7e3", outline="")
        self.cv.create_oval(cx - r, cy - r, cx + r, cy + r, fill=SAGE, outline="")
        self.cv.create_text(cx, 258, text=text, fill=INK, font=("Segoe UI", 17, "bold"))

    def start_breath(self):
        self.stop_breath(reset=False)
        self.run, self.ph, self.bt = True, 0, 0.0
        self.tick()

    def tick(self):
        if not self.run:
            return
        name, dur, r0, r1 = PHASES[self.ph]
        try:
            self.draw_orb(r0 + (r1 - r0) * self.bt / dur, name)
        except tk.TclError:
            self.run = False
            return
        self.bt += 0.03
        if self.bt >= dur:
            self.ph, self.bt = (self.ph + 1) % 3, 0.0
        self.after_id = self.after(30, self.tick)

    def stop_breath(self, reset=True):
        self.run = False
        if self.after_id:
            self.after_cancel(self.after_id)
            self.after_id = None
        if reset and self.page == "calm":
            try:
                self.draw_orb(55, "Press start")
            except Exception:
                pass

    def p_pac(self):
        self.h1(self.t("pac"), "The first minutes and hours matter. Go one step at a time.")
        row = ctk.CTkFrame(self.main, fg_color="transparent")
        row.pack(fill="x", padx=34)
        steps = [("Pause", "Stop scrolling. Do not reply, delete accounts or share the image. Breathe out slowly. Put your phone down for a few minutes."),
                 ("Awareness", "Name what happened, what you saw and how you feel. \"I feel scared and ashamed\" is allowed. None of this is your fault."),
                 ("Choice", "Pick one next step: tell someone you trust, save evidence, report to the platform, or call 109 or 999. You do not have to do everything today.")]
        for i, (h, b) in enumerate(steps):
            c = ctk.CTkFrame(row, fg_color=WHITE, border_width=1, border_color=LINE, corner_radius=14)
            c.grid(row=0, column=i, padx=6, pady=6, sticky="nsew")
            self.label(c, h, 19, True, SAGE_D, wrap=210).pack(anchor="w", padx=16, pady=(16, 4))
            self.label(c, b, 14, color="#34464a", wrap=210).pack(anchor="w", padx=16, pady=(0, 16))
        row.grid_columnconfigure((0, 1, 2), weight=1)
        r2 = ctk.CTkFrame(self.main, fg_color="transparent")
        r2.pack(anchor="w", padx=40, pady=14)
        self.button(r2, "Save evidence", lambda: self.show("evidence")).pack(side="left", padx=(0, 8))
        self.button(r2, "See help numbers", lambda: self.show("help"), "soft").pack(side="left")

    def p_help(self):
        self.h1(self.t("help"), "Free or low-cost help in Bangladesh. If you are in danger, call 999.")
        for name, num, desc in HELP:
            c = self.card()
            inner = ctk.CTkFrame(c, fg_color="transparent")
            inner.pack(fill="x", padx=20, pady=12)
            left = ctk.CTkFrame(inner, fg_color="transparent")
            left.pack(side="left")
            self.label(left, name, 15, True, INK, wrap=470).pack(anchor="w")
            self.label(left, desc, 14, color=SOFT, wrap=470).pack(anchor="w")
            b = self.button(inner, "Copy", None, "soft", width=70)
            b.configure(command=lambda n=num, b=b: self.copy(n, b))
            b.pack(side="right")
            self.label(inner, num, 18, True, ALERT, wrap=0).pack(side="right", padx=14)
        self.note("Verify every number with the official source before release. Last checked: not yet verified.")

    def p_near(self):
        self.h1(self.t("near"), "Places in Dhaka where you can get care, legal help or protection.")
        for t_, b_ in NEAR:
            self.card(t_, b_)
        self.note("Still being added and verified: the police station and ambulance nearest BUBT, and NGOs such as BLAST, Bangladesh National Woman Lawyers' Association, Naripokkho and Bangladesh Mahila Parishad.")

    def p_learn(self):
        self.h1(self.t("learn"), "Plain-language lessons. Short and calm.")
        for title, body in LEARN:
            c = self.card()
            lab = self.label(c, body, 15, color="#34464a", wrap=WRAP - 40)
            btn = ctk.CTkButton(c, text="▸  " + title, anchor="w", fg_color="transparent", hover_color=SAGE_L,
                                text_color=INK, font=self.font(16, True), height=44)
            btn.configure(command=lambda l=lab, b=btn, t_=title: self.toggle(l, b, t_))
            btn.pack(fill="x", padx=8, pady=4)

    def toggle(self, lab, btn, title):
        if lab.winfo_ismapped():
            lab.pack_forget()
            btn.configure(text="▸  " + title)
        else:
            lab.pack(anchor="w", padx=20, pady=(0, 14))
            btn.configure(text="▾  " + title)

    def toast(self, text):
        t = ctk.CTkLabel(self, text="  " + text + "  ", fg_color=INK, text_color=WHITE, corner_radius=10, height=40, font=self.font(14, True))
        t.place(relx=0.58, rely=0.94, anchor="center")
        self.after(2800, t.destroy)

    def p_evidence(self):
        self.h1(self.t("evidence"), "Private notes and screenshots of what happened. They stay on this device. Nothing is uploaded.")
        c = self.card()
        self.pending = []
        self.e_date = self.entry(c, "Date (YYYY-MM-DD)")
        self.e_plat = self.entry(c, "Platform (Facebook, Instagram, Messenger...)")
        self.label(c, "Link or what happened", 14, True).pack(anchor="w", padx=20, pady=(8, 2))
        self.e_note = ctk.CTkTextbox(c, height=90, border_width=1, border_color="#b9c9c6", fg_color=WHITE, font=self.font(15))
        self.e_note.pack(fill="x", padx=20)
        self.label(c, "Screenshots (optional)", 14, True).pack(anchor="w", padx=20, pady=(12, 2))
        ir = ctk.CTkFrame(c, fg_color="transparent")
        ir.pack(anchor="w", padx=20)
        self.button(ir, "Add screenshots", self.pick_imgs, "soft").pack(side="left")
        self.pend_lbl = self.label(ir, "No images added", 14, color=SOFT, wrap=400)
        self.pend_lbl.pack(side="left", padx=12)
        row = ctk.CTkFrame(c, fg_color="transparent")
        row.pack(anchor="w", padx=20, pady=16)
        self.button(row, "Save note", self.add_ev).pack(side="left", padx=(0, 8))
        self.button(row, "Export as text", self.export_ev, "soft").pack(side="left", padx=(0, 8))
        self.button(row, "Export as PDF", self.export_ev_pdf, "soft").pack(side="left")
        self.ev_box = ctk.CTkFrame(self.main, fg_color="transparent")
        self.ev_box.pack(fill="x")
        self.draw_ev()
        self.note(f"Screenshots are copied to this device only, in {EVDIR}. If you want to show them to police, ask a trusted adult to help.")

    def entry(self, parent, title):
        self.label(parent, title, 14, True).pack(anchor="w", padx=20, pady=(8, 2))
        e = ctk.CTkEntry(parent, height=36, border_color="#b9c9c6", fg_color=WHITE, font=self.font(15))
        e.pack(fill="x", padx=20)
        return e

    def pick_imgs(self):
        files = filedialog.askopenfilenames(title="Choose screenshots", filetypes=[("Images", "*.png *.jpg *.jpeg *.webp *.bmp")])
        self.pending += list(files)
        self.pend_lbl.configure(text=f"{len(self.pending)} image(s) ready to save" if self.pending else "No images added")

    def draw_ev(self):
        for w in self.ev_box.winfo_children():
            w.destroy()
        self._thumbs = []
        evs = self.data.get("ev", [])
        if not evs:
            self.label(self.ev_box, "No notes yet. Add one above when you are ready.", 14, color=SOFT).pack(anchor="w", padx=40, pady=8)
        for i, e in enumerate(evs):
            c = self.card(parent=self.ev_box)
            c.pack(fill="x", padx=40, pady=5)
            self.label(c, f"{e.get('p') or 'Platform not set'}   {e.get('d', '')}", 15, True, INK, wrap=560).pack(anchor="w", padx=20, pady=(12, 0))
            if e.get("n"):
                self.label(c, e["n"], 14, wrap=560).pack(anchor="w", padx=20, pady=(2, 8))
            if e.get("img"):
                tr = ctk.CTkFrame(c, fg_color="transparent")
                tr.pack(anchor="w", padx=20, pady=(4, 8))
                for name in e["img"]:
                    try:
                        im = Image.open(EVDIR / name)
                        im.thumbnail((150, 110))
                        ci = ctk.CTkImage(light_image=im, size=im.size)
                    except Exception:
                        continue
                    self._thumbs.append(ci)
                    lb = ctk.CTkLabel(tr, image=ci, text="", cursor="hand2")
                    lb.pack(side="left", padx=(0, 8))
                    lb.bind("<Button-1>", lambda ev, p=EVDIR / name: webbrowser.open(p.as_uri()))
            ctk.CTkFrame(c, fg_color="transparent", height=6).pack()
            self.button(c, "Delete", lambda i=i: self.del_ev(i), "soft", width=80).place(relx=1.0, x=-16, y=14, anchor="ne")

    def add_ev(self):
        n = self.e_note.get("1.0", "end").strip()
        if not n and not self.pending:
            self.e_note.focus()
            return
        names = []
        EVDIR.mkdir(parents=True, exist_ok=True)
        for p in self.pending:
            dest = EVDIR / f"{uuid.uuid4().hex[:10]}{Path(p).suffix.lower()}"
            shutil.copy2(p, dest)
            names.append(dest.name)
        self.data.setdefault("ev", []).insert(0, dict(d=self.e_date.get().strip(), p=self.e_plat.get().strip(), n=n, img=names))
        self.save()
        self.show("evidence")
        self.toast("Note saved on this device")

    def del_ev(self, i):
        for name in self.data["ev"][i].get("img", []):
            (EVDIR / name).unlink(missing_ok=True)
        self.data["ev"].pop(i)
        self.save()
        self.draw_ev()

    def export_ev(self):
        f = filedialog.asksaveasfilename(defaultextension=".txt", initialfile="evidence-notes.txt")
        if f:
            Path(f).write_text("\n\n".join(f"{e['d']} | {e['p']}\n{e.get('n', '')}" + "".join(f"\n[screenshot: {x}]" for x in e.get("img", []))
                                           for e in self.data.get("ev", [])), encoding="utf-8")
            self.toast("Text file saved")

    def export_ev_pdf(self):
        f = filedialog.asksaveasfilename(defaultextension=".pdf", initialfile="evidence-notes.pdf")
        if f:
            evidence_pdf(f, self.data.get("ev", []), EVDIR)
            self.toast("PDF saved")

    def p_act(self):
        self.h1(self.t("act"), "Small things that help you, and help a friend.")
        self.h2("Support a friend: Look, Listen, Link")
        self.card("Look", "Notice if they seem scared, withdrawn or are skipping class. Check the place is safe and private.")
        self.card("Listen", "Let them talk. Say \"I believe you\" and \"It is not your fault\". Do not ask why they sent a photo, and do not ask to see it.")
        self.card("Link", "Offer to sit with them while they call 109 or reach a counsellor. Do not forward anything.")
        self.h2("Care for yourself")
        self.card(body="- Drink water and eat something, even a little.\n- Take a short walk or step outside for fresh air.\n- Message one person you trust: \"I am having a hard time. Can you stay with me?\"\n- Remind yourself: what someone did to you says nothing true about you.")

    def p_toolkit(self):
        self.h1(self.t("toolkit"), "The full psychosocial toolkit (13 sections), built into the app. Read it here, or save it as a PDF to print and share.")
        c = self.card()
        self.label(c, "Save and share", 16, True, INK).pack(anchor="w", padx=20, pady=(14, 8))
        row = ctk.CTkFrame(c, fg_color="transparent")
        row.pack(anchor="w", padx=20, pady=(0, 16))
        self.button(row, "Download toolkit (PDF)", self.save_toolkit).pack(side="left", padx=(0, 8))
        self.button(row, "Word (.docx)", self.save_toolkit_docx, "soft").pack(side="left", padx=(0, 8))
        self.button(row, "Posters (PNG)", self.save_posters, "soft").pack(side="left", padx=(0, 8))
        self.button(row, "Quick-help pamphlet (PDF)", self.save_pamphlet, "soft").pack(side="left")
        self.h2("Chapters")
        for i, (title, subs) in enumerate(TOOLKIT, 1):
            c = self.card()
            body = ctk.CTkFrame(c, fg_color="transparent")
            for h, tx in subs:
                if h:
                    self.label(body, h, 16, True, SAGE_D, wrap=WRAP - 60).pack(anchor="w", padx=20, pady=(12, 0))
                self.label(body, tx, 15, color="#34464a", wrap=WRAP - 60).pack(anchor="w", padx=20, pady=(2, 6))
            btn = ctk.CTkButton(c, text=f"▸  {title}", anchor="w", fg_color="transparent", hover_color=SAGE_L,
                                text_color=INK, font=self.font(16, True), height=46)
            btn.configure(command=lambda b=body, bt=btn, t_=title: self.toggle(b, bt, t_))
            btn.pack(fill="x", padx=8, pady=4)
        self.note("Peer education, not therapy. A mental health practitioner and a language editor must review this text before release.")

    def save_toolkit(self):
        self.copy_asset("MindOverAI-Psychosocial-Toolkit.pdf", ".pdf", "Toolkit PDF saved")

    def save_toolkit_docx(self):
        self.copy_asset("MindOverAI-Psychosocial-Toolkit.docx", ".docx", "Toolkit Word file saved")

    def copy_asset(self, name, ext, done):
        """Copy the real, designed toolkit file that ships with the app to a place the user chooses."""
        src = ASSETS / name
        f = filedialog.asksaveasfilename(defaultextension=ext, initialfile=name, title="Save the toolkit")
        if not f:
            return
        if src.exists():
            shutil.copyfile(src, f)
        elif ext == ".pdf":
            toolkit_pdf(f, HELP)  # fallback if the designed file is missing
        else:
            self.toast("Toolkit file not found in the assets folder")
            return
        self.toast(done)

    def save_pamphlet(self):
        f = filedialog.asksaveasfilename(defaultextension=".pdf", initialfile="MindOverAI-quick-help.pdf")
        if f:
            pamphlet_pdf(f, HELP)
            self.toast("Pamphlet saved")

    def save_posters(self):
        d = filedialog.askdirectory(title="Choose a folder for the posters")
        if d:
            self.toast(f"{save_posters(d)} posters saved")

    def p_laws(self):
        self.h1(self.t("laws"), "The laws that may protect you. This is not legal advice.")
        for t_, b_ in LAWS:
            self.card(t_, b_)
        self.note("Laws change. A legal professional should check this page before release.")


if __name__ == "__main__":
    App().mainloop()
