from lib.classes.training_context import TrainingContext
from spacy.tokens import DocBin
import math
import random
import spacy

def create_spacy_doc(ctx: TrainingContext) -> None:
	nlp = spacy.blank('pt')
	db = DocBin()
	samples = []
	samples.extend(ctx.parsed_examples)
	samples.extend(ctx.negative_examples)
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
			);
			if not span is None:
				spans.append(span)
			#if:
		#for:
		doc.spans['sc'] = spans
		db.add(doc);
	#for:
	db.to_disk(ctx.output_path);
#def: