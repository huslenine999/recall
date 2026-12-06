# Recall "Muscle Memory" mark: nested sticker outlines, each broken once, gaps stepping round like a whorl.
C=128
def ring(h,rx,rot,gap_at=0.62,gap=40):
    # rounded square ring, gap on the top side at gap_at (0..1 along the straight), then rotated by rot*90
    x0,y0,x1,y1=C-h,C-h,C+h,C+h; L=(x1-rx)-(x0+rx)
    gs=x0+rx+L*gap_at-gap/2; ge=gs+gap
    d=(f'M{ge:g} {y0} H{x1-rx} A{rx} {rx} 0 0 1 {x1} {y0+rx} V{y1-rx} A{rx} {rx} 0 0 1 {x1-rx} {y1} '
       f'H{x0+rx} A{rx} {rx} 0 0 1 {x0} {y1-rx} V{y0+rx} A{rx} {rx} 0 0 1 {x0+rx} {y0} H{gs:g}')
    return f'<path d="{d}" transform="rotate({rot*90} {C} {C})"/>'
def mark(rings,sw,s,fg,core=None):
    g=f'<g fill="none" stroke="{fg}" stroke-width="{sw}" stroke-linecap="round">'+''.join(ring(*r) for r in rings)+'</g>'
    return g+f'<rect x="{C-s/2}" y="{C-s/2}" width="{s}" height="{s}" rx="{s/4}" fill="{core or fg}"/>'
FULL=[(46,18,2),(72,28,3),(98,40,0)]          # gaps step round: outer top, middle left, inner bottom
SMALL=[(52,20,2),(94,38,0)]
def svg(body,vb='0 0 256 256'): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{body}</svg>\n'
def tile(body,bg,scale,rx=56):
    o=128-128*scale
    return f'<rect width="256" height="256" rx="{rx}" fill="{bg}"/><g transform="translate({o} {o}) scale({scale})">{body}</g>'
Y,K='#FFD60A','#100F14'
W=open
W('recall-symbol.svg','w').write(svg(mark(FULL,16,40,K)))
W('recall-symbol-yellow.svg','w').write(svg(mark(FULL,16,40,Y)))
W('recall-symbol-white.svg','w').write(svg(mark(FULL,16,40,'#fff')))
W('recall-symbol-small.svg','w').write(svg(mark(SMALL,24,44,K)))
W('icon-full.svg','w').write(svg(tile(mark(FULL,16,40,Y),K,.68,0)))
W('icon-small.svg','w').write(svg(tile(mark(SMALL,24,44,Y),K,.74)))
W('icon-maskable.svg','w').write(svg(tile(mark(FULL,16,40,Y),K,.56,0)))
