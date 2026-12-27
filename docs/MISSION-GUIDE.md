# මෙහෙයුමක් හදන හැටි

මෙහෙයුමක් කියන්නේ `mission.json` ගොනුවක් තියෙන zip එකක්. zip එකේ දත්ත විතරයි. කේතයක් තිබුණත් ගේම් එක ඒක ධාවනය කරන්නේ නැහැ. එක zip එකක මෙහෙයුම් 30ක් දක්වා තියෙන්න පුළුවන් (එකකට ෆෝල්ඩරයක් ගානේ).

උදාහරණය: `niyadi-meheyuma.zip`. සම්පූර්ණ මෙහෙයුමක්: `app/game/missions/thambapanni-1.json`.

## ප්‍රධාන කොටස්
| නම | තේරුම |
|---|---|
| `format` | හැමවිටම `1` |
| `id` | a-z, 0-9, `-` විතරයි. අනිත් මෙහෙයුම්වලට වඩා වෙනස් විය යුතුයි |
| `campaign` | `id`, `title`, `order`, `intro`. එකම `id` තියෙන මෙහෙයුම් එක මාලාවකට එනවා |
| `title`, `brief`, `minutes`, `order` | මෙනුවේ පේන විස්තර |
| `terrain` | භූමිය |
| `start` | `hour`, `storm` (0-1), `res` (food, water, wood), `camera` |
| `units`, `props`, `relics` | චරිත, වස්තු, පුරාවස්තු |
| `steps` | කතාවේ පියවර, පිළිවෙළට |
| `side`, `triggers`, `onJoin` | අමතර අරමුණු, සිදුවීම් |
| `history` | "එදා සහ අද" පිටුව: `chronicle`, `archaeology`, `now` |

## භූමිය (`terrain`)
මැද `x:0, z:0`. `x` වැඩිවෙන්නේ නැගෙනහිරට, `z` වැඩිවෙන්නේ දකුණට. ඒකකය මීටර්.
`half` (50-160), `seed`, `coast` `[[z, x], ...]` (වෙරළ ඉර, බටහිර මුහුද), `cliffs` `{x,z,rx,rz,h,ramp}`, `hills` `{x,z,r,h}`, `ponds` `{x,z,rx,rz,d,mangrove}`, `paths`, `clear` `{x,z,r,bare}`, `forest`, `relief`.

## චරිත (`units`)
`{k, p, x, z, n, tag, walk, roam, wait}`. `p`: 1 අපේ, 2 සතුරු, 0 මධ්‍යස්ථ. `wait:1` නම් අපි ළඟට ගියාම එකතු වෙනවා.
`vijaya` (අනිවාර්යයි), `follower`, `guard`, `archer`, `hermit`, `kuveni`, `dog`, `deer`, `doe`, `peacock`, `leopard`, `boar`, `croc`, `elephant`.

## වස්තු (`props`)
`berry`, `spring`, `fish` (සම්පත්), `crate` (`pick:"crate"`, `give`), `ship`, `wreck`, `boat`, `stones`, `urns`, `pot`, `beads`, `iron`. පුරාවස්තුවක් නම් `pick:"relic"`, `relic:"id"`.

## අරමුණු (`goals[].if`)
`near:[කවුද,x,z,දුර]`, `meet`, `joined`, `res`, `built`, `count`, `found`, `picked`, `after` (තත්පර), `flag`, `killed`, `clear` (tag), `hour`, `any`, `not`.

## සිදුවීම් (`on`, `done`, `do`)
`say`, `cine`, `spawn`, `prop`, `join`, `give`, `tod:[පැය,තත්පර]`, `storm`, `raid`, `send`, `remove`, `vanish`, `reveal`, `lights`, `torch`, `eat`, `sound`, `flag`, `win`.
