import json

import jstyleson as jsonc

from lib.classes.training_context import TrainingContext
from lib.classes.placeholder_value import PlaceholderValue
from lib.classes.training_entry import TrainingEntry
from lib.classes.ner_training_data import NERTrainingData

from lib.enums.regex import Regex
from lib.enums.regex import alphabetical_only
from lib.enums.simple_label import SimpleLabel
from lib.enums.entity_label import EntityLabel

from lib.types.ner_entity import NEREntity

from lib.utils.doc_number import match_to_number
from lib.utils.ner_labels import label_simplifying
from lib.utils.ner_labels import determine_number_vocabulary
from lib.utils.ner_labels import get_label_token_collection

from string import Formatter

import jstyleson as jsonc
import re

RE_SEP = '|'

def load_training_file(ctx: TrainingContext) -> None:
	content = '[]'
	with open(ctx.input_path, encoding='utf-8') as f: content = f.read()
	ctx.file_examples = jsonc.loads(content)
#def:

def format_raw_value(symbols: PlaceholderValue) -> None:
	for val in symbols.raw_values:
		cursor = 0
		# print(symbols.label, val)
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
		# symbols.formatted_values.append(formatted) # (blown to smithereens)
	#for:
#def:

def exempt_raw_values_with_numbers(ctx: TrainingContext, symbols: PlaceholderValue) -> None:
	for val in symbols.raw_values:
		has_number = bool(re.search(r'\d', val))
		if has_number:
			# could always add \b around whenever it becomes needed
			# don't think it does for the 13 examples I have
			ctx.number_exemptions.add(re.escape(val))
		#if:
	#for:
#def:

def process_file_examples(ctx: TrainingContext) -> None:
	allow_set: set[str] = set()
	positive_duplicates = 0
	miss_duplicates = 0
	for raw in ctx.file_examples:
		valid = TrainingEntry.model_validate(raw)

		if valid.laboratory_id in ctx.lab_histogram:
			ctx.lab_histogram[valid.laboratory_id] += 1
		else:
			ctx.lab_histogram[valid.laboratory_id] = 1
		#if:
		
		if valid.placeholder_format in ctx.format_histogram:
			ctx.format_histogram[valid.placeholder_format] += 1
		else:
			ctx.format_histogram[valid.placeholder_format] = 1
		#if:

		patterns = []
		perm_count = 1
		perm_denominators = [1] * len(valid.placeholder_values)
		for idx, val in enumerate(valid.placeholder_values):
			exempt_raw_values_with_numbers(ctx, val)
			collection = get_label_token_collection(val.label)
			perm_denominators[idx] = perm_count
			if collection is not None:
				raw_tokens = [tkn.value for tkn in collection.tokens]
				perm_count *= max(1, len(raw_tokens))
				val.raw_values.extend(raw_tokens)
			#if:
			symbols = [re.escape(item) for item in val.raw_values]
			patterns.append(f'({RE_SEP.join(symbols)})')
		#for:

		valid.pattern = ''
		found_fields: set[int] = {x for x in range(len(valid.placeholder_values))}
		format_iter = Formatter().parse(valid.placeholder_format)
		for literal, field, spec, conversion in format_iter:
			if len(literal) > 0:
				assert valid.pattern is not None
				valid.pattern += re.escape(literal)
			#if:
			if field is None: continue
			idx = int(field)
			found_fields.remove(idx)
			valid.pattern += patterns[idx]
		#for:
		assert len(found_fields) == 0, f'Missing field {found_fields} in format {valid.placeholder_format}'

		cnpj = re.sub(r'[^0-9]', '', valid.laboratory_id)
		analyte = valid.placeholder_values[0].label
		assert label_simplifying[analyte] == SimpleLabel.ANALYTE.value, f'First label \'{analyte}\' found in pattern \'{valid.placeholder_format}\' is not an analyte'
		key = f'{analyte}@{cnpj}'
		# print(f'{key[0:50]:50} {valid.pattern}')
		if key in ctx.valid_examples:
			ctx.valid_examples[key].append(valid)
		else:
			ctx.valid_examples[key] = [valid]
		#if:
		
		for p in range(perm_count):
			parsed: str = ''
			entities: list[NEREntity] = []
			cursor: int = 0
			miss_parsed: str = ''
			miss_cursor: int = 0
			found_fields: set[int] = {x for x in range(len(valid.placeholder_values))}
			format_iter = Formatter().parse(valid.placeholder_format)
			last_analyte = ''
			for literal, field, spec, conversion in format_iter:
				if len(literal) > 0:
					parsed += literal
					cursor += len(literal)
					miss_parsed += literal
					miss_cursor += len(literal)
				#if:
				
				if field is None: continue
				idx = int(field)
				found_fields.remove(idx)
				val = valid.placeholder_values[idx]
				ent_label = val.label
				simple_label = label_simplifying[val.label]
				
				fmt_idx = (p // perm_denominators[idx]) % len(val.raw_values)
				token = val.raw_values[fmt_idx]
				parsed += token

				if ent_label not in ctx.label_dictionary:
					ctx.label_dictionary[ent_label] = {}
				#if:
				if token in ctx.label_dictionary[ent_label]:
					ctx.label_dictionary[ent_label][token] += 1
				else:
					ctx.label_dictionary[ent_label][token] = 1
				#if:

				if len(last_analyte) > 0:
					complete = last_analyte + literal
					allow_set.add(complete)
					allow_set.add(alphabetical_only(complete))
					words = complete.split()
					for w in words:
						allow_set.add(w)
						allow_set.add(alphabetical_only(w))
					#for:
				#if:

				ent_start = cursor
				ent_end = ent_start + len(token)
				cursor = ent_end

				if simple_label == SimpleLabel.ANALYTE:
					last_analyte = literal + token
				else:
					miss_parsed += token
					miss_start = miss_cursor
					miss_end = miss_start + len(token)
					miss_cursor = miss_end
				#if:

				entities.append(NEREntity(
					start=ent_start,
					end=ent_end,
					label=ent_label,
					simple_label=simple_label,
				))
			#for:
			assert len(found_fields) == 0, f'Missing field {found_fields} in format {valid.placeholder_format}'
			if parsed not in ctx.seen_examples:
				ctx.parsed_examples.append(NERTrainingData(
					value=parsed,
					entities=entities,
				))
				ctx.seen_examples.add(parsed)
			else:
				positive_duplicates += 1
			#if:
			if miss_parsed not in ctx.seen_examples:
				ctx.negative_examples.append(NERTrainingData(
					value=miss_parsed,
					entities=[],
				))
				ctx.seen_examples.add(miss_parsed)
			else:
				miss_duplicates += 1
			#if:
		#for:
	#for:
	print(f'excluded {miss_duplicates} duplicate near-misses')
	print(f'excluded {positive_duplicates} duplicate positive examples')
	print(f'included {len(allow_set)} allowed words outside the label dictionary')
	print(f'included {len(ctx.number_exemptions)} number exemptions from the labeled data')

	with open('data/generated/number_exemptions.json', 'w') as f:
		json.dump([ex for ex in ctx.number_exemptions], f, ensure_ascii=True, indent='\t')
	#with:
	for entity, tokens in ctx.label_dictionary.items():
		for tkn in tokens:
			allow_set.add(tkn)
			allow_set.add(alphabetical_only(tkn))
			words = tkn.split()
			for w in words:
				allow_set.add(w)
				allow_set.add(alphabetical_only(w))
			#for:
		#for:
	#for:
	allow_list: list[str] = [value for value in allow_set]
	with open('data/generated/allow_list.json', 'w') as f:
		json.dump(allow_list, f, ensure_ascii=True, indent='\t')
	#with:
#def: