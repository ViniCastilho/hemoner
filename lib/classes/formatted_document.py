from pydantic import BaseModel

from lib.enums.regex import Regex
from lib.utils.ner_labels import determine_number_vocabulary
from lib.utils.str_format import escape_braces
from lib.utils.doc_number import match_to_number

import pdfplumber
import pymupdf
import re

class FormattedDocument(BaseModel):
    placeholder_lines: list[str] = []
    raw_lines: list[list[str]] = []
    formatted_lines: list[list[str]] = []

    def open(self, path: str) -> None:
        with pymupdf.open(path) as f:
            for page in f:
                raw_text = escape_braces(
                    str(page.get_text(
                        'text',
                        sort=True,
                        flags=pymupdf.TEXT_INHIBIT_SPACES
                    )).lower()
                )
                lines = raw_text.split('\n')
                for ln in lines:
                    cursor = 0
                    placeholder = ''
                    curr_raw_line = []
                    curr_formatted_line = []
                    for match in re.finditer(Regex.DOCUMENT_NUMBER.value, ln):
                        span = match.span()
                        group = match.group()
                        
                        prev = ln[cursor:span[0]]
                        cursor = span[1]
                        num = match_to_number(group)
                        curr = determine_number_vocabulary(num)

                        placeholder += prev + r'{}'
                        curr_raw_line.append(group)
                        curr_formatted_line.append(curr.value)
                    #for:
                    placeholder += ln[cursor:]
                    self.placeholder_lines.append(placeholder)
                    self.raw_lines.append(curr_raw_line)
                    self.formatted_lines.append(curr_formatted_line)
                    # print(len(curr_formatted_line), placeholder)
                    # print(placeholder)
                    # print(ln)
                    # print('#'*64)
                    # print(placeholder.format(curr_formatted_line))
                    # print(':'*64)
                #for:
            #for
        #with:
    #def:
#class: