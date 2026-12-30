import math
from typing import cast
from pydantic import BaseModel

from lib.classes.bitmask import BitMask
from lib.enums.regex import Regex
from lib.utils.ner_labels import determine_number_vocabulary
from lib.utils.str_format import escape_braces
from lib.utils.doc_number import match_to_number

import pdfplumber
import pymupdf
import re

attach_left = {
    ':',
    '.',
}

not_attach_left = {
    '|',
    '-',
}

def process_doc_lines(
    path: str,
    tolerance: float = 3.0,
    force_lower: bool = True,
) -> list[str]:
    lines: list[str] = []
    with pymupdf.open(path) as doc:
        for page in doc:
            raw: dict = cast(dict, page.get_text('rawdict'))
            span_items: list[dict] = []
            for block in raw.get('blocks', []):
                if block.get('type') != 0: continue
                for line in block.get('lines', []):
                    largest_line_y = 0
                    for span in line.get('spans', []):
                        char_sequence = span.get('chars', [])
                        if not char_sequence: continue

                        text_parts: list[str] = []
                        for char in char_sequence:
                            c = char.get('c', '')
                            if len(c) > 0:
                                text_parts.append(c)
                            #if:
                        #for:

                        text = ''.join(text_parts).strip()
                        # print(text)
                        if len(text) == 0: continue

                        bbox = span.get('bbox', [0, 0, 0, 0])
                        x0 = float(bbox[0])
                        y0 = float(bbox[1])
                        x1 = float(bbox[2])
                        y1 = float(bbox[3])
                        height = y1-y0
                        y_center = (y0 + y1) / 2
                        span_items.append({
                            'text': text,
                            'x0': x0,
                            'x1': x1,
                            'height': height,
                            'y_center': y_center,
                        })
                    #for:
                #for:
            #for:

            span_items.sort(key=lambda item: item['y_center'])
            grouped_lines: list[list[dict]] = []

            # lowest_y_diff = math.inf

            for item in span_items:
                if len(grouped_lines) == 0:
                    grouped_lines.append([item])
                    continue
                #if:

                last_group = grouped_lines[-1]
                max_height = max(x['height'] for x in last_group)
                avg_y = sum(x['y_center'] for x in last_group) / len(last_group)
                y_diff = abs(item['y_center'] - avg_y)
                # ratio_diff = abs(1-item['height']/max_height)
                # print(f'H:{max_height:<20} I:{item['height']:<20} R:{ratio_diff:.5f} | D:{y_diff:<20} {[t['text'] for t in last_group]}')
                # if ratio_diff <= 0.22222:
                if y_diff <= tolerance:
                    last_group.append(item)
                else:
                    grouped_lines.append([item])
                #if:
            #for:

            # print(lowest_y_diff)
            # smallest_gap = math.inf

            for group in grouped_lines:
                if len(group) == 0: continue

                group.sort(key=lambda item: item['x0'])
                words: list[str] = []

                for idx, item in enumerate(group):
                    curr_text = '\x20'.join(item['text'].split())
                    
                    if len(curr_text) == 0: continue
                    if idx == 0:
                        words.append(curr_text)
                        continue
                    #if:

                    previous = group[idx-1]
                    gap = item['x0'] - previous['x1']
                    # if gap > 0 and gap < smallest_gap: smallest_gap = gap
                    attach_rule = item['text'][0] in attach_left
                    not_attach_rule = item['text'][0] not in not_attach_left and previous['text'][-1] not in attach_left                    
                    if previous['text'][-1] not in not_attach_left and not_attach_rule and (gap <= 0.5 or attach_rule): # MAGIC CONSTANT BULLSHIT
                        words[-1] = words[-1] + curr_text
                    else:
                        words.append(curr_text)
                    #if:
                    # print(f'G:{gap:<20} {str(attach_rule):5} {str(not_attach_rule):5} | {''.join(words[-1])}')
                    # print(previous['text'])
                    # print(item['text'])
                    # print('-'*64)
                #for:

                # for item in group:
                #     normalized = '\x20'.join(item['text'].split())
                #     if normalized: words.append(normalized)
                # #for:

                final_line = '\x20'.join(words).strip()
                if len(final_line) > 0:
                    lines.append(
                        final_line.lower() if force_lower else final_line
                    )
                #if:
            #for:
            # print(f'smallest gap {smallest_gap}')
        #for:
    #with:
    return lines
#def:

class FormattedDocument(BaseModel):
    placeholder_lines: list[str] = []
    raw_lines: list[list[str]] = []
    formatted_lines: list[list[str]] = []

    def open(
        self,
        path: str,
        tolerance: float = 3.0,
        force_lower: bool = True,
        number_exemptions: set[str] = set()
    ) -> None:
        self.placeholder_lines = []
        self.raw_lines = []
        self.formatted_lines = []
        lines = process_doc_lines(
            path=path,
            tolerance=tolerance,
            force_lower=force_lower
        )
        for ln in lines:
            ln = ''.join(c for c in ln if c.isprintable())
            cursor = 0
            placeholder = ''
            curr_raw_line = []
            curr_formatted_line = []
            has_number = bool(re.search(r'\d', ln))
            found_exemptions = BitMask(len(ln))
            if has_number:
                for ex in number_exemptions:
                    for match in re.finditer(ex, ln):
                        span = match.span()
                        i0 = span[0]
                        i1 = span[1]
                        found_exemptions.paint(i0, (i1-i0))
                    #for:
                #for:
                for match in re.finditer(Regex.DOCUMENT_NUMBER.value, ln):
                    this_mask = BitMask(len(ln))
                    span = match.span()
                    i0 = span[0]
                    i1 = span[1]
                    this_mask.paint(span[0], (span[1]-span[0]))
                    if not (this_mask & found_exemptions):
                        # zero collision, must be replaced as usual
                        group = match.group()                
                        prev = ln[cursor:span[0]]
                        cursor = span[1]
                        num = match_to_number(group)
                        curr = determine_number_vocabulary(num)
        
                        placeholder += prev + r'{}'
                        curr_raw_line.append(group)
                        curr_formatted_line.append(curr.value)
                    #if:
                #for:    
            #if:
            # for match in re.finditer(Regex.DOCUMENT_NUMBER.value, ln):
            #     span = match.span()
            #     group = match.group()
            #     
            #     prev = ln[cursor:span[0]]
            #     cursor = span[1]
            #     num = match_to_number(group)
            #     curr = determine_number_vocabulary(num)
            # 
            #     placeholder += prev + r'{}'
            #     curr_raw_line.append(group)
            #     curr_formatted_line.append(curr.value)
            # #for:
            placeholder += ln[cursor:]
            self.placeholder_lines.append(placeholder)
            self.raw_lines.append(curr_raw_line)
            self.formatted_lines.append(curr_formatted_line)
            # print(len(curr_formatted_line), placeholder)
            # print('#'*64)
            # print(placeholder.format(curr_formatted_line))
            # print(':'*64)
        #for:
    #def:
#class: