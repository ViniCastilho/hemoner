from enum import Enum

class Regex(Enum):
    EUROPEAN_NUMBER = r'(?:[0-9]{1,3}((\.|)[0-9]{3})*(,[0-9]+)?(?![0-9.,]))'
    AMERICAN_NUMBER = r'[0-9]{1,3}((,|)[0-9]{3})*(\.[0-9]+)?'
    DOCUMENT_NUMBER = f'({EUROPEAN_NUMBER})|({AMERICAN_NUMBER})'
    EXCEPT_AMERICAN_VALID = r'[^0-9\.]'
    EXCEPT_EUROPEAN_VALID = r'[^0-9,]'
#class

def alphabetical_only(data: str) -> str:
    return ''.join(c for c in data if c.isalpha() or c == '\x20')
#def: