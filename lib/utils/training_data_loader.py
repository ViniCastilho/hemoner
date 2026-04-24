from lib.classes.training_context import TrainingContext
from lib.classes.placeholder_value import PlaceholderValue
from lib.classes.training_entry import TrainingEntry
from lib.classes.ner_training_data import NERTrainingData

from lib.enums.regex import Regex

from lib.types.ner_entity import NEREntityType

from lib.utils.doc_number import match_to_number
from lib.utils.ner_labels import label_simplifying
from lib.utils.ner_labels import determine_number_vocabulary
from lib.utils.ner_labels import get_label_token_collection

from string import Formatter

import jstyleson as jsonc
import re

def load_training_file(ctx: TrainingContext) -> None:
	content = '[]'
	with open(ctx.input_path, encoding='utf-8') as f: content = f.read()
	ctx.file_examples = jsonc.loads(content)
#def:

def format_raw_value(symbols: PlaceholderValue) -> None:
    for val in symbols.raw_values:
        cursor = 0
        formatted = ''
        for match in re.finditer(Regex.DOCUMENT_NUMBER.value, val):
            span = match.span()
            prev = val[cursor:span[0]]
            cursor = span[1]
            num = match_to_number(match.group())
            curr = determine_number_vocabulary(num)
            formatted += prev + curr.value
        #for:
        formatted += val[cursor:]
        symbols.formatted_values.append(formatted)
    #for:
#def:

def process_file_examples(ctx: TrainingContext) -> None:
	for raw in ctx.file_examples:
		valid = TrainingEntry.model_validate(raw)
		if valid.source_laboratory in ctx.lab_histogram:
			ctx.lab_histogram[valid.source_laboratory] += 1
		else:
			ctx.lab_histogram[valid.source_laboratory] = 1
		#if:
		if valid.placeholder_format in ctx.format_histogram:
			ctx.format_histogram[valid.placeholder_format] += 1
		else:
			ctx.format_histogram[valid.placeholder_format] = 1
		#if:
		for symbol in valid.placeholder_values:
			format_raw_value(symbol)
		#for:
		perm_count = 1
		perm_denominators = [1] * len(valid.placeholder_values)
		for idx, val in enumerate(valid.placeholder_values):
			collection = get_label_token_collection(val.label)
			perm_denominators[idx] = perm_count
			if collection is not None:
				raw_tokens = [tkn.value for tkn in collection.tokens]
				perm_count *= max(1, len(raw_tokens))
				val.formatted_values.extend(raw_tokens)
			#if:
		#for:
		for p in range(perm_count):
			parsed = ''
			entities: list[NEREntityType] = []
			cursor = 0
			format_iter = Formatter().parse(valid.placeholder_format)
			for literal, field, spec, conversion in format_iter:
				if len(literal) > 0:
					parsed += literal
					cursor += len(literal)
				#if:
				
				assert field is not None, f'Missing field number in format {valid.placeholder_format}'
				idx = int(field)
				val = valid.placeholder_values[idx]
				ent_label = val.label
				simple_label = label_simplifying[val.label]
				
				fmt_idx = (p // perm_denominators[idx]) % len(val.formatted_values)
				token = val.formatted_values[fmt_idx]
				parsed += token

				ent_start = cursor
				ent_end = ent_start + len(token)
				cursor = ent_end

				entities.append(NEREntityType(
					start=ent_start,
					end=ent_end,
					label=ent_label,
					simple_label=simple_label,
				))
			#for:
			ctx.parsed_examples.append(NERTrainingData(
				value=parsed,
				entities=entities,
			))
		#for:
	#for:
#def: