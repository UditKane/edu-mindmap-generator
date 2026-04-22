import os
import re
import tempfile
from urllib.parse import urlparse, parse_qs
import google.generativeai as g
import requests
import tkinter
from tkinter import ttk, messagebox, Scrollbar
import math
import random

PDF_LINKS = {
    1:  "https://drive.google.com/file/d/19l5x_2oMgmUq3ZHrJEr0lY1EocVaz9Sz/view?usp=sharing",
    2:  "https://drive.google.com/file/d/1xMyA3n7-tYV91QNmyjCs1b_Mm-avbOYD/view?usp=sharing",
    3:  "https://drive.google.com/file/d/17zuirlaIyq6YpRW4ddthVp5-m_2r7v9S/view?usp=sharing",
    4:  "https://drive.google.com/file/d/1y-CYrJMP76vo2N_-sanfgxtmiCOw1h8j/view?usp=sharing",
    5:  "https://drive.google.com/file/d/1Xh46KHVpRCa-NUZ16HIJL8aZcyzDh6os/view?usp=sharing",
    6:  "https://drive.google.com/file/d/1GF8VupdfSy-3tV50q7F-1JTOjotWgDEU/view?usp=sharing",
    7:  "https://drive.google.com/file/d/1h8B-x0qIGM7RrOTUa3hVmXrvU4_8eS8S/view?usp=sharing",
    8:  "https://drive.google.com/file/d/1bI6TP0U4q1QwZshq6NOdwnPTxE79VB3K/view?usp=sharing",
    9:  "https://drive.google.com/file/d/1Y2trl1K0biE8key0ZDo0FTftrOZ_aPAv/view?usp=sharing",
    10: "https://drive.google.com/file/d/1YzJUNWm-0wHAi8K74v5MY30G14_vaHMr/view?usp=sharing",
    11: "https://drive.google.com/file/d/17ZSBfx-xlYTOpGteVgAUbrmdkwaIW7Ak/view?usp=sharing",
    12: "https://drive.google.com/file/d/1CpX5iivJn82JWasLFBYpQ4pE_yqmalHx/view?usp=sharing",
    13: "https://drive.google.com/file/d/1CpX5iivJn82JWasLFBYpQ4pE_yqmalHx/view?usp=sharing",
    14: "https://drive.google.com/file/d/1pGHqlVYE2Qhea49zbPxFSrOMy4Fqj3RE/view?usp=sharing",
    15: "https://drive.google.com/file/d/1nTh0CN8XqGf_Cv8efNu8mOeCbLd2n0Nr/view?usp=sharing",
    16: "https://drive.google.com/file/d/1mRYzvJSqwPZmPVE-ga9odcyvWn-brV-X/view?usp=sharing",
    17: "https://drive.google.com/file/d/1Eo5wrolnwldZYQg925luQKgy0I_9Z9oO/view?usp=sharing",
    18: "https://drive.google.com/file/d/13YAVGQXOHHMFXVF-S00axmrSGttmbWBk/view?usp=sharing",
    19: "https://drive.google.com/file/d/1nG7fS6VCDWPuLDOBkVkQlg86OnMNIqG0/view?usp=sharing",
    20: "https://drive.google.com/file/d/1evCtFncWs6eRXXQMhw_4g6zy2RscrKdg/view?usp=sharing",
    21: "https://drive.google.com/file/d/1maSGNySYvwT9d41ZhZvCOuCdBSrxOYpX/view?usp=sharing",
    22: "https://drive.google.com/file/d/1EbK3ekz1GWs6-Iu8DLJs4Tz_03VDFzGx/view?usp=sharing",
    23: "https://drive.google.com/file/d/1cVeEC0Gy4GQ03J9d9wVal-824dls8w1b/view?usp=sharing",
    24: "https://drive.google.com/file/d/1F5ibEXe7mlNZIbH4wuYAZ5Te5yvnEiSz/view?usp=sharing",
    25: "https://drive.google.com/file/d/1koJ5xWvfQ3jwCOu3-ij_NtsGB6qeqFI_/view?usp=sharing",
    26: "https://drive.google.com/file/d/1I_zQEuXHckzg9UT7JXdWbiwACp9kYEYq/view?usp=sharing",
    27: "https://drive.google.com/file/d/1gGD1r4S1TN5KYX4XUjShS6LwWi4VbxTB/view?usp=sharing",
    28: "https://drive.google.com/file/d/1pspwNUoR2yzx7G9qfq17n9tPwqWC7V_A/view?usp=sharing",
    29: "https://drive.google.com/file/d/1sMc1ru0_HZyCoRDtsfLi7MivaXCmcaMf/view?usp=sharing",
    30: "https://drive.google.com/file/d/1qnZldD6zPE_Wdt-JrhE_RaNzbBmGvLFX/view?usp=sharing",
    31: "https://drive.google.com/file/d/1ryPlkLVYWb-JU4ze2sjXM1B2CUiBX3vI/view?usp=sharing",
    32: "https://drive.google.com/file/d/1DXghIokJetGnaXyGE0jr_zojJU5OzxAD/view?usp=sharing",
    33: "https://drive.google.com/file/d/15kLDkrrFNimg2aBW6HROLFsUEsnC0TfE/view?usp=sharing",
    34: "https://drive.google.com/file/d/13hd8nAEnNhBfUIvrW40gM2v0XWaLAGDe/view?usp=sharing",
    35: "https://drive.google.com/file/d/1-J2kP_za5R51gD3uzeX5WuQ-U3amHTz0/view?usp=sharing",
    36: "https://drive.google.com/file/d/1n0DdU4b4JVyviEAUDf-ohnsOCIhSLFhe/view?usp=sharing",
    37: "https://drive.google.com/file/d/14qBUlne7IVsVKmJT7K1cT-2FuRHn0W7B/view?usp=sharing",
}

# Chapter list stays local in Python, no SQL needed.
CHAPTERS = [
    (1, 'Chemistry', 'Solutions'),
    (2, 'Chemistry', 'Electrochemistry'),
    (3, 'Chemistry', 'Chemical Kinetics'),
    (4, 'Chemistry', 'The d and f block elements'),
    (5, 'Chemistry', 'Coordination Compounds'),
    (6, 'Chemistry', 'Haloalkanes and Haloarenes'),
    (7, 'Chemistry', 'Alcohols, Phenols and Ethers'),
    (8, 'Chemistry', 'Aldehydes, Ketones and Carboxylic acids'),
    (9, 'Chemistry', 'Amines'),
    (10, 'Chemistry', 'Biomolecules'),
    (11, 'Physics', 'Electric charges and fields'),
    (12, 'Physics', 'Electrostatic potential and capacitance'),
    (13, 'Physics', 'Current electricity'),
    (14, 'Physics', 'Moving charges and magnetism'),
    (15, 'Physics', 'Magnetism and matter'),
    (16, 'Physics', 'Electromagnetic induction'),
    (17, 'Physics', 'Alternating current'),
    (18, 'Physics', 'Electromagnetic waves'),
    (19, 'Physics', 'Ray optics and optical instruments'),
    (20, 'Physics', 'Wave optics'),
    (21, 'Physics', 'Dual nature of radiation and matter'),
    (22, 'Physics', 'Atoms'),
    (23, 'Physics', 'Nuclei'),
    (24, 'Physics', 'Semiconductors electronics'),
    (25, 'Maths', 'Relations and Functions'),
    (26, 'Maths', 'Inverse trignometric functions'),
    (27, 'Maths', 'Matrices'),
    (28, 'Maths', 'Determinants'),
    (29, 'Maths', 'Continuity and differentiability'),
    (30, 'Maths', 'Application of derivatives'),
    (31, 'Maths', 'Integrals'),
    (32, 'Maths', 'Application of integrals'),
    (33, 'Maths', 'Differential equations'),
    (34, 'Maths', 'Vector algebra'),
    (35, 'Maths', 'Three dimensional geometry'),
    (36, 'Maths', 'Linear Programming'),
    (37, 'Maths', 'Probability'),
]


def extract_drive_file_id(url: str) -> str | None:
    """Try to extract the file ID from a Google Drive link."""
    if not url:
        return None

    patterns = [
        r"/file/d/([a-zA-Z0-9_-]+)",
        r"[?&]id=([a-zA-Z0-9_-]+)",
        r"/d/([a-zA-Z0-9_-]+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def to_direct_download_url(url: str) -> str:
    """Convert common Google Drive share links into a direct download URL."""
    file_id = extract_drive_file_id(url)
    if file_id:
        return f"https://drive.google.com/uc?export=download&id={file_id}"
    return url


def download_pdf_to_temp(url: str) -> str:
    """Download PDF into a temporary file and return the local path."""
    direct_url = to_direct_download_url(url)
    session = requests.Session()

    response = session.get(direct_url, stream=True, timeout=60)
    response.raise_for_status()

    # Google Drive sometimes returns a confirmation page for larger files.
    # This handles the common confirm-token flow.
    if "text/html" in response.headers.get("Content-Type", "").lower():
        text = response.text
        token_match = re.search(r'confirm=([0-9A-Za-z_]+)', text)
        if token_match:
            confirm_token = token_match.group(1)
            parsed = urlparse(direct_url)
            qs = parse_qs(parsed.query)
            file_id = qs.get("id", [None])[0]
            if file_id:
                confirm_url = f"https://drive.google.com/uc?export=download&confirm={confirm_token}&id={file_id}"
                response = session.get(confirm_url, stream=True, timeout=60)
                response.raise_for_status()

    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    try:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                tmp.write(chunk)
        tmp.close()
        return tmp.name
    except Exception:
        tmp.close()
        try:
            os.unlink(tmp.name)
        except OSError:
            pass
        raise


def A():
    # Configure AI
    g.configure(api_key="YOUR_GEMINI_API_KEY_HERE")
    model = g.GenerativeModel('gemini-2.5-flash')

    rows = []

    root = tkinter.Tk()
    root.title("Mindmap Generator")
    root.geometry("1200x600")
    root.configure(bg="#f0f0f5")
    root.resizable(True, True)

    style = ttk.Style()
    try:
        style.theme_use('clam')
    except Exception:
        pass

    style.configure("Treeview",
                    background="#ffffff",
                    foreground="#000000",
                    rowheight=28,
                    fieldbackground="#e0e0e0",
                    font=("Segoe UI", 11))
    style.configure("Treeview.Heading",
                    font=("Segoe UI", 12, "bold"),
                    background="#4a7abc",
                    foreground="white")
    style.map('Treeview', background=[('selected', '#347083')],
              foreground=[('selected', 'white')])
    style.configure("TButton", font=("Segoe UI", 10), padding=6)

    top_frame = ttk.Frame(root, padding=(10, 10))
    top_frame.pack(side="top", fill="x")

    ttk.Label(top_frame, text="Subject:", font=("Segoe UI", 11)).pack(side="left", padx=5)
    subject_var = tkinter.StringVar()
    subject_box = ttk.Combobox(top_frame, textvariable=subject_var, state="readonly", width=18)
    subject_box.pack(side="left", padx=6)

    ttk.Label(top_frame, text="Search Chapter:", font=("Segoe UI", 11)).pack(side="left", padx=5)
    search_var = tkinter.StringVar()
    search_entry = ttk.Entry(top_frame, textvariable=search_var, width=30, font=("Segoe UI", 11))
    search_entry.pack(side="left", padx=6)

    columns = ("SNo", "Subject", "Chapter")
    tree = ttk.Treeview(root, columns=columns, show="headings")
    tree.heading("SNo", text="S.No")
    tree.heading("Subject", text="Subject")
    tree.heading("Chapter", text="Chapter Name")
    tree.column("SNo", width=60, anchor="center")
    tree.column("Subject", width=150, anchor="w")
    tree.column("Chapter", width=500, anchor="w")
    tree.pack(side="left", fill="both", expand=True, padx=10, pady=10)

    scrollbar = ttk.Scrollbar(tree, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    detail_frame = ttk.Frame(root, padding=10)
    detail_frame.pack(side="top", fill="x")

    ttk.Label(detail_frame, text="Selected Chapter Details", font=("Segoe UI", 12, "bold")).pack(anchor="w")
    sno_var = tkinter.StringVar()
    subj_var = tkinter.StringVar()
    chap_var = tkinter.StringVar()

    ttk.Label(detail_frame, text="S.No:", font=("Segoe UI", 11)).pack(anchor="w")
    ttk.Label(detail_frame, textvariable=sno_var, font=("Segoe UI", 11)).pack(anchor="w")
    ttk.Label(detail_frame, text="Subject:", font=("Segoe UI", 11)).pack(anchor="w")
    ttk.Label(detail_frame, textvariable=subj_var, font=("Segoe UI", 11)).pack(anchor="w")
    ttk.Label(detail_frame, text="Chapter:", font=("Segoe UI", 11)).pack(anchor="w")
    ttk.Label(detail_frame, textvariable=chap_var, font=("Segoe UI", 11), wraplength=500).pack(anchor="w")

    def show_in_table(data):
        for i in tree.get_children():
            tree.delete(i)
        for row in data:
            tree.insert("", "end", values=row)

    def update_subjects():
        subjects = sorted(set(row[1] for row in rows))
        subject_box["values"] = ["All"] + subjects
        subject_var.set("All")

    def filter_data(*args):
        subject = subject_var.get()
        keyword = search_var.get().lower()
        filtered = []
        for row in rows:
            if subject != "All" and row[1] != subject:
                continue
            if keyword not in row[2].lower():
                continue
            filtered.append(row)
        show_in_table(filtered)

    def load_data():
        global rows
        rows = CHAPTERS
        update_subjects()
        show_in_table(rows)

    def on_row_select(event):
        selected = tree.focus()
        if not selected:
            return
        data = tree.item(selected)["values"]
        sno_var.set(data[0])
        subj_var.set(data[1])
        chap_var.set(data[2])

    def reading_content(text_lines):
        d = {}
        cur = None
        buf = []
        for i in text_lines:
            if not i.strip():
                if buf:
                    buf.append('\n')
                continue
            if i and i[0].isdigit() and '.' in i[:4]:
                if cur:
                    d[cur] = ''.join(buf).rstrip('\n')
                cur = i.strip()
                buf = []
            else:
                buf.append(i)
        if cur:
            d[cur] = ''.join(buf).rstrip('\n')
        else:
            d['notes'] = ''.join(buf).rstrip('\n')
        return list(d.items())

    def generate_mindmap_for_sno(sno_value):
        sno_int = int(sno_value)
        rec = next((row for row in CHAPTERS if row[0] == sno_int), None)
        if not rec:
            raise ValueError("Selected chapter not found.")

        c_name = rec[2]
        file_link = PDF_LINKS.get(sno_int, "").strip()
        if not file_link:
            raise ValueError(f"No PDF link added for chapter {sno_int} - {c_name}")

        temp_pdf = None
        try:
            temp_pdf = download_pdf_to_temp(file_link)
            uploaded = g.upload_file(temp_pdf)
            prompt = [
                'Summarize this chapter in very short notes form(headings should be listed in numeric pointers):',
                uploaded
            ]
            r = model.generate_content(prompt)
            output_text = getattr(r, "text", str(r))
            lines = output_text.splitlines(keepends=True)
            topics = reading_content(lines)
            return c_name, topics
        finally:
            if temp_pdf and os.path.exists(temp_pdf):
                try:
                    os.remove(temp_pdf)
                except OSError:
                    pass

    def show_mindmap_window(c_name, topics):
        top = tkinter.Toplevel(root)
        top.title("Mind Map - " + str(c_name))
        main_frame = tkinter.Frame(top)
        main_frame.pack(fill=tkinter.BOTH, expand=True)
        vbar = Scrollbar(main_frame, orient=tkinter.VERTICAL)
        hbar = Scrollbar(main_frame, orient=tkinter.HORIZONTAL)
        canvas = tkinter.Canvas(main_frame, width=1000, height=1000, bg="#f9fbff",
                                yscrollcommand=vbar.set, xscrollcommand=hbar.set)
        canvas.pack(side=tkinter.LEFT, fill=tkinter.BOTH, expand=True)
        vbar.config(command=canvas.yview)
        hbar.config(command=canvas.xview)
        vbar.pack(side=tkinter.RIGHT, fill=tkinter.Y)
        hbar.pack(side=tkinter.BOTTOM, fill=tkinter.X)

        cx, cy = 500, 500
        center_radius = 60
        canvas.create_oval(cx-80, cy-40, cx+80, cy+40, fill="#ffb6c1", outline="black", width=2)
        canvas.create_text(cx, cy, text=c_name, font=("Arial Rounded MT Bold", 13))
        n = len(topics)
        r = 1000
        colors = ["#a8d8ea", "#aa96da", "#fcbad3", "#fce38a", "#b0efeb", "#ffaaa5", "#ffd3b6", "#dcedc1"]
        min_x, min_y = cx, cy
        max_x, max_y = cx, cy

        if n == 0:
            canvas.create_text(cx, cy+100, text="No topics found!", fill="red", font=("Arial", 10, "italic"))
        else:
            for i, (heading, content) in enumerate(topics):
                angle = 2 * math.pi * i / n
                x0 = cx + center_radius * math.cos(angle)
                y0 = cy + center_radius * math.sin(angle)
                x = cx + r * math.cos(angle)
                y = cy + r * math.sin(angle)
                canvas.create_line(x0, y0, x, y, width=2, fill="#555")
                color = random.choice(colors)
                full_text = f"  {heading}\n\n  {content.strip()}"
                text_id = canvas.create_text(x, y, text=full_text, width=380, justify=tkinter.LEFT,
                                             anchor=tkinter.NW, font=("Calibri", 10), fill="#222")
                bbox = canvas.bbox(text_id)
                if bbox:
                    x1, y1, x2, y2 = bbox
                else:
                    x1 = y1 = x2 = y2 = 0
                padding = 20
                dw = (x2 - x1) / 2 + padding
                dh = (y2 - y1) / 2 + padding
                canvas.create_rectangle(x - dw, y - dh, x + dw, y + dh,
                                        fill=color, outline="black", width=2, tags="bg")
                canvas.coords(text_id, x - (x2 - x1) / 2, y - (y2 - y1) / 2)
                canvas.tag_raise(text_id)
                min_x = min(min_x, x - dw)
                max_x = max(max_x, x + dw)
                min_y = min(min_y, y - dh)
                max_y = max(max_y, y + dh)

        scroll_padding = 50
        scroll_region = (min_x - scroll_padding, min_y - scroll_padding,
                         max_x + scroll_padding, max_y + scroll_padding)
        canvas.config(scrollregion=scroll_region)

    def on_generate_button():
        sno = sno_var.get()
        if not sno:
            messagebox.showwarning("No Chapter Selected", "Please select a chapter first.")
            return
        try:
            c_name, topics = generate_mindmap_for_sno(sno)
            show_mindmap_window(c_name, topics)
        except Exception as e:
            messagebox.showerror("Mindmap Error", f"Can't generate mindmap.\n\n{e}")

    ttk.Button(detail_frame, text="Generate Mindmap", command=on_generate_button).pack(anchor="center", pady=10)
    subject_box.bind("<<ComboboxSelected>>", filter_data)
    search_entry.bind("<KeyRelease>", filter_data)
    tree.bind("<<TreeviewSelect>>", on_row_select)

    load_data()
    root.mainloop()


A()
