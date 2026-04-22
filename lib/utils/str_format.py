from typing import Final

TRANSLATION: Final = str.maketrans({
    '{': r'{{',
    '}': r'}}',
})

def escape_braces(fmt: str) -> str:
    return fmt.translate(TRANSLATION)
#def: