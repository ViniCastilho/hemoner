import re

def match_to_number(value: str, is_american_format: bool) -> int | float:
    if is_american_format:
        value = re.sub(r'[^0-9\.]', '', value)
    else:
        value = re.sub(r'[^0-9,]', '', value).replace(',', '.')
    #if:
    return float(value) if '.' in value else int(value)
#def: