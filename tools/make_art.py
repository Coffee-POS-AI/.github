import sys, os
out = sys.argv[1]
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, 'Noto Sans Bengali', 'Nirmala UI', sans-serif"
MARK = '<rect width="32" height="32" rx="8" fill="#066A69"/><path d="M12 6.5c-1 1.4 1 2.4 0 3.8M16 6.5c-1 1.4 1 2.4 0 3.8" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/><path d="M7.5 13h14v5.5a6 6 0 0 1-6 6h-2a6 6 0 0 1-6-6z" fill="#FFCB44"/><path d="M21.5 15h1.25a2.75 2.75 0 0 1 0 5.5H21.5" fill="none" stroke="#FFCB44" stroke-width="2"/><path d="M25.5 4.5l.8 1.9 1.9.8-1.9.8-.8 1.9-.8-1.9-1.9-.8 1.9-.8z" fill="#fff"/>'
SPARK = 'M0-9l2.2 6.8L9 0l-6.8 2.2L0 9l-2.2-6.8L-9 0l6.8-2.2z'

T = {
 'light': dict(bg='#F7F6F1', bg2='#E6F2F1', ink='#1A1A18', muted='#5C5C58', card='#FFFFFF', line='#E4E2DA', bubble='#066A69', bubbleInk='#FFFFFF', aiBg='#F1F1EC', brand='#066A69', grid='#066A69', node='#FFFFFF', glow='#066A69'),
 'dark':  dict(bg='#0B1414', bg2='#0F2726', ink='#F4F4F0', muted='#A3ABA8', card='#121C1C', line='#24302F', bubble='#0B7F7E', bubbleInk='#FFFFFF', aiBg='#1A2626', brand='#3FC1BF', grid='#3FC1BF', node='#121C1C', glow='#3FC1BF'),
}

def hero(c):
    W, H = 960, 420
    msgs = [
        ("Good morning, Sadia. Yesterday closed at ৳84,200,", "12% ahead of last Friday."),
        ("Rush expected 1–3 pm today.", "Start 6 kg chicken grill by 12:15."),
        ("Basmati rice runs out tomorrow.", "Reorder 25 kg from your usual supplier?"),
    ]
    # timeline (seconds) in a 14s loop
    loop = 14
    css = f"""
    .f{{font-family:{FONT}}}
    @keyframes q{{0%,4%{{opacity:0;transform:translateY(6px)}}8%,92%{{opacity:1;transform:none}}97%,100%{{opacity:0}}}}
    @keyframes typing{{0%,9%{{opacity:0}}11%,20%{{opacity:1}}22%,100%{{opacity:0}}}}
    @keyframes dot{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
    @keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:.9}}}}
    @keyframes caret{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
    .q{{animation:q {loop}s ease-out infinite both}}
    .typing{{animation:typing {loop}s linear infinite both}}
    .d{{animation:dot 1s ease-in-out infinite}}
    .pulse{{animation:pulse 3s ease-in-out infinite}}
    .caret{{animation:caret 1s steps(1) infinite}}
    """
    def a(i):  # appear class with delay; fade all at loop end
        return ''
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Coffee POS AI: your restaurant, run by AI. Example of the AI manager answering the owner.">',
         '<title>Coffee POS AI: your restaurant, run by AI</title>',
         f'<style>{css}</style>',
         '<defs>',
         f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>',
         f'<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFCB44" stop-opacity=".45"/><stop offset="1" stop-color="#FFCB44" stop-opacity="0"/></radialGradient>',
         f'<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{c["grid"]}" opacity=".13"/></pattern>',
         '<clipPath id="r"><rect width="960" height="420" rx="20"/></clipPath>',
         '</defs>',
         '<g clip-path="url(#r)">',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<rect width="{W}" height="{H}" fill="url(#dots)"/>',
         '<circle class="pulse" cx="700" cy="70" r="190" fill="url(#glow)"/>',
         # left: logo
         f'<g transform="translate(48 46) scale(1.25)">{MARK}</g>',
         f'<text class="f" x="98" y="72" fill="{c["ink"]}" font-weight="800" font-size="22" letter-spacing="-.4">Coffee POS</text>',
         f'<rect x="218" y="52" width="34" height="26" rx="7" fill="#FFCB44"/><text class="f" x="235" y="71" fill="#1A1A18" text-anchor="middle" font-weight="800" font-size="16">AI</text>',
         # eyebrow
         f'<rect x="48" y="124" width="194" height="28" rx="14" fill="none" stroke="{c["brand"]}" stroke-opacity=".45"/>',
         f'<g transform="translate(66 138) scale(.62)"><path d="{SPARK}" fill="#FFCB44"/></g>',
         f'<text class="f" x="80" y="143" fill="{c["brand"]}" font-weight="700" font-size="11.5" letter-spacing="1.6">AI RESTAURANT OS</text>',
         # headline
         f'<text class="f" x="46" y="206" fill="{c["ink"]}" font-weight="800" font-size="46" letter-spacing="-1.6">Your restaurant,</text>',
         f'<text class="f" x="46" y="258" fill="{c["ink"]}" font-weight="800" font-size="46" letter-spacing="-1.6">run by <tspan fill="{c["brand"]}">AI</tspan>.</text>',
         f'<text class="f" x="48" y="302" fill="{c["muted"]}" font-size="15.5">Every sale feeds an AI manager that briefs you,</text>',
         f'<text class="f" x="48" y="324" fill="{c["muted"]}" font-size="15.5">forecasts the day and tells you what to do next.</text>',
         f'<text class="f" x="48" y="372" fill="{c["muted"]}" font-size="12.5" letter-spacing=".4">POS · KITCHEN · STOCK · STAFF · CUSTOMERS · ACCOUNTS</text>',
    ]
    # right: chat card
    cx, cy, cw, ch = 500, 34, 416, 354
    s += [f'<rect x="{cx}" y="{cy+6}" width="{cw}" height="{ch}" rx="18" fill="#000" opacity=".06"/>',
          f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="18" fill="{c["card"]}" stroke="{c["line"]}"/>',
          f'<circle cx="{cx+28}" cy="{cy+30}" r="13" fill="#066A69"/><g transform="translate({cx+28} {cy+30}) scale(.85)"><path d="{SPARK}" fill="#FFCB44"/></g>',
          f'<text class="f" x="{cx+50}" y="{cy+28}" fill="{c["ink"]}" font-weight="700" font-size="13.5">AI Manager</text>',
          f'<circle cx="{cx+52}" cy="{cy+40}" r="3" fill="#22C55E"/><text class="f" x="{cx+59}" y="{cy+44}" fill="{c["muted"]}" font-size="10.5">Watching today’s sales</text>',
          f'<rect x="{cx+cw-76}" y="{cy+19}" width="60" height="20" rx="10" fill="{c["aiBg"]}"/><text class="f" x="{cx+cw-46}" y="{cy+33}" fill="{c["muted"]}" text-anchor="middle" font-size="10" font-weight="600" letter-spacing=".6">EXAMPLE</text>',
          f'<line x1="{cx}" x2="{cx+cw}" y1="{cy+60}" y2="{cy+60}" stroke="{c["line"]}"/>']
    # owner question (Bangla + English feel)
    qx = cx + cw - 20
    s += [f'<g class="q" style="animation-delay:0s">',
          f'<rect x="{qx-246}" y="{cy+76}" width="246" height="34" rx="14" fill="{c["bubble"]}"/>',
          f'<text class="f" x="{qx-14}" y="{cy+98}" fill="{c["bubbleInk"]}" text-anchor="end" font-size="13" font-weight="500">What needs my attention today?</text></g>']
    # typing indicator
    s += [f'<g class="typing"><rect x="{cx+20}" y="{cy+124}" width="58" height="30" rx="14" fill="{c["aiBg"]}"/>'] + \
         [f'<circle class="d" style="animation-delay:{i*.2}s" cx="{cx+38+i*11}" cy="{cy+139}" r="3" fill="{c["muted"]}"/>' for i in range(3)] + ['</g>']
    # AI answers
    y = cy + 124
    for i, (l1, l2) in enumerate(msgs):
        d = 1.6 + i * 1.3
        s += [f'<g class="q" style="animation-delay:{d}s">',
              f'<rect x="{cx+20}" y="{y}" width="{cw-56}" height="50" rx="14" fill="{c["aiBg"]}"/>',
              f'<text class="f" x="{cx+36}" y="{y+21}" fill="{c["ink"]}" font-size="12.8">{l1}</text>',
              f'<text class="f" x="{cx+36}" y="{y+39}" fill="{c["ink"]}" font-size="12.8" font-weight="600">{l2}</text>',
              '</g>']
        y += 60
    # action chips
    d = 1.6 + 3 * 1.3
    s += [f'<g class="q" style="animation-delay:{d}s">',
          f'<rect x="{cx+20}" y="{y+4}" width="112" height="28" rx="14" fill="#FFCB44"/><text class="f" x="{cx+76}" y="{y+22}" fill="#1A1A18" text-anchor="middle" font-size="12" font-weight="700">Reorder rice</text>',
          f'<rect x="{cx+140}" y="{y+4}" width="118" height="28" rx="14" fill="none" stroke="{c["line"]}"/><text class="f" x="{cx+199}" y="{y+22}" fill="{c["ink"]}" text-anchor="middle" font-size="12" font-weight="600">See prep plan</text>',
          '</g>']
    s += ['</g>', '</svg>']
    return '\n'.join(s)

def flow(c):
    W, H = 960, 300
    ins = ['Every sale', 'Kitchen tickets', 'Stock &amp; recipes', 'Staff &amp; shifts', 'Books &amp; VAT']
    outs = ['Morning briefing', 'Sales forecast', 'Prep plan', 'Reorder alerts', 'Answers in Bangla']
    css = f""".f{{font-family:{FONT}}}
    @keyframes flow{{to{{stroke-dashoffset:-24}}}}
    @keyframes pulse{{0%,100%{{opacity:.25;transform:scale(1)}}50%{{opacity:.6;transform:scale(1.08)}}}}
    .w{{stroke-dasharray:3 9;animation:flow 1.1s linear infinite}}
    .p{{transform-origin:480px 150px;animation:pulse 2.6s ease-in-out infinite}}"""
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="How it works: every sale, kitchen ticket, stock count, shift and journal entry flows into the Coffee POS AI engine, which returns a morning briefing, sales forecast, prep plan, reorder alerts and answers in Bangla or English.">',
         '<title>How Coffee POS AI works</title>', f'<style>{css}</style>',
         f'<rect width="{W}" height="{H}" rx="20" fill="{c["bg"]}"/>',
         f'<text class="f" x="40" y="34" fill="{c["muted"]}" font-size="11" font-weight="700" letter-spacing="1.6">WHAT HAPPENS</text>',
         f'<text class="f" x="{W-40}" y="34" fill="{c["muted"]}" text-anchor="end" font-size="11" font-weight="700" letter-spacing="1.6">WHAT YOU GET</text>']
    ys = [62 + i * 48 for i in range(5)]
    for i, (t, y) in enumerate(zip(ins, ys)):
        s += [f'<path class="w" d="M220 {y+16} C 330 {y+16}, 340 150, 420 150" fill="none" stroke="{c["brand"]}" stroke-width="2" stroke-linecap="round" style="animation-delay:{-i*.2}s"/>',
              f'<rect x="40" y="{y}" width="180" height="32" rx="10" fill="{c["node"]}" stroke="{c["line"]}"/>',
              f'<circle cx="58" cy="{y+16}" r="4" fill="{c["brand"]}"/>',
              f'<text class="f" x="72" y="{y+21}" fill="{c["ink"]}" font-size="13" font-weight="600">{t}</text>']
    for i, (t, y) in enumerate(zip(outs, ys)):
        s += [f'<path class="w" d="M540 150 C 620 150, 630 {y+16}, 740 {y+16}" fill="none" stroke="#E0A800" stroke-width="2" stroke-linecap="round" style="animation-delay:{-i*.2}s"/>',
              f'<rect x="740" y="{y}" width="180" height="32" rx="10" fill="{c["node"]}" stroke="{c["line"]}"/>',
              f'<g transform="translate(758 {y+16}) scale(.5)"><path d="{SPARK}" fill="#FFCB44"/></g>',
              f'<text class="f" x="772" y="{y+21}" fill="{c["ink"]}" font-size="13" font-weight="600">{t}</text>']
    s += [f'<circle class="p" cx="480" cy="150" r="74" fill="{c["glow"]}"/>',
          '<circle cx="480" cy="150" r="60" fill="#066A69"/>',
          '<circle cx="480" cy="150" r="60" fill="none" stroke="#FFCB44" stroke-opacity=".5" stroke-width="2" stroke-dasharray="4 6"/>',
          f'<g transform="translate(480 128)"><path d="{SPARK}" fill="#FFCB44" transform="scale(1.3)"/></g>',
          f'<text class="f" x="480" y="162" fill="#fff" text-anchor="middle" font-size="15" font-weight="800">AI engine</text>',
          f'<text class="f" x="480" y="179" fill="#fff" fill-opacity=".7" text-anchor="middle" font-size="9.5">learns your restaurant</text>',
          '</svg>']
    return '\n'.join(s)

for name, c in T.items():
    open(os.path.join(out, f'hero-{name}.svg'), 'w').write(hero(c))
    open(os.path.join(out, f'flow-{name}.svg'), 'w').write(flow(c))
print('ok')
