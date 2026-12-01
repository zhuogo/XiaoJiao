"""Unified production artwork and deliberate occlusion metadata."""
import re
def bean(x,y,angle=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="22" ry="28" transform="rotate({angle} {x} {y})" fill="{{{{body}}}}"/>'

ART = {
 'deco-hat-beanie': '<path d="M119 27C124 -29 169 -58 244 -58C319 -58 366 -22 373 27Z" fill="{{accent}}"/><rect x="114" y="7" width="264" height="38" rx="17" fill="{{accent}}"/><path d="M141 18H350" stroke="{{body}}" opacity=".35" stroke-width="5" stroke-linecap="round"/><rect x="285" y="14" width="30" height="22" rx="5" fill="{{body}}"/>',
 'deco-hat-beret': '<path d="M106 17C87 -10 135 -48 213 -55C277 -61 345 -43 361 -18C375 7 346 24 305 26L140 32Z" fill="{{accent}}"/><path d="M145 28Q231 41 318 23" fill="none" stroke="{{accent}}" stroke-width="20" stroke-linecap="round"/><path d="M240 -51L246 -67" stroke="{{accent}}" stroke-width="11" stroke-linecap="round"/>',
 'deco-hat-cap': '<path d="M117 27C121 -31 173 -60 242 -56C310 -52 346 -17 348 27Z" fill="{{accent}}"/><path d="M242 -48Q269 -21 266 22" stroke="{{body}}" stroke-width="5" opacity=".45" fill="none"/><path d="M253 20Q344 5 423 32Q439 42 417 48Q338 60 253 39Z" fill="{{accent}}"/><path d="M168 -7H200" stroke="{{body}}" stroke-width="9" stroke-linecap="round"/>',
 'deco-scarf': '<path d="M-7 262Q25 301 117 309Q368 350 602 257L608 307Q604 352 552 375Q360 435 108 383Q19 367 -4 326Z" fill="{{accent}}"/><path d="M-4 281Q39 324 135 329Q382 372 603 280" fill="none" stroke="{{body}}" stroke-width="7" opacity=".25"/><path d="M117 348Q94 397 88 445Q120 458 157 444L170 361Z" fill="{{accent}}"/><path d="M155 352Q187 376 223 402L198 437Q155 419 133 383Z" fill="{{accent}}"/><path d="M133 367Q149 391 162 400" stroke="{{ink}}" stroke-width="7" opacity=".16" fill="none"/><path d="M107 334Q139 321 165 344Q179 363 158 388Q126 397 106 372Q97 353 107 334Z" fill="{{accent}}"/><path d="M107 337Q133 329 153 345" stroke="{{body}}" stroke-width="6" opacity=".25" fill="none"/><path d="M100 428L147 433M186 411L209 422" stroke="{{body}}" stroke-width="6" stroke-linecap="round"/>',
 'deco-glasses-round': '<g fill="none" stroke="{{accent}}" stroke-width="8" stroke-linecap="round"><path d="M104 170L39 153M371 170L548 149M225 179Q237 169 250 179"/><rect x="104" y="116" width="121" height="149" rx="51"/><rect x="250" y="116" width="121" height="149" rx="51"/></g>',
 'scene-book': '<path d="M39 213Q133 194 239 240Q353 197 455 219L446 399Q347 391 239 437Q132 393 47 399Z" fill="{{ink}}" opacity=".1"/><path d="M46 218Q142 202 239 247Q343 205 443 219L437 390Q341 383 239 427Q141 385 53 390Z" fill="{{panel}}"/><path d="M57 223Q148 214 231 254M249 254Q347 214 432 225M57 231Q148 222 231 262M249 262Q347 222 432 233" stroke="{{accent}}" opacity=".35" stroke-width="3" fill="none"/><path d="M33 232Q132 219 239 268Q346 221 455 237L445 409Q343 400 239 447Q135 404 43 409Z" fill="{{accent}}"/><path d="M239 269V441" stroke="{{ink}}" opacity=".22" stroke-width="7"/><path d="M51 247Q135 239 222 279M256 279Q349 239 437 251" stroke="{{panel}}" opacity=".2" stroke-width="4" fill="none"/><path d="M318 235L316 288L331 279L344 290L346 226Z" fill="{{corner}}"/><rect x="296" y="301" width="92" height="48" rx="5" transform="rotate(-10 342 325)" fill="{{panel}}"/><path d="M313 319L368 310M313 331L349 325" stroke="{{accent}}" stroke-width="5" stroke-linecap="round"/><ellipse cx="54" cy="333" rx="32" ry="38" transform="rotate(-16 54 333)" fill="{{ink}}" opacity=".12"/><ellipse cx="435" cy="333" rx="32" ry="38" transform="rotate(16 435 333)" fill="{{ink}}" opacity=".12"/><ellipse cx="47" cy="328" rx="31" ry="36" transform="rotate(-16 47 328)" fill="{{body}}"/><ellipse cx="442" cy="328" rx="31" ry="36" transform="rotate(16 442 328)" fill="{{body}}"/>',
 'scene-wallet': '<rect x="119" y="278" width="239" height="144" rx="18" fill="{{accent}}"/><path d="M146 287V413" stroke="{{body}}" opacity=".45" stroke-width="5"/><rect x="168" y="302" width="163" height="91" rx="9" fill="{{panel}}"/><path d="M189 324H263M189 345H243M189 366H273" stroke="{{accent}}" stroke-width="6" stroke-linecap="round"/><rect x="294" y="278" width="15" height="47" rx="3" fill="{{corner}}"/>'+bean(122,351,-10)+bean(355,351,10),
 'scene-search': '<path d="M329 260L373 348" stroke="{{accent}}" stroke-width="24" stroke-linecap="round"/><circle cx="305" cy="209" r="66" fill="{{panel}}" stroke="{{accent}}" stroke-width="12"/><ellipse cx="305" cy="214" rx="28" ry="39" fill="{{ink}}"/><path d="M268 190Q277 169 296 169" fill="none" stroke="{{body}}" stroke-width="7" stroke-linecap="round"/>'+bean(361,325,-28),
}

ART.update({
 'deco-bow': '<path d="M427 28Q373 -15 363 13Q355 45 415 48L398 78L422 74L438 46L460 75L483 76L458 44Q510 44 500 13Q489 -13 445 26Z" fill="{{accent}}"/><rect x="424" y="20" width="30" height="32" rx="12" fill="{{accent}}"/><path d="M421 28L415 42M457 28L462 40" stroke="{{body}}" stroke-width="4" opacity=".45"/>',
 'deco-hairpin': '<g transform="rotate(-24 145 44)"><rect x="87" y="31" width="116" height="26" rx="13" fill="{{accent}}"/><path d="M105 44H183" stroke="{{body}}" stroke-width="5" stroke-linecap="round"/></g>',
 'deco-hat-santa': '<path d="M120 26Q142 -44 223 -62Q285 -76 340 -24L373 10Q330 18 302 -8Q283 -21 275 -9L303 27Z" fill="{{corner}}"/><rect x="113" y="12" width="205" height="40" rx="19" fill="{{panel}}"/><circle cx="369" cy="13" r="23" fill="{{panel}}"/>',
 'deco-glasses-sunglasses': '<path d="M102 143H225V200Q225 252 166 252Q107 252 107 200ZM249 143H372L367 200Q367 252 308 252Q249 252 249 200Z" fill="{{accent}}"/><path d="M220 159Q237 150 254 159M106 159L39 144M368 159L548 140" stroke="{{accent}}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M129 170L157 161M274 170L302 161" stroke="{{panel}}" stroke-width="7" opacity=".55" stroke-linecap="round"/>',
 'deco-love': '<path d="M558 29C522 -7 492 29 516 55L558 88L600 55C624 29 594 -7 558 29Z" fill="{{corner}}"/><path d="M629 -14C612 -32 595 -13 608 1L629 18L650 1C663 -13 646 -32 629 -14Z" fill="{{corner}}" opacity=".65"/>',
 'deco-zzz': '<g fill="none" stroke="{{accent}}" stroke-linecap="round" stroke-linejoin="round" stroke-width="8"><path d="M59 28H82L59 51H82M20 -18H51L20 13H51M-26 -66H12L-26 -28H12"/></g>',
 'scene-check': '<rect x="108" y="256" width="258" height="175" rx="19" fill="{{accent}}"/><rect x="120" y="269" width="234" height="149" rx="11" fill="{{panel}}"/><rect x="199" y="246" width="76" height="28" rx="10" fill="{{accent}}"/><path d="M175 343L219 383L302 302" fill="none" stroke="{{accent}}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>'+bean(112,344,-12)+bean(362,344,12),
 'scene-bell': '<path d="M225 271V229Q225 217 237 217Q249 217 249 229V271Z" fill="{{accent}}"/><path d="M206 375Q206 407 237 407Q268 407 268 375Z" fill="{{corner}}"/><path d="M162 372Q182 350 183 318Q184 275 237 275Q290 275 291 318Q292 350 312 372Z" fill="{{accent}}"/><path d="M204 320Q204 300 220 296" fill="none" stroke="{{panel}}" stroke-width="7" opacity=".6" stroke-linecap="round"/><rect x="156" y="366" width="162" height="18" rx="9" fill="{{accent}}"/><path d="M173 375H300" stroke="{{panel}}" stroke-width="4" opacity=".25" stroke-linecap="round"/><ellipse cx="237" cy="252" rx="29" ry="22" transform="rotate(-12 237 252)" fill="{{body}}"/><path d="M148 305L133 291M326 305L341 291" stroke="{{accent}}" stroke-width="6" stroke-linecap="round"/>',
 'scene-chart': '<rect x="94" y="260" width="285" height="169" rx="18" fill="{{accent}}"/><rect x="107" y="273" width="259" height="143" rx="9" fill="{{panel}}"/><path d="M142 368H176V392H142ZM210 337H244V392H210ZM278 304H312V392H278Z" fill="{{accent}}"/><path d="M145 340L225 312L300 289" fill="none" stroke="{{corner}}" stroke-width="6" stroke-linecap="round"/>'+bean(99,345,-12)+bean(374,345,12),
})

BOUNDS = {'deco-hat-beanie':[114,-58,378,45], 'deco-hat-cap':[117,-60,439,60],
 'deco-hat-beret':[87,-73,375,43], 'deco-bow':[355,-15,510,78],
 'deco-hairpin':[80,8,211,80], 'deco-hat-santa':[113,-76,392,52],
 'deco-glasses-round':[35,112,552,269], 'deco-glasses-sunglasses':[34,135,553,252],
 'deco-scarf':[-7,257,608,458], 'deco-love':[492,-32,663,88], 'deco-zzz':[-30,-70,86,55],
 'scene-book':[16,194,474,447], 'scene-wallet':[100,278,377,422],
 'scene-search':[233,137,396,361], 'scene-check':[90,246,384,431],
 'scene-bell':[130,217,344,407], 'scene-chart':[77,260,396,429]}

def apply_design(catalog):
    for d in catalog['decorations']:
        d.pop('bboxes', None)
        d.update(fragment=ART[d['id']], bbox=BOUNDS[d['id']])
        if d['id'] in {'scene-check','scene-bell'}:
            d['fragment']='<g transform="translate(0 18)">'+d['fragment']+'</g>'
            x1,y1,x2,y2=d['bbox']
            d['bbox']=[x1,y1+18,x2,y2+18]
            if d['id']=='scene-bell':
                d['fragment']='<g transform="translate(48 22)">'+d['fragment']+'</g>'
                d['bbox']=[x1+48,y1+40,x2+48,y2+40]
                d['bboxes']=[[269,257,301,312],[178,315,392,447]]
        if d['group']=='eyes':
            d['bboxes']=[[98,112,376,269],[34,135,553,180]]
        # Explicit intentional masking; other collision checks remain active.
        d['covers_corner'] = d['id'] in {'deco-scarf','scene-book'}
        if d['id'] in {'scene-book','scene-search','deco-glasses-round','deco-glasses-sunglasses'}:
            d['covers_eyes'] = True
        if d['id']=='scene-book':
            d['expression_overrides']={'expr-01-standard':'<path d="M137 173Q168 191 199 173V207Q199 236 168 236Q137 236 137 207ZM275 173Q306 191 337 173V207Q337 236 306 236Q275 236 275 207Z" fill="{{ink}}"/>'}
        if d['id']=='deco-glasses-sunglasses':
            d['expression_overrides']={e['id']:'' for e in catalog['expressions']}
        if d['id']=='scene-search':
            d['fragment']=d['fragment'].replace('rx="28" ry="39" fill="{{ink}}"','rx="28" ry="39" fill="{{accent}}"')
            d['expression_overrides']={'expr-01-standard':'<rect x="123" y="125" width="90" height="130" rx="45" fill="{{ink}}"/>'}
        if d['group']=='foreground':
            def finish_hand(match):
                hand=match.group(0)
                shadow=hand.replace('fill="{{body}}"', 'fill="#253129" opacity=".10"')
                edge=hand.replace('/>', ' stroke="{{ink}}" stroke-opacity=".20" stroke-width="2.5"/>')
                return '<g transform="translate(1.5 3)">'+shadow+'</g>'+edge
            d['fragment']=re.sub(r'<ellipse\b[^>]*fill="\{\{body\}\}"[^>]*/>', finish_hand, d['fragment'])
    catalog['geometry']['shadow']['opacity']=.06
    catalog['geometry']['shadow']['contact']['opacity']=.025
    # Retain IDs so saved designs and existing URLs continue to resolve.
    rows=[('燕麦松绿','#EFE6D6','#546C60',None),('深松','#384D43','#78957F','#E4E8DF'),
          ('杏仁可可','#EFE0CD','#826E59','#F7F3EB'),('鼠尾草','#DFE4D4','#626F54','#F5F6EF'),
          ('雾蓝','#D8E3E5','#4B6876','#F4F7F6'),('淡粉可可','#EEDDD9','#80665F','#F8F3F0'),
          ('麦芽','#EAD5AB','#79694C','#F7F2E8'),('深海','#344B55','#78969D','#E6EBE9')]
    for p,(name,body,accent,scene) in zip(catalog['palettes'],rows,strict=True):
        dark=p['id'] in {'inkjade','nightline'}
        p.update(name=name,body=body,accent=accent,scene=scene,corner='#DA7460' if dark else '#C95543',
                 ink='#F5F0E5' if dark else '#303632',panel='#FCF9F1',
                 blush='#D7998B',fluid=accent)
