import cairosvg, os
GREEN = "#0E3B33"
GOLD = "#B8934A"

def frame(extra=""):
    return (f'<path d="M28 28 V212 H212 V28 H134" fill="none" stroke="{GREEN}" stroke-width="8"/>'
            f'<path d="M28 28 H106" fill="none" stroke="{GREEN}" stroke-width="8"/>'
            f'<rect x="106" y="24" width="28" height="28" fill="{GOLD}"/>')

# R1: 3 chevrons + spine + baseline, gold keystone
R1 = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
{frame()}
<g fill="none" stroke="{GREEN}" stroke-width="12" stroke-linejoin="miter" stroke-linecap="butt">
<path d="M120 76 L64 132 V162"/>
<path d="M120 76 L176 132 V162"/>
<path d="M120 108 L84 144 V172"/>
<path d="M120 108 L156 144 V172"/>
<path d="M120 140 L104 156 V184"/>
<path d="M120 140 L136 156 V184"/>
<path d="M120 76 V184"/>
</g>
<rect x="64" y="184" width="112" height="0" fill="{GREEN}"/>
</svg>'''

# R2: 2 page planes with returns, no spine
R2 = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
{frame()}
<g fill="none" stroke="{GREEN}" stroke-width="12" stroke-linejoin="miter" stroke-linecap="butt">
<path d="M120 84 L60 144 V184"/>
<path d="M120 84 L180 144 V184"/>
<path d="M120 128 L88 160 V184"/>
<path d="M120 128 L152 160 V184"/>
</g>
</svg>'''

# R3: 3 nested chevrons only, no verticals, with baseline bar
R3 = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
{frame()}
<g fill="none" stroke="{GREEN}" stroke-width="12" stroke-linejoin="miter">
<path d="M120 72 L66 126"/>
<path d="M120 72 L174 126"/>
<path d="M120 104 L86 138"/>
<path d="M120 104 L154 138"/>
<path d="M120 136 L106 150"/>
<path d="M120 136 L134 150"/>
</g>
<rect x="64" y="180" width="112" height="12" fill="{GREEN}"/>
</svg>'''

for name, svg in [("r1", R1), ("r2", R2), ("r3", R3)]:
    open(f"/workspace/logo/variants/{name}.svg","w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f"/workspace/logo/variants/{name}.png",
                     output_width=900, output_height=900, background_color="white")
print("ok")
