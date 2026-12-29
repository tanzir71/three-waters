"""One woman and one man standing with arms and feet apart. docs/src/people.js bends them into every pose the game needs, so no pose is stored.
crew_*: the one in your boat. folk_*: a lighter copy, for the shore and the other boats."""
from kit import *
from folk import fig
NEUTRAL = dict(hip=(0, 0, .84), hands=[(-.55, .03, .92), (.55, .03, .92)], feet=[(-.21, .02, 0), (.21, .02, 0)], lean=(0, 0))
ALL = {f'{n}_{w}': (lambda V, w=w: fig(V, w, **NEUTRAL)) for n in ('crew', 'folk') for w in 'mf'}
