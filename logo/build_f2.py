import cairosvg, math
G = "#0E3B33"; AU = "#B8934A"

def band_poly(cx, cy, length, thick=14, ang=-45):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    pts = []
    for lx, ly in [(-length/2,-thick/2),(length/2,-thick/2),(length/2,thick/2),(-length/2,thick/2)]:
        x = cx + lx*ca - ly*sa
        y = cy + lx*sa + ly*ca
        pts.append(f"{x:.2f} {y:.2f}")
    return "M " + " L ".join(pts) + " Z"

def seal(bands, gold=True):
    d = "M 24 24 H 216 V 216 H 24 Z " + " ".join(bands)
    g = f'<rect x="188" y="24" width="28" height="28" fill="{AU}"/>' if gold else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
<path d="{d}" fill="{G}" fill-rule="evenodd"/>{g}</svg>'''

F1 = seal([band_poly(120,86,148), band_poly(120,118,148), band_poly(120,150,148)])
F2 = seal([band_poly(112,86,124), band_poly(120,122,144), band_poly(128,158,164)])
F5 = seal([band_poly(120,80,120,16), band_poly(120,116,120,16), band_poly(120,152,120,16)])

for n,s in [("f1",F1),("f2",F2),("f5",F5)]:
    open(f"/workspace/logo/variants/{n}.svg","w").write(s)
    cairosvg.svg2png(bytestring=s.encode(), write_to=f"/workspace/logo/variants/{n}.png", output_width=760, output_height=760)
print("ok")
