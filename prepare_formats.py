from lib.classes.placeholder_value import PlaceholderValue

import jstyleson as jsonc
import lib.utils.ner_labels as ner_labels
import number_regex
import re

REGEX_EUROPEAN_NUMBER_COMMA_ONLY = r'[\-\+]?\s*[0-9]{1,3}(\.[0-9]{3})*(,[0-9]+)?'
REGEX_AMERICAN_NUMBER = r'[\-\+]?\s*[0-9]{1,3}(,[0-9]{3})*(\.[0-9]+)?'
REGEX_NUMBER = f'({REGEX_AMERICAN_NUMBER})|({REGEX_EUROPEAN_NUMBER_COMMA_ONLY})'
REGEX_PLACEHOLDER = r'(\{\d+\})|(\{{3}\d+\}{3})'


def format_raw_value(pat: PlaceholderValue) -> None:
    for val in pat.raw_values:
        cursor = 0
        formatted = ''
        for match in re.finditer(REGEX_NUMBER, val):
            span = match.span()
            prev = val[cursor:span[0]]
            cursor = span[1]
            is_american_format = re.match(REGEX_AMERICAN_NUMBER, match.group()) is not None
            num = number_regex.match_to_number(match.group(), is_american_format)
            curr = ner_labels.determine_number_vocabulary(num)
            formatted += prev + curr.value
        #for:
        formatted += val[cursor:]
        pat.formatted_values.append(formatted)
    #for:
#def: