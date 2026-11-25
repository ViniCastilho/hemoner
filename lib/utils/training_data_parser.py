import json
import math
import spacy
import random
from lib.classes.ner_training_data import NERTrainingData
from lib.classes.training_context import TrainingContext
from spacy.tokens import DocBin

from lib.types.json import JavaScriptObject

def create_spacy_doc(ctx: TrainingContext) -> None:
	nlp = spacy.blank('pt')
	db = DocBin()
	samples: list[NERTrainingData] = []
	samples.extend(ctx.parsed_examples)
	samples.extend(ctx.negative_examples)

	with open('./data/generated/train.json', 'w+') as f:
		parsed: list[JavaScriptObject] = []
		SEP = ','
		for d in samples:
			parsed.append({
				'value': d.value,
				'entities': [f'{ln.start:03d},{ln.end:03d},{ln.simple_label}' for ln in d.entities],
			})
		#for:
		json.dump(parsed, f,
			ensure_ascii=True,
			indent='\t',
		)
	#with:
	if ctx.unit_size < 1:
		count = math.ceil(ctx.unit_size * len(ctx.parsed_examples))
		samples = random.sample(ctx.parsed_examples, count)
	#if:
	for entry in samples:
		doc = nlp.make_doc(entry.value)
		spans = []
		for entity in entry.entities:
			span = doc.char_span(
				entity.start,
				entity.end,
				label = entity.simple_label.value,
				alignment_mode='contract',
			)
			if not span is None:
				spans.append(span)
			#if:
		#for:
		doc.spans['sc'] = spans
		db.add(doc)
	#for:
	db.to_disk(ctx.output_path)
#def: