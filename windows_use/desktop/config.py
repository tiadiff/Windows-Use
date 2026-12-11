from typing import Set

AVOIDED_APPS:Set[str]=set([
    'Recording toolbar'
])

EXCLUDED_APPS:Set[str]=set([
    'Program Manager','Taskbar','Barra delle applicazioni'
]).union(AVOIDED_APPS)