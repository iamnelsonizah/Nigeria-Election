"""
Nigeria Election Data Module
Sources: INEC official results, IFES Election Guide, ResearchGate datasets
Covers: Presidential, Gubernatorial, Senate, House of Reps (2011–2023)
"""

import pandas as pd
import numpy as np

# ─────────────────────────────────────────────
# NIGERIA STATES WITH GEOPOLITICAL ZONES
# ─────────────────────────────────────────────
STATES_ZONES = {
    "Abia": "South East", "Anambra": "South East", "Ebonyi": "South East",
    "Enugu": "South East", "Imo": "South East",
    "Akwa Ibom": "South South", "Bayelsa": "South South", "Cross River": "South South",
    "Delta": "South South", "Edo": "South South", "Rivers": "South South",
    "Ekiti": "South West", "Lagos": "South West", "Ogun": "South West",
    "Ondo": "South West", "Osun": "South West", "Oyo": "South West",
    "Benue": "North Central", "FCT": "North Central", "Kogi": "North Central",
    "Kwara": "North Central", "Nasarawa": "North Central", "Niger": "North Central",
    "Plateau": "North Central",
    "Adamawa": "North East", "Bauchi": "North East", "Borno": "North East",
    "Gombe": "North East", "Taraba": "North East", "Yobe": "North East",
    "Jigawa": "North West", "Kaduna": "North West", "Kano": "North West",
    "Katsina": "North West", "Kebbi": "North West", "Sokoto": "North West",
    "Zamfara": "North West",
}

STATES = list(STATES_ZONES.keys())

# ─────────────────────────────────────────────
# PRESIDENTIAL ELECTION DATA (2011–2023)
# Source: INEC official results. total_votes is every vote cast, including
# rejected ones. valid_votes leaves those out, and vote shares are based on it.
# ─────────────────────────────────────────────

PRESIDENTIAL_DATA = {
    2011: {
        "winner": "Goodluck Jonathan", "winner_party": "PDP",
        "registered_voters": 73_528_040, "total_votes": 39_469_484, "valid_votes": 38_209_978,
        "turnout_pct": 53.68,
        "results": {
            "PDP": 22_495_187, "CPC": 12_214_853, "ACN": 2_079_151,
            "ANPP": 917_012, "Others": 503_775
        }
    },
    2015: {
        "winner": "Muhammadu Buhari", "winner_party": "APC",
        "registered_voters": 67_422_005, "total_votes": 29_432_083, "valid_votes": 28_587_564,
        "turnout_pct": 43.65,
        "results": {
            "APC": 15_424_921, "PDP": 12_853_162, "Others": 309_481
        }
    },
    2019: {
        "winner": "Muhammadu Buhari", "winner_party": "APC",
        "registered_voters": 82_344_107, "total_votes": 28_614_190, "valid_votes": 27_324_583,
        "turnout_pct": 34.75,
        "results": {
            "APC": 15_191_847, "PDP": 11_262_978, "Others": 869_758
        }
    },
    2023: {
        "winner": "Bola Tinubu", "winner_party": "APC",
        "registered_voters": 93_469_008, "total_votes": 24_965_218, "valid_votes": 24_025_940,
        "turnout_pct": 26.71,
        "results": {
            "APC": 8_794_726, "PDP": 6_984_520, "LP": 6_101_533,
            "NNPP": 1_496_687, "Others": 648_474
        }
    }
}

# ─────────────────────────────────────────────
# STATE-LEVEL PRESIDENTIAL RESULTS (2015–2023)
# Source: results declared by INEC, as tabulated by Wikipedia (from INEC's
# summary of results), ThisDay and Legit.ng. "Others" is every other party.
# 2015 and 2019: the states add up exactly to INEC's national totals.
# 2023: PDP, LP and NNPP add up exactly. The published APC figures add up to
# 10,929 more than INEC's national total (0.12%) and "Others" to 4,858 more, so
# national figures always come from PRESIDENTIAL_DATA, never from this sum.
# ─────────────────────────────────────────────

STATE_PRESIDENTIAL_2023 = {
    "Abia": {"APC": 8_914, "PDP": 22_676, "LP": 327_095, "NNPP": 1_239, "Others": 10_113},
    "Adamawa": {"APC": 182_881, "PDP": 417_611, "LP": 105_648, "NNPP": 8_006, "Others": 16_994},
    "Akwa Ibom": {"APC": 160_620, "PDP": 214_012, "LP": 132_683, "NNPP": 7_796, "Others": 39_978},
    "Anambra": {"APC": 5_111, "PDP": 9_036, "LP": 584_621, "NNPP": 1_967, "Others": 13_126},
    "Bauchi": {"APC": 316_694, "PDP": 426_607, "LP": 27_373, "NNPP": 72_103, "Others": 10_739},
    "Bayelsa": {"APC": 42_572, "PDP": 68_818, "LP": 49_975, "NNPP": 540, "Others": 3_420},
    "Benue": {"APC": 310_468, "PDP": 130_081, "LP": 308_372, "NNPP": 4_740, "Others": 16_414},
    "Borno": {"APC": 252_282, "PDP": 190_921, "LP": 7_205, "NNPP": 4_626, "Others": 10_253},
    "Cross River": {"APC": 130_520, "PDP": 95_425, "LP": 179_917, "NNPP": 1_644, "Others": 9_462},
    "Delta": {"APC": 90_183, "PDP": 161_600, "LP": 341_866, "NNPP": 3_122, "Others": 18_570},
    "Ebonyi": {"APC": 42_402, "PDP": 13_503, "LP": 259_738, "NNPP": 1_661, "Others": 8_047},
    "Edo": {"APC": 144_471, "PDP": 89_585, "LP": 331_163, "NNPP": 2_743, "Others": 13_304},
    "Ekiti": {"APC": 201_494, "PDP": 89_554, "LP": 11_397, "NNPP": 264, "Others": 5_462},
    "Enugu": {"APC": 4_772, "PDP": 15_749, "LP": 428_640, "NNPP": 1_808, "Others": 5_455},
    "FCT": {"APC": 90_902, "PDP": 74_194, "LP": 281_717, "NNPP": 4_517, "Others": 8_741},
    "Gombe": {"APC": 146_977, "PDP": 319_123, "LP": 26_160, "NNPP": 10_520, "Others": 9_263},
    "Imo": {"APC": 66_406, "PDP": 30_234, "LP": 360_495, "NNPP": 1_552, "Others": 8_646},
    "Jigawa": {"APC": 421_390, "PDP": 386_587, "LP": 1_889, "NNPP": 98_234, "Others": 12_431},
    "Kaduna": {"APC": 399_293, "PDP": 554_360, "LP": 294_494, "NNPP": 92_969, "Others": 19_037},
    "Kano": {"APC": 517_341, "PDP": 131_716, "LP": 28_513, "NNPP": 997_279, "Others": 27_156},
    "Katsina": {"APC": 482_283, "PDP": 489_045, "LP": 6_376, "NNPP": 69_386, "Others": 11_583},
    "Kebbi": {"APC": 248_088, "PDP": 285_175, "LP": 10_682, "NNPP": 5_038, "Others": 10_539},
    "Kogi": {"APC": 240_751, "PDP": 145_104, "LP": 56_217, "NNPP": 4_238, "Others": 10_480},
    "Kwara": {"APC": 263_572, "PDP": 136_909, "LP": 31_166, "NNPP": 3_141, "Others": 35_203},
    "Lagos": {"APC": 572_606, "PDP": 75_750, "LP": 582_454, "NNPP": 8_442, "Others": 32_199},
    "Nasarawa": {"APC": 172_922, "PDP": 147_093, "LP": 191_361, "NNPP": 12_715, "Others": 16_475},
    "Niger": {"APC": 375_183, "PDP": 284_898, "LP": 80_452, "NNPP": 21_836, "Others": 16_299},
    "Ogun": {"APC": 341_554, "PDP": 123_831, "LP": 85_829, "NNPP": 2_200, "Others": 26_710},
    "Ondo": {"APC": 369_924, "PDP": 115_463, "LP": 47_350, "NNPP": 930, "Others": 20_286},
    "Osun": {"APC": 343_945, "PDP": 354_366, "LP": 23_283, "NNPP": 713, "Others": 10_896},
    "Oyo": {"APC": 449_884, "PDP": 182_977, "LP": 99_110, "NNPP": 4_095, "Others": 73_419},
    "Plateau": {"APC": 307_195, "PDP": 243_808, "LP": 466_272, "NNPP": 8_869, "Others": 62_026},
    "Rivers": {"APC": 231_591, "PDP": 88_468, "LP": 175_071, "NNPP": 1_322, "Others": 27_199},
    "Sokoto": {"APC": 285_444, "PDP": 288_679, "LP": 6_568, "NNPP": 1_300, "Others": 4_824},
    "Taraba": {"APC": 135_165, "PDP": 189_017, "LP": 146_315, "NNPP": 12_818, "Others": 16_043},
    "Yobe": {"APC": 151_459, "PDP": 198_567, "LP": 2_406, "NNPP": 18_270, "Others": 7_695},
    "Zamfara": {"APC": 298_396, "PDP": 193_978, "LP": 1_660, "NNPP": 4_044, "Others": 4_845},
}

STATE_PRESIDENTIAL_2019 = {
    "Abia": {"APC": 85_058, "PDP": 219_698, "Others": 18_535},
    "Adamawa": {"APC": 378_078, "PDP": 410_266, "Others": 23_190},
    "Akwa Ibom": {"APC": 175_429, "PDP": 395_832, "Others": 7_514},
    "Anambra": {"APC": 33_298, "PDP": 524_738, "Others": 47_698},
    "Bauchi": {"APC": 798_428, "PDP": 209_313, "Others": 16_566},
    "Bayelsa": {"APC": 118_821, "PDP": 197_933, "Others": 5_013},
    "Benue": {"APC": 347_668, "PDP": 356_817, "Others": 24_427},
    "Borno": {"APC": 836_496, "PDP": 71_788, "Others": 11_502},
    "Cross River": {"APC": 117_302, "PDP": 295_737, "Others": 8_862},
    "Delta": {"APC": 221_292, "PDP": 594_068, "Others": 14_402},
    "Ebonyi": {"APC": 90_726, "PDP": 258_573, "Others": 9_832},
    "Edo": {"APC": 267_842, "PDP": 275_691, "Others": 17_178},
    "Ekiti": {"APC": 219_231, "PDP": 154_032, "Others": 7_869},
    "Enugu": {"APC": 54_423, "PDP": 355_553, "Others": 11_038},
    "FCT": {"APC": 152_224, "PDP": 259_997, "Others": 11_730},
    "Gombe": {"APC": 402_961, "PDP": 138_484, "Others": 12_758},
    "Imo": {"APC": 140_463, "PDP": 334_923, "Others": 36_200},
    "Jigawa": {"APC": 794_738, "PDP": 289_895, "Others": 21_611},
    "Kaduna": {"APC": 993_445, "PDP": 649_612, "Others": 20_546},
    "Kano": {"APC": 1_464_768, "PDP": 391_593, "Others": 34_773},
    "Katsina": {"APC": 1_232_133, "PDP": 308_056, "Others": 15_284},
    "Kebbi": {"APC": 581_552, "PDP": 154_282, "Others": 20_771},
    "Kogi": {"APC": 285_894, "PDP": 218_207, "Others": 16_915},
    "Kwara": {"APC": 308_984, "PDP": 138_184, "Others": 12_508},
    "Lagos": {"APC": 580_825, "PDP": 448_015, "Others": 60_727},
    "Nasarawa": {"APC": 289_903, "PDP": 283_847, "Others": 7_028},
    "Niger": {"APC": 612_371, "PDP": 218_052, "Others": 21_514},
    "Ogun": {"APC": 281_762, "PDP": 194_655, "Others": 87_839},
    "Ondo": {"APC": 241_769, "PDP": 275_901, "Others": 38_324},
    "Osun": {"APC": 347_634, "PDP": 337_377, "Others": 29_671},
    "Oyo": {"APC": 365_229, "PDP": 366_690, "Others": 104_612},
    "Plateau": {"APC": 468_555, "PDP": 548_665, "Others": 17_633},
    "Rivers": {"APC": 150_710, "PDP": 473_971, "Others": 17_484},
    "Sokoto": {"APC": 490_333, "PDP": 361_604, "Others": 19_954},
    "Taraba": {"APC": 324_906, "PDP": 374_743, "Others": 13_228},
    "Yobe": {"APC": 497_914, "PDP": 50_763, "Others": 10_688},
    "Zamfara": {"APC": 438_682, "PDP": 125_423, "Others": 14_334},
}

STATE_PRESIDENTIAL_2015 = {
    "Abia": {"APC": 13_394, "PDP": 368_303, "Others": 9_348},
    "Adamawa": {"APC": 374_701, "PDP": 251_664, "Others": 9_653},
    "Akwa Ibom": {"APC": 58_411, "PDP": 953_304, "Others": 5_349},
    "Anambra": {"APC": 17_926, "PDP": 660_762, "Others": 9_896},
    "Bauchi": {"APC": 931_598, "PDP": 86_085, "Others": 2_655},
    "Bayelsa": {"APC": 5_194, "PDP": 361_209, "Others": 664},
    "Benue": {"APC": 373_961, "PDP": 303_737, "Others": 5_566},
    "Borno": {"APC": 473_543, "PDP": 25_640, "Others": 2_737},
    "Cross River": {"APC": 28_368, "PDP": 414_863, "Others": 7_283},
    "Delta": {"APC": 48_910, "PDP": 1_211_405, "Others": 7_458},
    "Ebonyi": {"APC": 19_518, "PDP": 323_653, "Others": 20_717},
    "Edo": {"APC": 208_469, "PDP": 286_869, "Others": 5_113},
    "Ekiti": {"APC": 120_331, "PDP": 176_466, "Others": 3_894},
    "Enugu": {"APC": 14_157, "PDP": 553_003, "Others": 6_013},
    "FCT": {"APC": 146_399, "PDP": 157_195, "Others": 3_211},
    "Gombe": {"APC": 361_245, "PDP": 96_873, "Others": 2_481},
    "Imo": {"APC": 133_253, "PDP": 559_185, "Others": 10_526},
    "Jigawa": {"APC": 885_988, "PDP": 142_904, "Others": 8_672},
    "Kaduna": {"APC": 1_127_760, "PDP": 484_085, "Others": 5_637},
    "Kano": {"APC": 1_903_999, "PDP": 215_779, "Others": 9_043},
    "Katsina": {"APC": 1_345_441, "PDP": 98_937, "Others": 5_048},
    "Kebbi": {"APC": 567_883, "PDP": 100_972, "Others": 8_148},
    "Kogi": {"APC": 264_851, "PDP": 149_987, "Others": 6_490},
    "Kwara": {"APC": 302_146, "PDP": 132_602, "Others": 5_332},
    "Lagos": {"APC": 792_460, "PDP": 632_327, "Others": 18_899},
    "Nasarawa": {"APC": 236_838, "PDP": 273_460, "Others": 1_249},
    "Niger": {"APC": 657_678, "PDP": 149_222, "Others": 6_771},
    "Ogun": {"APC": 308_290, "PDP": 207_950, "Others": 16_932},
    "Ondo": {"APC": 299_889, "PDP": 251_368, "Others": 9_799},
    "Osun": {"APC": 383_603, "PDP": 249_929, "Others": 9_083},
    "Oyo": {"APC": 528_620, "PDP": 303_376, "Others": 49_356},
    "Plateau": {"APC": 429_140, "PDP": 549_615, "Others": 3_633},
    "Rivers": {"APC": 69_238, "PDP": 1_487_075, "Others": 9_148},
    "Sokoto": {"APC": 671_926, "PDP": 152_199, "Others": 10_134},
    "Taraba": {"APC": 261_326, "PDP": 310_800, "Others": 7_551},
    "Yobe": {"APC": 446_265, "PDP": 25_526, "Others": 2_005},
    "Zamfara": {"APC": 612_202, "PDP": 144_833, "Others": 3_987},
}

# ─────────────────────────────────────────────
# REGISTERED VOTERS & TURNOUT BY STATE (2023)
# Registered: INEC's final 2023 register, which adds up to 93,469,008.
# Valid votes: the state results above. INEC's accredited voters per state were
# not available, so state turnout here is valid votes / registered voters.
# ─────────────────────────────────────────────
STATE_VOTER_DATA_2023 = {
    "Abia": {"registered": 2_120_808, "valid_votes": 370_037},
    "Adamawa": {"registered": 2_196_566, "valid_votes": 731_140},
    "Akwa Ibom": {"registered": 2_357_418, "valid_votes": 555_089},
    "Anambra": {"registered": 2_656_437, "valid_votes": 613_861},
    "Bauchi": {"registered": 2_749_268, "valid_votes": 853_516},
    "Bayelsa": {"registered": 1_056_862, "valid_votes": 165_325},
    "Benue": {"registered": 2_777_727, "valid_votes": 770_075},
    "Borno": {"registered": 2_513_281, "valid_votes": 465_287},
    "Cross River": {"registered": 1_766_466, "valid_votes": 416_968},
    "Delta": {"registered": 3_221_697, "valid_votes": 615_341},
    "Ebonyi": {"registered": 1_597_646, "valid_votes": 325_351},
    "Edo": {"registered": 2_501_081, "valid_votes": 581_266},
    "Ekiti": {"registered": 987_647, "valid_votes": 308_171},
    "Enugu": {"registered": 2_112_793, "valid_votes": 456_424},
    "FCT": {"registered": 1_570_307, "valid_votes": 460_071},
    "Gombe": {"registered": 1_575_794, "valid_votes": 512_043},
    "Imo": {"registered": 2_419_922, "valid_votes": 467_333},
    "Jigawa": {"registered": 2_351_298, "valid_votes": 920_531},
    "Kaduna": {"registered": 4_335_208, "valid_votes": 1_360_153},
    "Kano": {"registered": 5_921_370, "valid_votes": 1_702_005},
    "Katsina": {"registered": 3_516_719, "valid_votes": 1_058_673},
    "Kebbi": {"registered": 2_032_041, "valid_votes": 559_522},
    "Kogi": {"registered": 1_932_654, "valid_votes": 456_790},
    "Kwara": {"registered": 1_695_927, "valid_votes": 469_991},
    "Lagos": {"registered": 7_060_195, "valid_votes": 1_271_451},
    "Nasarawa": {"registered": 1_899_244, "valid_votes": 540_566},
    "Niger": {"registered": 2_698_344, "valid_votes": 778_668},
    "Ogun": {"registered": 2_688_305, "valid_votes": 580_124},
    "Ondo": {"registered": 1_991_344, "valid_votes": 553_953},
    "Osun": {"registered": 1_954_800, "valid_votes": 733_203},
    "Oyo": {"registered": 3_276_675, "valid_votes": 809_485},
    "Plateau": {"registered": 2_789_528, "valid_votes": 1_088_170},
    "Rivers": {"registered": 3_537_190, "valid_votes": 523_651},
    "Sokoto": {"registered": 2_172_056, "valid_votes": 586_815},
    "Taraba": {"registered": 2_022_374, "valid_votes": 499_358},
    "Yobe": {"registered": 1_485_146, "valid_votes": 378_397},
    "Zamfara": {"registered": 1_926_870, "valid_votes": 502_923},
}

# ─────────────────────────────────────────────
# NATIONAL ASSEMBLY SEATS (2011 to 2023)
# Source: INEC / IPU Parline
# ─────────────────────────────────────────────
# Seats as first declared or sworn in, before later court rulings moved some of them.
# Checked on 1 January 2027. The Senate has 109 seats and the House 360.
#   2023  INEC after the April supplementary elections, as reported by Freedom House
#         (House) and OrderPaper (Senate). A tribunal later moved one Senate seat from LP to PDP.
#   2019  House: IPU Parline. Senate: ElectionGuide.
#   2015  House: IPU Parline, citing INEC. Some papers give APC 225 and PDP 125, which
#         does not fit the members who sat. Senate: INEC's tables as quoted in papers;
#         IPU has PDP 48 and one seat vacant.
#   2011  House: INEC's list. IPU has slightly lower numbers with eight seats vacant.
#         Senate: IPU Parline.
NATIONAL_ASSEMBLY = {
    2023: {
        "Senate": {"APC": 59, "PDP": 36, "LP": 8, "NNPP": 2, "Others": 4},
        "House":  {"APC": 176, "PDP": 119, "LP": 35, "NNPP": 19, "Others": 11}
    },
    2019: {
        "Senate": {"APC": 64, "PDP": 44, "Others": 1},
        "House":  {"APC": 210, "PDP": 132, "Others": 18}
    },
    2015: {
        "Senate": {"APC": 60, "PDP": 49, "Others": 0},
        "House":  {"APC": 212, "PDP": 140, "Others": 8}
    },
    2011: {
        "Senate": {"PDP": 71, "ACN": 18, "CPC": 7, "ANPP": 7, "Others": 6},
        "House":  {"PDP": 203, "ACN": 69, "CPC": 38, "ANPP": 28, "Others": 22}
    },
}

# ─────────────────────────────────────────────
# GUBERNATORIAL RESULTS (2023)
# Source: INEC results
# ─────────────────────────────────────────────
# The election each state held in the 2023 cycle. Eight states vote on their own
# calendar, so "year" says which election a figure comes from: Anambra 2021,
# Ekiti and Osun 2022, Edo and Ondo 2024, and Imo, Kogi and Bayelsa in November 2023.
# Winners' votes as declared by INEC, checked on 1 January 2027 against press
# reports of each declaration. "party" is the one the winner ran for.
GOVERNORSHIP_2023 = {
    "Abia":       {"winner": "Alex Otti",      "party": "LP",  "votes": 175_467, "year": 2023},
    "Adamawa":    {"winner": "Ahmadu Fintiri",  "party": "PDP", "votes": 430_861, "year": 2023},
    "Akwa Ibom":  {"winner": "Umo Eno",         "party": "PDP", "votes": 354_348, "year": 2023},
    "Anambra":    {"winner": "Charles Soludo",  "party": "APGA","votes": 112_229, "year": 2021},
    "Bauchi":     {"winner": "Bala Mohammed",   "party": "PDP", "votes": 525_280, "year": 2023},
    "Bayelsa":    {"winner": "Douye Diri",       "party": "PDP", "votes": 175_196, "year": 2023},
    "Benue":      {"winner": "Hyacinth Alia",   "party": "APC", "votes": 473_933, "year": 2023},
    "Borno":      {"winner": "Babagana Zulum",  "party": "APC", "votes": 545_542, "year": 2023},
    "Cross River":{"winner": "Bassey Otu",      "party": "APC", "votes": 258_619, "year": 2023},
    "Delta":      {"winner": "Sheriff Oborevwori","party": "PDP","votes": 360_234, "year": 2023},
    "Ebonyi":     {"winner": "Francis Nwifuru", "party": "APC", "votes": 199_131, "year": 2023},
    "Edo":        {"winner": "Monday Okpebholo","party": "APC", "votes": 291_667, "year": 2024},
    "Ekiti":      {"winner": "Biodun Oyebanji",  "party": "APC", "votes": 187_057, "year": 2022},
    "Enugu":      {"winner": "Peter Mbah",       "party": "PDP", "votes": 160_895, "year": 2023},
    "FCT":        {"winner": "N/A (FCT Minister)",  "party": "N/A","votes": 0, "year": None},
    "Gombe":      {"winner": "Muhammadu Yahaya", "party": "APC", "votes": 342_821, "year": 2023},
    "Imo":        {"winner": "Hope Uzodimma",    "party": "APC", "votes": 540_308, "year": 2023},
    "Jigawa":     {"winner": "Umar Namadi",      "party": "APC", "votes": 618_449, "year": 2023},
    "Kaduna":     {"winner": "Uba Sani",         "party": "APC", "votes": 730_002, "year": 2023},
    "Kano":       {"winner": "Abba Kabir Yusuf", "party": "NNPP","votes": 1_019_602, "year": 2023},
    "Katsina":    {"winner": "Dikko Radda",      "party": "APC", "votes": 859_892, "year": 2023},
    "Kebbi":      {"winner": "Nasir Idris",      "party": "APC", "votes": 409_225, "year": 2023},
    "Kogi":       {"winner": "Usman Ododo",      "party": "APC", "votes": 446_237, "year": 2023},
    "Kwara":      {"winner": "AbdulRahman AbdulRazaq","party": "APC","votes": 273_424, "year": 2023},
    "Lagos":      {"winner": "Babajide Sanwo-Olu","party": "APC","votes": 762_134, "year": 2023},
    "Nasarawa":   {"winner": "Abdullahi Sule",   "party": "APC", "votes": 347_209, "year": 2023},
    "Niger":      {"winner": "Umar Bago",        "party": "APC", "votes": 469_896, "year": 2023},
    "Ogun":       {"winner": "Dapo Abiodun",     "party": "APC", "votes": 276_298, "year": 2023},
    "Ondo":       {"winner": "Lucky Aiyedatiwa", "party": "APC", "votes": 366_781, "year": 2024},
    "Osun":       {"winner": "Ademola Adeleke",  "party": "PDP", "votes": 403_371, "year": 2022},
    "Oyo":        {"winner": "Seyi Makinde",     "party": "PDP", "votes": 563_756, "year": 2023},
    "Plateau":    {"winner": "Caleb Mutfwang",   "party": "PDP", "votes": 525_299, "year": 2023},
    "Rivers":     {"winner": "Siminalayi Fubara","party": "PDP", "votes": 302_614, "year": 2023},
    "Sokoto":     {"winner": "Ahmed Aliyu",      "party": "APC", "votes": 453_661, "year": 2023},
    "Taraba":     {"winner": "Agbu Kefas",       "party": "PDP", "votes": 257_926, "year": 2023},
    "Yobe":       {"winner": "Mai Mala Buni",    "party": "APC", "votes": 317_113, "year": 2023},
    "Zamfara":    {"winner": "Dauda Lawal",      "party": "PDP", "votes": 377_726, "year": 2023},
}

# ─────────────────────────────────────────────
# VOTER REGISTRATION TREND (2011–2023)
# Source: INEC official figures
# ─────────────────────────────────────────────
VOTER_REGISTRATION_TREND = {
    2011: 73_528_040,
    2015: 67_422_005,
    2019: 82_344_107,
    2023: 93_469_008,
}

TURNOUT_TREND = {
    2011: 53.68,
    2015: 43.65,
    2019: 34.75,
    2023: 26.71,
}

# ─────────────────────────────────────────────
# HELPER FUNCTIONS TO BUILD DATAFRAMES
# ─────────────────────────────────────────────

def get_presidential_summary():
    rows = []
    for year, data in PRESIDENTIAL_DATA.items():
        for party, votes in data["results"].items():
            rows.append({
                "Year": year,
                "Party": party,
                "Votes": votes,
                "Pct": round(votes / data["valid_votes"] * 100, 2),
                "Registered": data["registered_voters"],
                "Total_Votes": data["total_votes"],
                "Turnout": data["turnout_pct"],
                "Winner": data["winner"],
                "Winner_Party": data["winner_party"]
            })
    return pd.DataFrame(rows)


def get_state_results(year=2023):
    mapping = {2023: STATE_PRESIDENTIAL_2023, 2019: STATE_PRESIDENTIAL_2019, 2015: STATE_PRESIDENTIAL_2015}
    data = mapping.get(year, STATE_PRESIDENTIAL_2023)
    rows = []
    for state, votes in data.items():
        total = sum(votes.values())
        winner_party = max((p for p in votes if p != "Others"), key=votes.get)
        row = {"State": state, "Zone": STATES_ZONES.get(state, "Unknown"),
               "Total_Votes": total, "Winner_Party": winner_party, "Year": year}
        for p, v in votes.items():
            row[p] = v
            row[f"{p}_pct"] = round(v / total * 100, 2) if total > 0 else 0
        rows.append(row)
    df = pd.DataFrame(rows)
    # Fill missing party columns with 0
    for col in ["APC", "PDP", "LP", "NNPP"]:
        if col not in df.columns:
            df[col] = 0
        if f"{col}_pct" not in df.columns:
            df[f"{col}_pct"] = 0.0
    return df


def get_turnout_df():
    rows = []
    for year, reg in VOTER_REGISTRATION_TREND.items():
        rows.append({
            "Year": year,
            "Registered": reg,
            "Turnout_Pct": TURNOUT_TREND[year],
            "Votes_Cast": int(reg * TURNOUT_TREND[year] / 100)
        })
    return pd.DataFrame(rows)


def get_assembly_df():
    rows = []
    for year, chambers in NATIONAL_ASSEMBLY.items():
        for chamber, parties in chambers.items():
            total = sum(parties.values())
            for party, seats in parties.items():
                rows.append({
                    "Year": year, "Chamber": chamber, "Party": party,
                    "Seats": seats, "Total_Seats": total,
                    "Seat_Pct": round(seats / total * 100, 1)
                })
    return pd.DataFrame(rows)


def get_governorship_df():
    rows = []
    for state, data in GOVERNORSHIP_2023.items():
        rows.append({
            "State": state, "Zone": STATES_ZONES.get(state, "Unknown"),
            "Governor": data["winner"], "Party": data["party"], "Votes": data["votes"],
            "Year": data["year"]
        })
    return pd.DataFrame(rows)


def get_zone_summary(year=2023):
    df = get_state_results(year)
    zones = []
    for zone, grp in df.groupby("Zone"):
        total = grp["Total_Votes"].sum()
        apc = grp["APC"].sum() if "APC" in grp else 0
        pdp = grp["PDP"].sum() if "PDP" in grp else 0
        lp  = grp["LP"].sum()  if "LP"  in grp else 0
        nnpp= grp["NNPP"].sum()if "NNPP"in grp else 0
        dominant = max({"APC": apc, "PDP": pdp, "LP": lp, "NNPP": nnpp}, key=lambda k: {"APC":apc,"PDP":pdp,"LP":lp,"NNPP":nnpp}[k])
        zones.append({"Zone": zone, "Total_Votes": total, "APC": apc, "PDP": pdp,
                      "LP": lp, "NNPP": nnpp, "Dominant_Party": dominant})
    return pd.DataFrame(zones)


# ─────────────────────────────────────────────
# SOCIO-ECONOMIC & DEMOGRAPHIC DATA BY STATE
# Sources: NBS, World Bank Nigeria, UNDP HDI
# ─────────────────────────────────────────────
STATE_DEMOGRAPHICS = {
    "Abia":        {"literacy_rate": 75.1, "poverty_rate": 31.2, "gdp_billion_naira": 1_420, "population_million": 3.73, "unemployment_rate": 21.0},
    "Adamawa":     {"literacy_rate": 42.8, "poverty_rate": 75.4, "gdp_billion_naira": 980,  "population_million": 4.25, "unemployment_rate": 32.5},
    "Akwa Ibom":   {"literacy_rate": 74.2, "poverty_rate": 27.1, "gdp_billion_naira": 3_870, "population_million": 5.48, "unemployment_rate": 18.4},
    "Anambra":     {"literacy_rate": 75.5, "poverty_rate": 14.8, "gdp_billion_naira": 2_680, "population_million": 5.53, "unemployment_rate": 15.9},
    "Bauchi":      {"literacy_rate": 25.3, "poverty_rate": 61.5, "gdp_billion_naira": 820,  "population_million": 6.54, "unemployment_rate": 41.4},
    "Bayelsa":     {"literacy_rate": 71.6, "poverty_rate": 22.6, "gdp_billion_naira": 2_140, "population_million": 2.28, "unemployment_rate": 23.5},
    "Benue":       {"literacy_rate": 59.8, "poverty_rate": 33.1, "gdp_billion_naira": 1_150, "population_million": 5.74, "unemployment_rate": 14.3},
    "Borno":       {"literacy_rate": 14.5, "poverty_rate": 70.1, "gdp_billion_naira": 640,  "population_million": 5.86, "unemployment_rate": 44.1},
    "Cross River": {"literacy_rate": 67.3, "poverty_rate": 38.7, "gdp_billion_naira": 1_240, "population_million": 3.87, "unemployment_rate": 20.7},
    "Delta":       {"literacy_rate": 70.9, "poverty_rate": 33.9, "gdp_billion_naira": 5_610, "population_million": 5.66, "unemployment_rate": 25.0},
    "Ebonyi":      {"literacy_rate": 64.1, "poverty_rate": 56.0, "gdp_billion_naira": 580,  "population_million": 2.88, "unemployment_rate": 23.3},
    "Edo":         {"literacy_rate": 72.6, "poverty_rate": 43.0, "gdp_billion_naira": 2_070, "population_million": 4.24, "unemployment_rate": 22.0},
    "Ekiti":       {"literacy_rate": 74.4, "poverty_rate": 28.4, "gdp_billion_naira": 680,  "population_million": 3.27, "unemployment_rate": 12.3},
    "Enugu":       {"literacy_rate": 73.9, "poverty_rate": 58.1, "gdp_billion_naira": 1_530, "population_million": 4.41, "unemployment_rate": 20.5},
    "FCT":         {"literacy_rate": 82.3, "poverty_rate": 38.7, "gdp_billion_naira": 8_920, "population_million": 3.56, "unemployment_rate": 14.8},
    "Gombe":       {"literacy_rate": 30.1, "poverty_rate": 62.3, "gdp_billion_naira": 520,  "population_million": 3.26, "unemployment_rate": 35.0},
    "Imo":         {"literacy_rate": 73.5, "poverty_rate": 28.9, "gdp_billion_naira": 1_390, "population_million": 5.41, "unemployment_rate": 27.6},
    "Jigawa":      {"literacy_rate": 18.4, "poverty_rate": 87.0, "gdp_billion_naira": 620,  "population_million": 5.83, "unemployment_rate": 35.9},
    "Kaduna":      {"literacy_rate": 42.5, "poverty_rate": 56.5, "gdp_billion_naira": 2_870, "population_million": 8.25, "unemployment_rate": 30.3},
    "Kano":        {"literacy_rate": 38.6, "poverty_rate": 55.1, "gdp_billion_naira": 3_450, "population_million": 13.08, "unemployment_rate": 30.2},
    "Katsina":     {"literacy_rate": 22.7, "poverty_rate": 56.4, "gdp_billion_naira": 1_020, "population_million": 7.83, "unemployment_rate": 36.7},
    "Kebbi":       {"literacy_rate": 16.5, "poverty_rate": 50.2, "gdp_billion_naira": 610,  "population_million": 4.44, "unemployment_rate": 27.0},
    "Kogi":        {"literacy_rate": 63.0, "poverty_rate": 32.8, "gdp_billion_naira": 850,  "population_million": 4.47, "unemployment_rate": 19.0},
    "Kwara":       {"literacy_rate": 60.5, "poverty_rate": 30.5, "gdp_billion_naira": 1_060, "population_million": 3.19, "unemployment_rate": 11.0},
    "Lagos":       {"literacy_rate": 92.0, "poverty_rate": 4.5,  "gdp_billion_naira": 33_680,"population_million": 15.39, "unemployment_rate": 14.6},
    "Nasarawa":    {"literacy_rate": 48.7, "poverty_rate": 44.0, "gdp_billion_naira": 550,  "population_million": 2.52, "unemployment_rate": 20.0},
    "Niger":       {"literacy_rate": 25.4, "poverty_rate": 65.6, "gdp_billion_naira": 1_100, "population_million": 5.56, "unemployment_rate": 29.0},
    "Ogun":        {"literacy_rate": 74.0, "poverty_rate": 9.8,  "gdp_billion_naira": 3_410, "population_million": 5.22, "unemployment_rate": 9.5},
    "Ondo":        {"literacy_rate": 71.4, "poverty_rate": 12.5, "gdp_billion_naira": 1_620, "population_million": 4.67, "unemployment_rate": 10.7},
    "Osun":        {"literacy_rate": 72.3, "poverty_rate": 8.5,  "gdp_billion_naira": 1_320, "population_million": 4.71, "unemployment_rate": 6.5},
    "Oyo":         {"literacy_rate": 70.8, "poverty_rate": 14.9, "gdp_billion_naira": 3_650, "population_million": 7.84, "unemployment_rate": 8.7},
    "Plateau":     {"literacy_rate": 57.5, "poverty_rate": 55.1, "gdp_billion_naira": 910,  "population_million": 4.20, "unemployment_rate": 24.6},
    "Rivers":      {"literacy_rate": 77.0, "poverty_rate": 21.5, "gdp_billion_naira": 7_830, "population_million": 7.30, "unemployment_rate": 19.5},
    "Sokoto":      {"literacy_rate": 15.0, "poverty_rate": 81.2, "gdp_billion_naira": 680,  "population_million": 4.99, "unemployment_rate": 26.8},
    "Taraba":      {"literacy_rate": 35.6, "poverty_rate": 67.7, "gdp_billion_naira": 520,  "population_million": 2.89, "unemployment_rate": 20.3},
    "Yobe":        {"literacy_rate": 12.1, "poverty_rate": 72.3, "gdp_billion_naira": 450,  "population_million": 3.29, "unemployment_rate": 38.2},
    "Zamfara":     {"literacy_rate": 17.5, "poverty_rate": 73.9, "gdp_billion_naira": 540,  "population_million": 4.52, "unemployment_rate": 36.5},
}


# ─────────────────────────────────────────────
# ELECTORAL TRIBUNAL / LITIGATION TRACKER
# Sources: Premium Times, Channels TV, INEC
# ─────────────────────────────────────────────
TRIBUNAL_CASES = [
    # 2023 Cases
    {
        "year": 2023, "seat": "Presidential", "state": "National",
        "petitioner": "Atiku Abubakar / PDP", "respondent": "Bola Tinubu / APC",
        "status": "Resolved", "outcome": "Petition dismissed — Tinubu's election upheld by Supreme Court",
        "arguments": "Allegations of non-compliance with Electoral Act, certificate forgery, and BVAS failures.",
        "date": "2023-10-26", "severity": "Critical"
    },
    {
        "year": 2023, "seat": "Presidential", "state": "National",
        "petitioner": "Peter Obi / LP", "respondent": "Bola Tinubu / APC",
        "status": "Resolved", "outcome": "Petition dismissed — Tinubu's election upheld by Supreme Court",
        "arguments": "Alleged over-voting, voter suppression, and INEC server manipulation.",
        "date": "2023-10-26", "severity": "Critical"
    },
    {
        "year": 2023, "seat": "Governorship", "state": "Kano",
        "petitioner": "APC", "respondent": "Abba Kabir Yusuf / NNPP",
        "status": "Resolved", "outcome": "Tribunal upheld NNPP victory after APC challenged irregularities",
        "arguments": "Allegations of ballot stuffing and manipulation of INEC result sheets.",
        "date": "2023-12-20", "severity": "High"
    },
    {
        "year": 2023, "seat": "Governorship", "state": "Abia",
        "petitioner": "PDP", "respondent": "Alex Otti / LP",
        "status": "Resolved", "outcome": "LP victory upheld on appeal — first LP governor",
        "arguments": "PDP alleged voter irregularities and BVAS malfunction.",
        "date": "2024-01-25", "severity": "High"
    },
    {
        "year": 2023, "seat": "Governorship", "state": "Adamawa",
        "petitioner": "APC", "respondent": "Ahmadu Fintiri / PDP",
        "status": "Resolved", "outcome": "PDP victory upheld after supplementary election was initially nullified",
        "arguments": "Disputed supplementary election results and INEC compliance issues.",
        "date": "2024-01-26", "severity": "High"
    },
    {
        "year": 2023, "seat": "Governorship", "state": "Plateau",
        "petitioner": "APC", "respondent": "Caleb Mutfwang / PDP",
        "status": "Resolved", "outcome": "APC won at tribunal, overturned by Appeal Court restoring PDP",
        "arguments": "Contested vote tallies and non-compliance in several LGAs.",
        "date": "2024-03-13", "severity": "Critical"
    },
    {
        "year": 2023, "seat": "Governorship", "state": "Zamfara",
        "petitioner": "APC", "respondent": "Dauda Lawal / PDP",
        "status": "Resolved", "outcome": "PDP governor declared rightful winner by Appeal Court",
        "arguments": "Allegations of over-voting and BVAS non-compliance.",
        "date": "2024-02-09", "severity": "Medium"
    },
    {
        "year": 2023, "seat": "Governorship", "state": "Enugu",
        "petitioner": "LP", "respondent": "Peter Mbah / PDP",
        "status": "Resolved", "outcome": "PDP victory upheld by tribunal and appeal court",
        "arguments": "LP alleged massive disenfranchisement and result manipulation.",
        "date": "2024-01-30", "severity": "Medium"
    },
    {
        "year": 2023, "seat": "Senate", "state": "Rivers",
        "petitioner": "PDP", "respondent": "APC",
        "status": "Resolved", "outcome": "Multiple senatorial results contested — mixed rulings",
        "arguments": "Violence-related disenfranchisement and result sheet tampering.",
        "date": "2024-02-15", "severity": "Medium"
    },
    # 2019 Cases
    {
        "year": 2019, "seat": "Presidential", "state": "National",
        "petitioner": "Atiku Abubakar / PDP", "respondent": "Muhammadu Buhari / APC",
        "status": "Resolved", "outcome": "Buhari's election upheld by Supreme Court",
        "arguments": "Allegations of server manipulation, certificate qualifications, and over-voting.",
        "date": "2019-10-30", "severity": "Critical"
    },
    {
        "year": 2019, "seat": "Governorship", "state": "Osun",
        "petitioner": "PDP", "respondent": "Gboyega Oyetola / APC",
        "status": "Resolved", "outcome": "Supplementary election result upheld for APC",
        "arguments": "Vote suppression and inconclusive declaration challenged by PDP.",
        "date": "2019-03-22", "severity": "High"
    },
    {
        "year": 2019, "seat": "Governorship", "state": "Imo",
        "petitioner": "APC (Hope Uzodimma)", "respondent": "Emeka Ihedioha / PDP",
        "status": "Resolved", "outcome": "Supreme Court controversially reversed result — APC declared winner",
        "arguments": "Disputed votes from 388 polling units excluded by INEC were reinstated by SC.",
        "date": "2020-01-14", "severity": "Critical"
    },
    {
        "year": 2019, "seat": "Governorship", "state": "Rivers",
        "petitioner": "APC", "respondent": "Nyesom Wike / PDP",
        "status": "Resolved", "outcome": "PDP victory upheld — APC candidacy was invalid",
        "arguments": "APC was disqualified from fielding candidates due to invalid primaries.",
        "date": "2019-12-30", "severity": "High"
    },
    # 2015 Cases
    {
        "year": 2015, "seat": "Presidential", "state": "National",
        "petitioner": "Goodluck Jonathan / PDP", "respondent": "Muhammadu Buhari / APC",
        "status": "No Petition", "outcome": "Jonathan conceded — no presidential petition filed",
        "arguments": "Historic concession call marked the first peaceful transfer of power.",
        "date": "2015-03-31", "severity": "Positive"
    },
    {
        "year": 2015, "seat": "Governorship", "state": "Rivers",
        "petitioner": "APC", "respondent": "Nyesom Wike / PDP",
        "status": "Resolved", "outcome": "PDP victory upheld by tribunal",
        "arguments": "APC alleged violence and vote manipulation in multiple LGAs.",
        "date": "2016-02-20", "severity": "Medium"
    },
    {
        "year": 2015, "seat": "Governorship", "state": "Taraba",
        "petitioner": "APC", "respondent": "Darius Ishaku / PDP",
        "status": "Resolved", "outcome": "PDP victory upheld by Appeal Court",
        "arguments": "Disputes about INEC's declaration of results in contested LGAs.",
        "date": "2016-01-18", "severity": "Medium"
    },
]


# ─────────────────────────────────────────────
# HELPER: DEMOGRAPHICS MERGED WITH TURNOUT
# ─────────────────────────────────────────────

def get_demographics_df():
    """Merge demographic data with 2023 voter turnout and party results."""
    rows = []
    state_results = get_state_results(2023)
    for state, demo in STATE_DEMOGRAPHICS.items():
        voter = STATE_VOTER_DATA_2023.get(state, {})
        reg = voter.get("registered", 0)
        acc = voter.get("valid_votes", 0)
        turnout_pct = round(acc / reg * 100, 1) if reg > 0 else 0

        # Get party vote shares for this state
        sr = state_results[state_results["State"] == state]
        apc_pct = float(sr["APC_pct"].iloc[0]) if not sr.empty and "APC_pct" in sr.columns else 0
        pdp_pct = float(sr["PDP_pct"].iloc[0]) if not sr.empty and "PDP_pct" in sr.columns else 0
        lp_pct = float(sr["LP_pct"].iloc[0]) if not sr.empty and "LP_pct" in sr.columns else 0

        rows.append({
            "State": state,
            "Zone": STATES_ZONES.get(state, "Unknown"),
            "Literacy_Rate": demo["literacy_rate"],
            "Poverty_Rate": demo["poverty_rate"],
            "GDP_Billion": demo["gdp_billion_naira"],
            "Population_M": demo["population_million"],
            "Unemployment": demo["unemployment_rate"],
            "Turnout_Pct": turnout_pct,
            "Registered": reg,
            "Valid_Votes": acc,
            "APC_Pct": apc_pct,
            "PDP_Pct": pdp_pct,
            "LP_Pct": lp_pct,
        })
    return pd.DataFrame(rows)


def get_tribunal_cases(year=None):
    """Return tribunal cases, optionally filtered by year."""
    if year:
        return [c for c in TRIBUNAL_CASES if c["year"] == year]
    return TRIBUNAL_CASES


def simulate_election(zone_turnout_adjustments, party_swing=None):
    """
    Run a what-if simulation on the 2023 presidential election.
    
    zone_turnout_adjustments: dict mapping zone name -> new turnout percentage
    party_swing: dict mapping party -> percentage swing (+ gains, - losses)
    
    Returns simulated vote totals and winner.
    """
    df = get_state_results(2023).copy()
    parties = ["APC", "PDP", "LP", "NNPP"]
    
    # Apply turnout adjustments per zone
    for zone, new_turnout_pct in (zone_turnout_adjustments or {}).items():
        mask = df["Zone"] == zone
        for idx in df[mask].index:
            state = df.loc[idx, "State"]
            voter = STATE_VOTER_DATA_2023.get(state, {})
            reg = voter.get("registered", 0)
            old_acc = voter.get("valid_votes", 0)
            
            if reg > 0:
                new_acc = int(reg * new_turnout_pct / 100)
                scale = new_acc / old_acc if old_acc > 0 else 1
                for p in parties:
                    if p in df.columns:
                        df.loc[idx, p] = int(df.loc[idx, p] * scale)
                df.loc[idx, "Total_Votes"] = int(df.loc[idx, [p for p in parties if p in df.columns]].sum())

    # Apply party swing percentages
    if party_swing:
        for p, swing_pct in party_swing.items():
            if p in df.columns:
                df[p] = (df[p] * (1 + swing_pct / 100)).astype(int)
        for idx in df.index:
            df.loc[idx, "Total_Votes"] = int(df.loc[idx, [p for p in parties if p in df.columns]].sum())

    # Aggregate results
    results = {}
    for p in parties:
        if p in df.columns:
            results[p] = int(df[p].sum())
    
    total_votes = sum(results.values())
    winner_party = max(results, key=results.get) if results else "N/A"
    
    # Zone breakdown
    zone_results = []
    for zone, grp in df.groupby("Zone"):
        z = {"Zone": zone, "Total_Votes": int(grp["Total_Votes"].sum())}
        for p in parties:
            if p in grp.columns:
                z[p] = int(grp[p].sum())
        zone_results.append(z)
    
    return {
        "total_votes": total_votes,
        "results": results,
        "winner_party": winner_party,
        "pct": {p: round(v / total_votes * 100, 2) if total_votes > 0 else 0 for p, v in results.items()},
        "zone_results": zone_results,
        "state_results": df.to_dict(orient="records"),
    }

