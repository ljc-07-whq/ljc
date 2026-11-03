import cairosvg, os
GREEN = "#0E3B33"
GOLD = "#B8934A"

os.makedirs("/workspace/logo/variants", exist_ok=True)

# ---------- A: 简册 / bamboo-slip pages inside a seal ----------
A = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
<rect x="24" y="24" width="192" height="192" fill="none" stroke="{GREEN}" stroke-width="8"/>
<g fill="{GREEN}">
<rect x="66" y="112" width="18" height="72"/>
<rect x="96" y="92" width="18" height="92"/>
<rect x="126" y="72" width="18" height="112"/>
</g>
<rect x="156" y="52" width="18" height="132" fill="{GOLD}"/>
<rect x="54" y="132" width="132" height="8" fill="{GREEN}"/>
<rect x="150" y="40" width="30" height="8" fill="none"/>
</svg>'''

# ---------- B: solid seal with folded page corner ----------
B = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
<rect x="24" y="24" width="192" height="192" rx="6" fill="{GREEN}"/>
<path d="M216 216 L216 150 L150 216 Z" fill="#FFFFFF"/>
<path d="M180 216 L216 180" stroke="#FFFFFF" stroke-width="12"/>
<path d="M158 216 L216 158" stroke="#FFFFFF" stroke-width="12"/>
<rect x="188" y="24" width="28" height="28" fill="{GOLD}"/>
</svg>'''

# ---------- C: nested page folds / chevrons + open seal ----------
C = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
<g fill="none" stroke="{GREEN}" stroke-width="11" stroke-linejoin="miter">
<path d="M24 24 L24 216 L216 216 L216 24 L136 24"/>
<path d="M120 48 L44 124 L44 156"/>
<path d="M120 48 L196 124 L196 156"/>
<path d="M120 92 L72 140"/>
<path d="M120 92 L168 140"/>
<path d="M120 136 L96 160"/>
<path d="M120 136 L144 160"/>
<path d="M120 48 L120 200"/>
</g>
<rect x="106" y="24" width="28" height="28" fill="{GOLD}"/>
</svg>'''

for name, svg in [("a_slips", A), ("b_fold", B), ("c_chevron", C)]:
    with open(f"/workspace/logo/variants/{name}.svg", "w") as f:
        f.write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f"/workspace/logo/variants/{name}.png",
                     output_width=900, output_height=900, background_color="white")
print("done")
