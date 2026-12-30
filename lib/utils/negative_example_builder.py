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
    duplicate_examples = 0
    files = locate_documents('data/documents/')
    for f in files:
        if f.suffix != '.pdf': continue
        path = f.as_posix()
        fdoc = FormattedDocument()
        fdoc.open(
            path=path,
            number_exemptions=ctx.number_exemptions
        )
        rawdoc = FormattedDocument()
        rawdoc.open(
            path=path,
            number_exemptions=ctx.number_exemptions,
            force_lower=False,
        )
        split_path = path.split('/')
        lab_id = f'@{split_path[-2]}'
        patterns_left: dict[str, list[str]] = {}
        for key, entries in ctx.valid_examples.items():
            if lab_id in key:
                label = key.split('@')[0]
                patterns_left[label] = [e.pattern for e in entries if e.pattern is not None]
            #if:
        #for:
        spare_lines_found = 0
        for idx, fmt in enumerate(fdoc.placeholder_lines):
            ln = fmt.format(*fdoc.formatted_lines[idx])
            rawln = rawdoc.placeholder_lines[idx].format(*rawdoc.formatted_lines[idx])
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
                spare_lines_found += 1
                anon = anonymizer.anonymize_text('pt',ln)
                # if spare_lines_found < 4:
                #     print('_'*32)
                #     print(f'FORM: \"{fmt}\"')
                #     print(f'RFMT: \"{rawdoc.placeholder_lines[idx]}\"')
                #     print(f'LOWR: \"{ln}\"')
                #     print(f'ORIG: \"{rawln}\"')
                #     print(f'ANON: \"{anon}\"')
                #     print('`'*32)
                # #if:
                if ln == anon:
                    anon = anonymizer.anonymize_text('pt', rawln).lower()
                    if rawln.lower() != anon:
                        pass
                        # print(f'{'_'*32}\n{ln}\n{'='*32}\n{anon}\n{'`'*32}')
                    #if:
                else:
                    pass
                    # print(f'{'_'*32}\n{ln}\n{'-'*32}\n{anon}\n{'`'*32}')
                #if:
                # print(f'ORIG: {ln}')
                # print(f'ANON: {anon}')
                if anon not in ctx.seen_examples:
                    ctx.negative_examples.append(NERTrainingData(
                        value=anon,
                        entities=[]
                    ))
                    ctx.seen_examples.add(anon)
                else:
                    duplicate_examples += 1
                #if:
            else:
                # print(found_label, ln)
                patterns_left.pop(found_label, None)
            #if:
        #for:
        print(f'found {spare_lines_found} extra lines')
        left_count = len(patterns_left)
        print(f'{left_count:>3} REMAINING FOR {path}')
        for pat in patterns_left:
            print(pat)
        #for:
    #for:
    print(f'excluded {duplicate_examples} soft negatives from documents')
#def: