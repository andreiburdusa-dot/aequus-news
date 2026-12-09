#!/usr/bin/env python3
"""Adaugă banda „Citește articolul întreg pe aequus.news →” și codul QR al articolului
la un card SVG 680×680 aequus, apoi generează PNG-ul 1360×1360.
Folosire: python3 tools/card_qr_band.py articles/card-X.svg https://aequus.news/articles/X.html "9 DECEMBRIE 2026"
Conținutul cardului trebuie să se termine deasupra lui y=580; banda ocupă y=590–680."""
import sys, re, qrcode, cairosvg
svg, url, date = sys.argv[1], sys.argv[2], sys.argv[3]
q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0); q.add_data(url); q.make(fit=True)
m = q.get_matrix(); size = 72; cell = size / len(m); x0, y0 = 592, 598
rects = [f'<rect x="{x0-4}" y="{y0-4}" width="{size+8}" height="{size+8}" fill="#ffffff"/>']
rects += [f'<rect x="{x0+c*cell:.2f}" y="{y0+r*cell:.2f}" width="{cell+0.05:.2f}" height="{cell+0.05:.2f}" fill="#0a0a0f"/>'
          for r, row in enumerate(m) for c, v in enumerate(row) if v]
band = f'''<!-- aequus-band:start -->
<rect x="0" y="590" width="680" height="90" fill="#c41e3a"/>
<text x="40" y="618" font-family="'Helvetica Neue', Arial, sans-serif" font-size="11" font-weight="700" fill="#ffffff" letter-spacing="0.16em" opacity="0.85">CITEȘTE ARTICOLUL ÎNTREG PE</text>
<text x="40" y="652" font-family="Georgia, 'Times New Roman', serif" font-size="30" font-weight="700" fill="#ffffff">aequus.news →</text>
<text x="40" y="672" font-family="'Helvetica Neue', Arial, sans-serif" font-size="10" fill="#ffffff" letter-spacing="0.08em" opacity="0.8">{date} · SAU SCANEAZĂ CODUL</text>
{''.join(rects)}
<!-- aequus-band:end -->
'''
s = open(svg).read()
s = re.sub(r'<!-- aequus-band:start -->.*?<!-- aequus-band:end -->\n?', '', s, flags=re.S)
s = s.replace('</svg>', band + '</svg>')
open(svg, 'w').write(s)
cairosvg.svg2png(url=svg, write_to=svg[:-4] + '.png', output_width=1360, output_height=1360)
print('ok', svg[:-4] + '.png')
