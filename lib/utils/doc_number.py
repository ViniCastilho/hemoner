from lib.enums.regex import Regex

import re

def match_to_number(value: str) -> int | float:
    is_european = re.match(Regex.EUROPEAN_NUMBER.value, value) is not None
    if is_european:
        value = re.sub(Regex.EXCEPT_EUROPEAN_VALID.value, '', value).replace(',','.')
    else:
        value = re.sub(Regex.EXCEPT_AMERICAN_VALID.value, '', value)
    #if:
    return float(value) if '.' in value else int(value)
#def: