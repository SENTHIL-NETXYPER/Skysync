import os
import json
import re
import csv
import zipfile
import subprocess
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE_DIR = r"d:\THAT I CAN\senthil"
os.chdir(BASE_DIR)

emp = {
    "employee_id": "SKY065",
    "name": "Divyadharshini S",
    "email": "",
    "role": "Cloud Computing",
    "duration": "1 Month",
    "start_date": "-",
    "end_date": "-",
    "issue_date": "-",
    "cert_code": "SD65-K8VR"
}

# 1. Generate verification page HTML
html_content = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <title>Verified: {emp['name']} | SkySyncLab</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background-color: #ffffff;
      background-image: 
        radial-gradient(circle at 10% 15%, rgba(219, 234, 254, 0.6) 0%, transparent 40%),
        radial-gradient(circle at 90% 10%, rgba(191, 219, 254, 0.45) 0%, transparent 35%);
      color: #0f172a;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .top-nav {{
      padding: 16px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      max-width: 900px;
      margin: 0 auto;
      width: 100%;
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 10px;
      text-decoration: none;
      color: #0f2746;
      font-weight: 700;
      font-size: 18px;
    }}
    .brand img {{
      width: 30px;
      height: 30px;
      object-fit: contain;
    }}
    .nav-actions {{
      display: flex;
      align-items: center;
      gap: 16px;
    }}
    .nav-actions a {{
      font-size: 13.5px;
      font-weight: 600;
      color: #2563eb;
      text-decoration: none;
    }}
    .nav-actions a:hover {{
      text-decoration: underline;
    }}
    main {{
      max-width: 900px;
      margin: 16px auto 40px;
      padding: 0 20px;
      width: 100%;
    }}

    /* Verified Green Status Banner */
    .status-banner {{
      background: #ecfdf5;
      border: 1px solid #a7f3d0;
      border-radius: 16px;
      padding: 16px 20px;
      display: flex;
      align-items: center;
      gap: 14px;
      margin-bottom: 24px;
      box-shadow: 0 4px 12px rgba(16, 185, 129, 0.08);
    }}
    .status-icon {{
      width: 38px;
      height: 38px;
      background: #10b981;
      color: #ffffff;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .status-text h2 {{
      font-size: 16px;
      font-weight: 700;
      color: #065f46;
    }}
    .status-text p {{
      font-size: 13.5px;
      color: #047857;
      margin-top: 2px;
    }}

    /* Main Certificate Card */
    .record-card {{
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 20px;
      padding: 36px 32px;
      box-shadow: 0 10px 30px rgba(15, 39, 70, 0.06);
    }}
    .card-top {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 20px;
      padding-bottom: 24px;
      border-bottom: 1px solid #f1f5f9;
      margin-bottom: 28px;
    }}
    .person-header h1 {{
      font-size: 32px;
      font-weight: 800;
      color: #0b1f3a;
      letter-spacing: -0.02em;
      margin-bottom: 8px;
    }}
    .role-tag {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: #f1f5f9;
      color: #334155;
      padding: 6px 14px;
      border-radius: 8px;
      font-size: 14px;
      font-weight: 600;
    }}
    .qr-badge-block {{
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 6px;
      flex-shrink: 0;
    }}
    .qr-code-img {{
      width: 100px;
      height: 100px;
      border-radius: 10px;
      border: 1px solid #e2e8f0;
      padding: 4px;
      background: #ffffff;
    }}
    .qr-label {{
      font-size: 11px;
      font-weight: 600;
      color: #64748b;
      letter-spacing: 0.04em;
      text-transform: uppercase;
    }}

    /* Balanced 2x2 Data Grid */
    .data-grid {{
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 16px;
      margin-bottom: 24px;
    }}
    .data-box {{
      background: #f8fafc;
      border: 1px solid #f1f5f9;
      border-radius: 12px;
      padding: 14px 18px;
    }}
    .data-k {{
      font-size: 11.5px;
      font-weight: 600;
      color: #64748b;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 4px;
    }}
    .data-v {{
      font-size: 15px;
      font-weight: 700;
      color: #0f172a;
    }}
    .data-v.mono {{
      font-family: 'JetBrains Mono', monospace;
      color: #0284c7;
      font-size: 15px;
    }}

    /* Security Notice */
    .security-box {{
      margin-top: 28px;
      background: #f0fdf4;
      border: 1px solid #bbf7d0;
      border-radius: 14px;
      padding: 16px 20px;
      display: flex;
      align-items: flex-start;
      gap: 12px;
      font-size: 13.5px;
      color: #166534;
      line-height: 1.55;
    }}
    .security-box svg {{
      color: #16a34a;
      flex-shrink: 0;
      margin-top: 2px;
    }}
    .security-box a {{
      color: #15803d;
      font-weight: 600;
      text-decoration: underline;
    }}

    /* Action Buttons */
    .actions-row {{
      display: flex;
      gap: 12px;
      margin-top: 26px;
      flex-wrap: wrap;
    }}
    .btn-action {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-size: 14px;
      font-weight: 600;
      padding: 11px 20px;
      border-radius: 10px;
      text-decoration: none;
      transition: all 0.15s ease;
    }}
    .btn-action.primary {{
      background: #0f2746;
      color: #ffffff;
    }}
    .btn-action.primary:hover {{
      background: #173b6c;
    }}
    .btn-action.secondary {{
      background: #f1f5f9;
      color: #334155;
      border: 1px solid #cbd5e1;
    }}
    .btn-action.secondary:hover {{
      background: #e2e8f0;
      color: #0f172a;
    }}

    /* Footer & Wave */
    .footer-wrapper {{
      width: 100%;
      margin-top: 40px;
    }}
    .wave-svg {{
      display: block;
      width: 100%;
      height: 60px;
    }}
    footer {{
      background-color: #0b1f3a;
      color: #ffffff;
      padding: 22px 24px;
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 32px;
      font-size: 14px;
      font-weight: 500;
      flex-wrap: wrap;
    }}
    footer a {{
      color: #ffffff;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      transition: opacity 0.15s;
    }}
    footer a:hover {{
      opacity: 0.85;
      text-decoration: underline;
    }}
    .footer-sep {{
      color: rgba(255, 255, 255, 0.3);
    }}

    @media (max-width: 650px) {{
      .card-top {{ flex-direction: column; }}
      .data-grid {{ grid-template-columns: 1fr; }}
      .record-card {{ padding: 24px 20px; }}
      .person-header h1 {{ font-size: 26px; }}
      footer {{ flex-direction: column; gap: 12px; text-align: center; }}
      .footer-sep {{ display: none; }}
    }}
  </style>
</head>
<body>

  <!-- Top Simple Brand Nav -->
  <div class="top-nav">
    <a href="https://skysynclab.com" class="brand">
      <img src="/assets/skysync_cloud_emblem.png" alt="SkySyncLab" onerror="this.src='/favicon.svg'">
      <span>SkySyncLab</span>
    </a>
    <div class="nav-actions">
      <a href="/verify/">&larr; Verify Another</a>
      <a href="https://skysynclab.com">Home</a>
    </div>
  </div>

  <main>
    <!-- Verified Green Status Banner -->
    <div class="status-banner">
      <div class="status-icon">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
          <path d="M20 6L9 17l-5-5"/>
        </svg>
      </div>
      <div class="status-text">
        <h2>Certificate Verified &amp; Authentic</h2>
        <p>This official credential was issued by SkySyncLab and validated against internal records.</p>
      </div>
    </div>

    <!-- Main Certificate Card -->
    <div class="record-card">
      <div class="card-top">
        <div class="person-header">
          <h1>{emp['name']}</h1>
          <div class="role-tag">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
            <span>{emp['role']}</span>
          </div>
        </div>
        <div class="qr-badge-block">
          <img src="./qr.png" alt="QR Code" class="qr-code-img" onerror="this.style.display='none'">
          <span class="qr-label">Verified QR</span>
        </div>
      </div>

      <div class="data-grid">
        <div class="data-box">
          <div class="data-k">Employee ID</div>
          <div class="data-v mono">{emp['employee_id']}</div>
        </div>
        <div class="data-box">
          <div class="data-k">Certificate No.</div>
          <div class="data-v mono">{emp['cert_code']}</div>
        </div>
        <div class="data-box">
          <div class="data-k">Duration</div>
          <div class="data-v">{emp['duration']}</div>
        </div>
        <div class="data-box">
          <div class="data-k">Issued By</div>
          <div class="data-v">SkySyncLab, Salem, Tamil Nadu, India</div>
        </div>
      </div>

      <div class="security-box">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
        <div>
          <strong>Official SkySyncLab Record:</strong> Check that the name, role, and duration above match the physical/digital credential you received. For third-party background verification inquiries, write to <a href="mailto:hello@skysynclab.com">hello@skysynclab.com</a>.
        </div>
      </div>

      <div class="actions-row">
        <a href="/verify/" class="btn-action primary">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
          <span>Verify Another Certificate</span>
        </a>
        <a href="https://skysynclab.com" class="btn-action secondary">
          <span>Return to SkySyncLab Home &rarr;</span>
        </a>
      </div>
    </div>
  </main>

  <!-- Footer with Matching Wave -->
  <div class="footer-wrapper">
    <svg class="wave-svg" viewBox="0 0 1440 60" fill="none" preserveAspectRatio="none">
      <path d="M0,32 C320,60 720,10 1440,40 L1440,60 L0,60 Z" fill="#0b1f3a"></path>
    </svg>
    <footer>
      <a href="https://skysynclab.com">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>
        <span>skysynclab.com</span>
      </a>
      <span class="footer-sep">|</span>
      <a href="mailto:hello@skysynclab.com">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
        <span>hello@skysynclab.com</span>
      </a>
      <span class="footer-sep">|</span>
      <a href="tel:8667254699">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
        <span>8667254699</span>
      </a>
    </footer>
  </div>
</body>
</html>
"""

cert_dir = os.path.join("public", "verify", emp["cert_code"])
os.makedirs(cert_dir, exist_ok=True)
with open(os.path.join(cert_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"Created {cert_dir}/index.html")

# 2. Update scripts/generate_qrs.js safely
with open("scripts/generate_qrs.js", "r", encoding="utf-8") as f:
    gen_js = f.read()

m = re.search(r'const employees = (\[[\s\S]*?\]);', gen_js)
if not m:
    raise RuntimeError("Could not find employees array in scripts/generate_qrs.js")

employees_list = json.loads(m.group(1))
# Remove existing SD65-K8VR if re-running, then append right before intern record (or at end)
employees_list = [e for e in employees_list if e.get("cert_code") != emp["cert_code"]]
employees_list.append({
    "employee_id": emp["employee_id"],
    "name": emp["name"],
    "email": emp["email"],
    "role": emp["role"],
    "duration": emp["duration"],
    "start_date": emp["start_date"],
    "end_date": emp["end_date"],
    "issue_date": emp["issue_date"],
    "cert_code": emp["cert_code"]
})

new_gen_js = gen_js[:m.start(1)] + json.dumps(employees_list, indent=2) + gen_js[m.end(1):]
with open("scripts/generate_qrs.js", "w", encoding="utf-8") as f:
    f.write(new_gen_js)
print("Updated scripts/generate_qrs.js")

# 3. Run generate_qrs.js
subprocess.run(["node", "scripts/generate_qrs.js"], check=True)

# 4. Update CSV directories
clean_name = emp["name"].replace(" ", "_").replace(".", "_")
qr_img_filename = f"{emp['employee_id']}_{clean_name}_{emp['cert_code']}.png"

with open("skysynclab_certificate_directory.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    rows = [r for r in reader if r["Certificate No."] != emp["cert_code"]]

rows.append({
    "Employee ID": emp["employee_id"],
    "Full Name": emp["name"],
    "Email Address": emp["email"] or "-",
    "Designation / Role": f"{emp['role']} ({emp['duration']})",
    "Certificate No.": emp["cert_code"],
    "Verification URL": f"https://skysynclab.com/verify/{emp['cert_code']}/",
    "Start Date": emp["start_date"],
    "End Date": emp["end_date"],
    "Issue Date": emp["issue_date"],
    "QR Code Image": qr_img_filename
})

for csv_path in ["skysynclab_certificate_directory.csv", "public/verify/skysynclab_certificate_directory.csv"]:
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Updated {csv_path} ({len(rows)} rows)")

# 5. Update Excel directories
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Certificates"
ws.views.sheetView[0].showGridLines = True
ws.append(fieldnames)

header_fill = PatternFill(start_color="0F2746", end_color="0F2746", fill_type="solid")
header_font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
regular_font = Font(name="Segoe UI", size=10)
bold_font = Font(name="Segoe UI", size=10, bold=True)
mono_font = Font(name="Consolas", size=10, color="0B63C5", bold=True)
link_font = Font(name="Segoe UI", size=10, color="0A66C2", underline="single")
thin_border = Border(
    left=Side(style='thin', color="E2E8F0"),
    right=Side(style='thin', color="E2E8F0"),
    top=Side(style='thin', color="E2E8F0"),
    bottom=Side(style='thin', color="E2E8F0")
)

for col_idx, h in enumerate(fieldnames, start=1):
    c = ws.cell(row=1, column=col_idx)
    c.fill = header_fill
    c.font = header_font
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
ws.row_dimensions[1].height = 28

for row_idx, r in enumerate(rows, start=2):
    ws.row_dimensions[row_idx].height = 22
    for col_idx, col_name in enumerate(fieldnames, start=1):
        cell = ws.cell(row=row_idx, column=col_idx, value=r[col_name])
        cell.border = thin_border
        cell.alignment = Alignment(vertical="center")
        if col_name == "Employee ID":
            cell.font = bold_font
            cell.alignment = Alignment(horizontal="center", vertical="center")
        elif col_name == "Certificate No.":
            cell.font = mono_font
            cell.alignment = Alignment(horizontal="center", vertical="center")
        elif col_name == "Verification URL":
            cell.font = link_font
            cell.hyperlink = r[col_name]
        elif "Date" in col_name:
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.font = regular_font
        else:
            cell.font = regular_font

for col in ws.columns:
    max_len = 0
    col_letter = get_column_letter(col[0].column)
    for cell in col:
        if cell.value:
            max_len = max(max_len, len(str(cell.value)))
    ws.column_dimensions[col_letter].width = max(max_len + 4, 12)

ws.column_dimensions['A'].width = 16
ws.column_dimensions['B'].width = 28
ws.column_dimensions['C'].width = 34
ws.column_dimensions['D'].width = 34
ws.column_dimensions['E'].width = 20
ws.column_dimensions['F'].width = 46
ws.column_dimensions['J'].width = 44

for excel_path in ["skysynclab_certificate_directory.xlsx", "public/verify/skysynclab_certificate_directory.xlsx"]:
    wb.save(excel_path)
    print(f"Saved {excel_path}")

# 6. Update public/verify/index.html lookupMap
with open("public/verify/index.html", "r", encoding="utf-8") as f:
    v_html = f.read()

if '"SD65-K8VR"' not in v_html:
    insert_block = (
        '  "SD65-K8VR": "SD65-K8VR",\n'
        '  "SD65K8VR": "SD65-K8VR",\n'
        '  "SKY065": "SD65-K8VR",\n'
        '  "DIVYADHARSHINI": "SD65-K8VR",\n'
        '  "S.DIVYADHARSHINI": "SD65-K8VR",\n'
        '  "SDIVYADHARSHINI": "SD65-K8VR",\n'
    )
    v_html = v_html.replace('  "AJITH": "AS23-K7PJ",', insert_block + '  "AJITH": "AS23-K7PJ",')
    with open("public/verify/index.html", "w", encoding="utf-8") as f:
        f.write(v_html)
    print("Updated public/verify/index.html lookupMap")

# 7. Update public/verify/qrcodes/index.html with all cards from employees_list
cards_html = []
for e in employees_list:
    c_name = e["name"].replace(" ", "_").replace(".", "_")
    is_intern = e.get("is_intern", False)
    suffix = f"Internship_{e['cert_code']}" if is_intern else e["cert_code"]
    base_file = f"{e['employee_id']}_{c_name}_{suffix}"
    badge_extra = ' style="background: #ecfdf5; border-color: #a7f3d0; color: #065f46;"' if is_intern else ''
    badge_text = f"INTERN {e['employee_id']}" if is_intern else e['employee_id']
    cards_html.append(f"""      <!-- {e['name']} -->
      <div class="qr-card">
        <div>
          <div class="qr-img-wrap">
            <img src="./{base_file}.png" alt="{e['name']} QR">
          </div>
          <div class="emp-name">{e['name']}</div>
          <div class="badges-row">
            <span class="badge-id"{badge_extra}>{badge_text}</span>
            <span class="badge-code">{e['cert_code']}</span>
          </div>
        </div>
        <div>
          <div class="btn-group">
            <a href="./{base_file}.png" download="{e['employee_id']}_{c_name}_QR.png" class="btn-download">&#11015; PNG</a>
            <a href="./{base_file}.svg" download="{e['employee_id']}_{c_name}_QR.svg" class="btn-download">&#11015; SVG</a>
          </div>
          <a href="/verify/{e['cert_code']}/" target="_blank" class="btn-page">View Verification Record &rarr;</a>
        </div>
      </div>""")

with open("public/verify/qrcodes/index.html", "r", encoding="utf-8") as f:
    g_html = f.read()

new_grid = '<div class="grid">\n' + "\n".join(cards_html) + '\n    </div>'
g_html = re.sub(r'<div class="grid">[\s\S]*?</div>\s*</main>', new_grid + '\n  </main>', g_html)
with open("public/verify/qrcodes/index.html", "w", encoding="utf-8") as f:
    f.write(g_html)
print(f"Updated public/verify/qrcodes/index.html with {len(employees_list)} cards")

# 8. Rebuild QR codes ZIP
zip_path = "public/verify/qrcodes/skysynclab_qr_codes.zip"
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
    qr_dir = "public/verify/qrcodes"
    for fname in sorted(os.listdir(qr_dir)):
        if fname.endswith(".png") or fname.endswith(".svg"):
            zipf.write(os.path.join(qr_dir, fname), fname)
print(f"Rebuilt {zip_path} ({os.path.getsize(zip_path)} bytes)")

# 9. Regenerate sitemap.xml
subprocess.run(["python", "scripts/generate_sitemap.py"], check=True)
print("Done!")

