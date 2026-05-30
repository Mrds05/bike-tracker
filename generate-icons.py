#!/usr/bin/env python3
"""Generate simple bike tracker icons as SVG then convert to PNG"""

svg_192 = '''<svg width="192" height="192" xmlns="http://www.w3.org/2000/svg">
  <rect width="192" height="192" rx="38" fill="#0a0a0a"/>
  <rect width="192" height="192" rx="38" fill="#f97316" opacity="0.15"/>
  <text x="96" y="115" font-size="90" text-anchor="middle" font-family="sans-serif">⛽</text>
  <text x="96" y="155" font-size="16" text-anchor="middle" fill="#f97316" font-family="sans-serif" font-weight="bold" letter-spacing="2">BIKE</text>
</svg>'''

svg_512 = svg_192.replace('width="192" height="192"', 'width="512" height="512"').replace('rx="38"', 'rx="100"').replace('font-size="90"', 'font-size="240"').replace('x="96" y="115"', 'x="256" y="300"').replace('x="96" y="155"', 'x="256" y="410"').replace('font-size="16"', 'font-size="40"').replace('"96"', '"256"').replace('"192"', '"512"')

with open('icon-192.svg', 'w') as f:
    f.write(svg_192)
with open('icon-512.svg', 'w') as f:
    f.write(svg_512)

print("SVG icons written. For production, convert to PNG using any SVG tool.")
print("You can use: https://convertio.co/svg-png/ or npm install -g svgexport")
