"""Small foreground props sharing the character's palette and safe attachment area."""

FRAGMENTS = {
    'book': ('看书', '<g id="reading-book">'
        '<path d="M96 281Q164 264 237 298Q310 264 378 281V410Q306 398 237 430Q168 398 96 410Z" fill="{{accent}}" stroke="{{ink}}" stroke-width="7" stroke-linejoin="round"/>'
        '<path d="M108 274Q170 264 237 296V415Q171 385 108 397ZM237 296Q304 264 366 274V397Q303 385 237 415Z" fill="#FFFDF7" stroke="{{ink}}" stroke-width="5" stroke-linejoin="round"/>'
        '<path d="M237 299V415" stroke="{{ink}}" stroke-width="5"/>'
        '<path d="M128 301Q173 299 216 317M128 324Q173 322 207 337M128 347Q168 346 195 357M258 317Q301 299 346 301M267 337Q301 322 346 324M279 357Q312 346 346 347" fill="none" stroke="{{ink}}" stroke-width="5" stroke-linecap="round" opacity=".35"/>'
        '<path d="M100 331C68 318 65 361 85 374C98 382 116 366 116 352C116 342 109 336 100 331ZM374 331C406 318 409 361 389 374C376 382 358 366 358 352C358 342 365 336 374 331Z" fill="{{body}}" stroke="{{ink}}" stroke-width="6"/>'
        '</g>'),
    'wallet': ('账本', '<rect x="255" y="281" width="120" height="80" rx="12" fill="{{accent}}"/><rect x="265" y="290" width="100" height="62" rx="6" fill="{{panel}}"/><path d="M283 304H321V310H283ZM283 320H312V326H283Z" fill="{{ink}}"/><circle cx="344" cy="324" r="14" fill="{{corner}}"/>'),
    'check': ('完成', '<circle cx="315" cy="322" r="40" fill="{{accent}}"/><path d="M289 322L307 341L344 305L336 297L307 325L297 314Z" fill="{{panel}}"/>'),
    'search': ('查找', '<circle cx="303" cy="312" r="29" fill="{{accent}}"/><circle cx="303" cy="312" r="18" fill="{{panel}}"/><path d="M321 330L330 321L365 350L354 361Z" fill="{{ink}}"/>'),
    'bell': ('提醒', '<path d="M280 335V312Q280 283 315 283Q350 283 350 312V335L362 345H268Z" fill="{{accent}}"/><circle cx="315" cy="351" r="10" fill="{{corner}}"/><circle cx="315" cy="285" r="6" fill="{{corner}}"/>'),
    'chart': ('进度', '<rect x="255" y="281" width="120" height="80" rx="8" fill="{{panel}}"/><path d="M273 330H290V348H273ZM305 312H322V348H305ZM337 294H354V348H337Z" fill="{{accent}}"/>'),
}


def scene_decorations():
    decorations = [dict(id='scene-'+key, name=name, group='foreground', bbox=[245, 280, 385, 365],
                 covers_eyes=False, fragment=fragment) for key, (name, fragment) in FRAGMENTS.items()]

    book = decorations[0]
    book.update(bbox=[65, 260, 409, 434],
                expression_overrides={'expr-01-standard': '<g id="reading-gaze" fill="{{ink}}"><path d="M128 187Q166 203 204 187V214C204 259 128 259 128 214Z"/><path d="M270 187Q308 203 346 187V214C346 259 270 259 270 214Z"/></g>'})
    return decorations
