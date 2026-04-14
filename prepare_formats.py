from lib.classes.placeholder_value import PlaceholderValue

import jstyleson as jsonc
import ner_labels
import number_regex
import re

REGEX_EUROPEAN_NUMBER_COMMA_ONLY = r'[\-\+]?\s*[0-9]{1,3}(\.[0-9]{3})*(,[0-9]+)?'
REGEX_AMERICAN_NUMBER = r'[\-\+]?\s*[0-9]{1,3}(,[0-9]{3})*(\.[0-9]+)?'
REGEX_NUMBER = f'({REGEX_AMERICAN_NUMBER})|({REGEX_EUROPEAN_NUMBER_COMMA_ONLY})'
REGEX_PLACEHOLDER = r'(\{\d+\})|(\{{3}\d+\}{3})'

# TODO MOVE TO NUMBER_REGEX
def format_raw_value(pat: PlaceholderValue) -> None:
    if pat.raw_value is None: return
    ckpt = 0
    formatted = ''
    for match in re.finditer(REGEX_NUMBER, pat.raw_value):
        span = match.span()
        prev = pat.raw_value[ckpt:span[0]]
        ckpt = span[1]
        is_american_format = re.match(REGEX_AMERICAN_NUMBER, match.group()) is not None
        num = number_regex.match_to_number(match.group(), is_american_format)
        curr = ner_labels.determine_number_token(num)
        formatted += prev + curr.value
    #for:
    formatted += pat.raw_value[ckpt:]
    pat.formatted_value = formatted
#def: