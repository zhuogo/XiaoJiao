"""Shared visual rules: wearable anchors, floating signals and bean-hand actions."""

def hands(left, right, y):
    return (f'<g fill="{{{{body}}}}"><ellipse cx="{left}" cy="{y}" rx="23" ry="29"/>'
            f'<ellipse cx="{right}" cy="{y}" rx="23" ry="29"/></g>')


def refine(decorations):
    by_id = {d['id']: d for d in decorations}
    # Headwear sits over the top edge, rather than floating above it.
    shifts = {'deco-hat-beanie': 12, 'deco-hat-cap': 14, 'deco-hat-beret': 22,
              'deco-bow': 20, 'deco-hairpin': 36, 'deco-hat-santa': 12}
    for key, dy in shifts.items():
        d = by_id[key]
        d['fragment'] = f'<g transform="translate(0 {dy})">{d["fragment"]}</g>'
        x1,y1,x2,y2 = d['bbox']
        d['bbox'] = [x1,y1+dy,x2,y2+dy]

    def set_art(key, fragment, bbox, **extra):
        d = by_id[key]
        d.pop('bboxes', None)
        d.update(fragment=fragment, bbox=bbox, **extra)

    set_art('deco-glasses-round', '<g fill="none" stroke="{{ink}}" stroke-width="10" stroke-linecap="round"><path d="M98 175L35 164M376 175L558 151M226 181Q237 171 248 181"/><rect x="103" y="115" width="118" height="150" rx="48"/><rect x="253" y="115" width="118" height="150" rx="48"/></g>', [30,110,563,270])
    set_art('deco-glasses-sunglasses', '<g fill="{{ink}}"><path d="M100 127H374V150H363V205Q363 259 307 259Q251 259 249 204V160H225V204Q225 259 167 259Q109 259 109 205V150H100Z"/><path d="M100 142L37 131V144L109 159ZM365 142L558 123V136L365 158Z"/></g><path d="M130 164L149 149M273 164L292 149" stroke="{{body}}" stroke-width="7" stroke-linecap="round"/>', [37,123,558,259])
    set_art('deco-scarf', '<path d="M10 279Q175 313 392 283L396 325Q180 350 12 320Z" fill="{{accent}}"/><path d="M68 310H118L101 421Q78 431 53 419Z" fill="{{accent}}"/><path d="M63 386L105 392M60 402L102 408" stroke="{{body}}" stroke-width="7"/><ellipse cx="92" cy="316" rx="32" ry="24" fill="{{accent}}"/>', [10,279,396,431])
    set_art('deco-love', '<path d="M562 18C531 -19 493 10 510 41Q530 68 562 85Q594 68 614 41C631 10 593 -19 562 18Z" fill="{{corner}}"/><path d="M632 -26C620 -41 602 -29 609 -15L632 5L655 -15C662 -29 644 -41 632 -26Z" fill="{{corner}}"/>', [493,-41,662,85])
    set_art('deco-zzz', '<g fill="none" stroke="{{ink}}" stroke-linejoin="round" stroke-linecap="round"><path d="M79 36H99L79 56H99" stroke-width="7"/><path d="M41 -9H68L41 18H68" stroke-width="9"/><path d="M-9 -62H27L-9 -26H27" stroke-width="11"/></g>', [-15,-68,103,60], expression_overrides={'expr-01-standard':'<path d="M133 211Q166 238 199 211M275 211Q308 238 341 211" fill="none" stroke="{{ink}}" stroke-width="15" stroke-linecap="round"/>'})
    book = by_id['scene-book']
    start = book['fragment'].index('<path d="M100 331')
    end = book['fragment'].index('/>', start) + 2
    book['fragment'] = book['fragment'][:start] + hands(100,374,351) + book['fragment'][end:]
    book['bbox'] = [77,260,397,434]
    gaze = book['expression_overrides']
    set_art('scene-wallet', '<rect x="120" y="275" width="240" height="150" rx="14" fill="{{accent}}" stroke="{{ink}}" stroke-width="6"/><path d="M145 276V423" stroke="{{ink}}" stroke-width="7"/><rect x="170" y="296" width="159" height="95" rx="5" fill="#FFFDF7"/><path d="M188 317H265M188 337H243M188 357H276" stroke="{{ink}}" stroke-width="7" stroke-linecap="round"/><path d="M298 310V373M286 323H310M286 349H310" stroke="{{corner}}" stroke-width="6"/>'+hands(121,360,356), [98,272,383,428], expression_overrides=gaze)
    set_art('scene-check', '<rect x="145" y="278" width="190" height="147" rx="16" fill="{{accent}}"/><rect x="157" y="289" width="166" height="124" rx="9" fill="#FFFDF7"/><path d="M185 351L225 387L294 318" fill="none" stroke="{{ink}}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'+hands(146,334,361), [123,278,357,425])
    set_art('scene-search', '<path d="M376 260L417 350" stroke="{{ink}}" stroke-width="25" stroke-linecap="round"/><circle cx="353" cy="207" r="66" fill="{{body}}" stroke="{{accent}}" stroke-width="15"/><circle cx="353" cy="207" r="53" fill="#FFFDF7"/><path d="M322 190Q335 166 359 177" fill="none" stroke="{{accent}}" stroke-width="8" stroke-linecap="round"/><ellipse cx="405" cy="325" rx="26" ry="23" transform="rotate(-25 405 325)" fill="{{body}}"/>', [279,133,432,363], covers_eyes=True)
    set_art('scene-bell', '<path d="M160 375Q180 361 180 326Q180 282 237 282Q294 282 294 326Q294 361 314 375Z" fill="{{accent}}" stroke="{{ink}}" stroke-width="6"/><path d="M210 383Q237 423 264 383" fill="{{corner}}"/><path d="M237 280V261" stroke="{{ink}}" stroke-width="17" stroke-linecap="round"/><ellipse cx="237" cy="265" rx="27" ry="19" fill="{{body}}"/><path d="M149 301L137 287M325 301L337 287" stroke="{{ink}}" stroke-width="7" stroke-linecap="round"/>', [133,246,341,423])
    set_art('scene-chart', '<rect x="113" y="278" width="248" height="147" rx="14" fill="{{accent}}"/><rect x="125" y="290" width="224" height="123" rx="6" fill="#FFFDF7"/><path d="M157 375V391H181V375ZM210 348V391H234V348ZM263 320V391H287V320Z" fill="{{ink}}"/><path d="M156 349L215 324L285 304" fill="none" stroke="{{corner}}" stroke-width="6" stroke-linecap="round"/>'+hands(114,360,360), [91,278,383,425], expression_overrides=gaze)
    by_id['deco-glasses-round']['bboxes'] = [[98,110,376,270], [30,126,563,186]]
    by_id['deco-glasses-sunglasses']['bboxes'] = [[100,123,374,259], [37,123,558,159]]
    search = by_id['scene-search']
    search['fragment'] = search['fragment'].replace('<path d="M322 190', '<ellipse cx="344" cy="215" rx="25" ry="33" fill="{{ink}}"/><path d="M322 190')
    search['fragment'] = '<g transform="translate(-40 0)">' + search['fragment'] + '</g>'
    search['bbox'] = [239,133,392,363]
    bell = by_id['scene-bell']
    bell['fragment'] = '<g transform="translate(0 16)">' + bell['fragment'] + '</g>'
    bell['bbox'] = [133,262,341,439]
    santa = by_id['deco-hat-santa']
    santa['fragment'] = santa['fragment'].replace('{{panel}}', '#FFFDF7')
