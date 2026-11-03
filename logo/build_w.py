import cairosvg
G = "#0E3B33"; AU = "#B8934A"
F = f'<rect x="28" y="28" width="184" height="184" fill="none" stroke="{G}" stroke-width="8"/>'

# W1: spine + pages fanning upward (upper bars shorter)
W1 = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">{F}
<rect x="62" y="56" width="12" height="128" fill="{G}"/>
<rect x="62" y="160" width="128" height="12" fill="{G}"/>
<rect x="62" y="128" width="108" height="12" fill="{G}"/>
<rect x="62" y="96" width="88" height="12" fill="{G}"/>
<rect x="62" y="64" width="68" height="12" fill="{G}"/>
<rect x="124" y="58" width="24" height="24" fill="{AU}"/>
</svg>'''

# W2: spine + pages fanning upward (upper bars longer)
W2 = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">{F}
<rect x="62" y="56" width="12" height="128" fill="{G}"/>
<rect x="62" y="160" width="64" height="12" fill="{G}"/>
<rect x="62" y="128" width="86" height="12" fill="{G}"/>
<rect x="62" y="96" width="108" height="12" fill="{G}"/>
<rect x="62" y="64" width="130" height="12" fill="{G}"/>
<rect x="180" y="52" width="24" height="24" fill="{AU}"/>
</svg>'''

# W3: solid seal with layered page slits
W3 = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
<rect x="24" y="24" width="192" height="192" rx="6" fill="{G}"/>
<g fill="#FFFFFF">
<path d="M70 190 L150 110 L166 110 L86 190 Z"/>
<path d="M70 158 L134 94 L150 94 L86 158 Z"/>
<path d="M70 126 L118 78 L134 78 L86 126 Z"/>
</g>
<rect x="166" y="24" width="26" height="26" fill="{AU}"/>
</svg>'''

# W4: solid seal with dog-eared page, layered
W4 = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
<rect x="24" y="24" width="192" height="192" rx="6" fill="{G}"/>
<path d="M216 216 H148 L216 148 Z" fill="#FFFFFF"/>
<path d="M216 216 H178 L216 178 Z" fill="{G}"/>
<path d="M216 210 H158 L210 158" fill="none" stroke="#FFFFFF" stroke-width="6"/>
<rect x="24" y="24" width="26" height="26" fill="{AU}"/>
</svg>'''

for n, s in [("w1",W1),("w2",W2),("w3",W3),("w4",W4)]:
    open(f"/workspace/logo/variants/{n}.svg","w").write(s)
    cairosvg.svg2png(bytestring=s.encode(), write_to=f"/workspace/logo/variants/{n}.png", output_width=720, output_height=720, background_color="white")
print("ok")
