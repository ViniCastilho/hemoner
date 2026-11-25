from enum import StrEnum

class EntityLabel(StrEnum):
	BLANK_VALUE = 'blank_value'
	ABSOLUTE_VALUE = 'absolute_value'
	ABSOLUTE_REFERENCE_INTERVAL_POINT = 'absolute_reference_interval_point'
	ABSOLUTE_REFERENCE_INTERVAL_MIN = 'absolute_reference_interval_min'
	ABSOLUTE_REFERENCE_INTERVAL_MAX = 'absolute_reference_interval_max'
	RELATIVE_VALUE = 'relative_value'
	RELATIVE_REFERENCE_INTERVAL_POINT = 'relative_reference_interval_point'
	RELATIVE_REFERENCE_INTERVAL_MIN = 'relative_reference_interval_min'
	RELATIVE_REFERENCE_INTERVAL_MAX = 'relative_reference_interval_max'
	UNIT_OF_MEASURE = 'unit_of_measure'
	MAGNITUDE_MULTIPLIER = 'magnitude_multiplier' # milhões, et cetera
	ERYTHROCYTES = 'erythrocytes' # eritrócitos, hemácias
	HEMOGLOBIN = 'hemoglobin' # hemoglobina
	HEMATOCRIT = 'hematocrit' # hematócritos
	MEAN_CORPUSCULAR_VOLUME = 'mean_corpuscular_volume' # volume corpuscular médio
	MEAN_CORPUSCULAR_HEMOGLOBIN = 'mean_corpuscular_hemoglobin' # média corpuscular de hemoglobina
	MEAN_CORPUSCULAR_HEMOGLOBIN_CONCENTRATION = 'mean_corpuscular_hemoglobin_concentration' # concentração corpuscular média de hemoglobina
	RED_CELL_DISTRIBUTION_WIDTH = 'red_cell_distribution_width' # amplitude de distribuição dos glóbulos vermelhos
	LEUKOCYTES = 'leukocytes' # leucócitos
	BLASTS = 'blasts' # blastos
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