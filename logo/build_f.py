import cairosvg
G = "#0E3B33"; AU = "#B8934A"

def band(cx, cy, length, thick=14):
    return f'<rect x="{-length/2}" y="{-thick/2}" width="{length}" height="{thick}" transform="translate({cx},{cy}) rotate(-45)"/>'

def solid_mark(bands, gold=True, seal=True):
    b = "".join(bands)
    s = f'''<defs><mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="240" height="240">
      <rect x="0" y="0" width="240" height="240" fill="#fff"/>
      <g fill="#000">{b}</g></mask></defs>
    ''' if seal else ""
    body = f'<rect x="24" y="24" width="192" height="192" fill="{G}" mask="url(#m)"/>' if seal else ""
    goldr = f'<rect x="188" y="24" width="28" height="28" fill="{AU}"/>' if gold and seal else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
{s}{body}{goldr}</svg>'''

# F1 solid seal, 3 equal page cuts, gold corner
F1 = solid_mark([band(120,86,148), band(120,118,148), band(120,150,148)])
# F2 solid seal, cuts with staggered lengths (fan)
F2 = solid_mark([band(112,86,124), band(120,122,144), band(128,158,164)])
# F3 thin seal + solid 45 bars
F3 = f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
<rect x="28" y="28" width="184" height="184" fill="none" stroke="{G}" stroke-width="8"/>
<g fill="{G}" transform="rotate(-45 120 120)">
<rect x="42" y="79" width="156" height="14"/>
<rect x="42" y="113" width="156" height="14"/>
<rect x="42" y="147" width="156" height="14"/>
</g>
<rect x="188" y="28" width="24" height="24" fill="{AU}"/>
</svg>'''

for n, s in [("f1",F1),("f2",F2),("f3",F3)]:
    open(f"/workspace/logo/variants/{n}.svg","w").write(s)
    cairosvg.svg2png(bytestring=s.encode(), write_to=f"/workspace/logo/variants/{n}.png", output_width=760, output_height=760)
print("ok")
