from lib.classes.training_context import TrainingContext
from lib.classes.formatted_document import FormattedDocument
from lib.classes.training_entry import TrainingEntry
from lib.classes.ner_training_data import NERTrainingData
from lib.utils.doc_anonymizer import create_anonymizer
from pathlib import Path

import os
import re

def locate_documents(root: str) -> list[Path]:
    return [f for f in Path(root).rglob('*') if f.is_file()]
#def:

def extract_negative_examples(ctx: TrainingContext) -> None:
    anonymizer = create_anonymizer('data/generated/allow_list.json')
    ctx.negative_examples = []
    files = locate_documents('data/documents/')
    for f in files:
        if f.suffix != '.pdf': continue
        path = f.as_posix()
        fdoc = FormattedDocument()
        fdoc.open(path=path)
        split_path = path.split('/')
        lab_id = f'@{split_path[-2]}'
        patterns_left: dict[str, list[str]] = {}
        for key, entries in ctx.valid_examples.items():
            if lab_id in key:
                label = key.split('@')[0]
                patterns_left[label] = [e.pattern for e in entries if e.pattern is not None]
            #if:
        #for:
        for idx, fmt in enumerate(fdoc.placeholder_lines):
            ln = fmt.format(*fdoc.formatted_lines[idx])
            found_label: str | None = None
            for label, patterns in patterns_left.items():
                for pat in patterns:
                    if re.match(pat, ln) is not None:
                        found_label = label
                        break
                    #if:
                #for:
                if found_label is not None: break
            #for:
            if found_label is None:
                anon = anonymizer.anonymize_text('pt', ln)
                # print(f'ORIG: {ln}')
                # print(f'ANON: {anon}')
                ctx.negative_examples.append(NERTrainingData(
                    value=anon,
                    entities=[]
                ))
            else:
                # print(found_label, ln)
                patterns_left.pop(found_label, None)
            #if:
        #for:
        left_count = len(patterns_left)
        print(f'{left_count:>3} REMAINING FOR {path}')
        for pat in patterns_left:
            print(pat)
        #for:
        # break
    #for:
#def: