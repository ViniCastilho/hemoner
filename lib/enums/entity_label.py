from enum import Enum

class EntityLabel(Enum):
	UNRECOGNIZED = 'unrecognized'
	BLANK_VALUE = 'blank_value'
	ABSOLUTE_VALUE = 'absolute_value'
	ABSOLUTE_REFERENCE_VALUE = 'absolute_reference_value' # exemplo: 128 a 256
	ABSOLUTE_REFERENCE_VALUE_BEGIN = 'absolute_reference_value_begin' # exemplo: 128
	ABSOLUTE_REFERENCE_VALUE_END = 'absolute_reference_value_end' # exemplo: 256
	RELATIVE_VALUE = 'relative_value'
	RELATIVE_REFERENCE_VALUE = 'relative_reference_value' # exemplo: 16 a 32
	RELATIVE_REFERENCE_VALUE_BEGIN = 'relative_reference_value_begin' # exemplo: 16
	RELATIVE_REFERENCE_VALUE_END = 'relative_reference_value_end' # exemplo: 32
	UNIT_OF_MEASURE = 'unit_of_measure'
	MAGNITUDE_MULTIPLIER = 'magnitude_multiplier' # milhões, et cetera
	ERYTHROCYTES = 'erythrocytes' # eritrócitoshemácias
	HEMOGLOBIN = 'hemoglobin' # hemoglobina
	HEMATOCRIT = 'hematocrit' # hematócritos
	MEAN_CORPUSCULAR_VOLUME = 'mean_corpuscular_volume' # volume corpuscular médio
	MEAN_CORPUSCULAR_HEMOGLOBIN = 'mean_corpuscular_hemoglobin' # média corpuscular de hemoglobina
	MEAN_CORPUSCULAR_HEMOGLOBIN_CONCENTRATION = 'mean_corpuscular_hemoglobin_concentration' # concentração corpuscular média de hemoglobina
	RED_CELL_DISTRIBUTION_WIDTH = 'red_cell_distribution_width' # amplitude de distribuição dos glóbulos vermelhos
	LEUKOCYTES = 'leukocytes' # leucócitos
	NEUTROPHILS = 'neutrophils' # neutrófilos
	MYELOCYTES = 'myelocytes' # mielócitos
	PROMYELOCYTES = 'promyelocytes' # promielócitos
	METAMYELOCYTES = 'metamyelocytes' # metamielócitos
	BAND_NEUTROPHILS = 'band_neutrophils' # bastonetes
	SEGMENTED_NEUTROPHILS = 'segmented_neutrophils' # segmentados
	EOSINOPHILS = 'eosinophils' # eosinófilos
	BASOPHILS = 'basophils' # basófilos
	LYMPHOCYTES = 'lymphocytes' # linfócitos
	ATYPICAL_LYMPHOCYTES = 'atypical_lymphocytes' # linfócitos atípicos
	MONOCYTES = 'monocytes' # monócitos
	PLASMOCYTES = 'plasmocytes' # plasmócitos
	PLATELETS = 'platelets' # plaquetas
	MEAN_PLATELET_VOLUME = 'mean_platelet_volume' # volume plaquetário médio
	OTHER_CELLS = 'other_cells' # outras?
#class: