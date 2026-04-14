import os;
from tqdm import tqdm;
import spacy;
from spacy.tokens import DocBin;

def convert_training_data(data: list[tuple]):
    nlp = spacy.blank('pt');
    db = DocBin();
    for text_value, entry_ents in data:
        doc = nlp.make_doc(text_value);
        entities = [];
        for idx_begin, idx_end, label in entry_ents['entities']:
            span = doc.char_span(idx_begin, idx_end, label=label, alignment_mode='contract');
            if not span is None: entities.append(span);
        #for:
        doc.ents = entities;
        db.add(doc);
    #for:
    db.to_disk('train.spacy');
#def: