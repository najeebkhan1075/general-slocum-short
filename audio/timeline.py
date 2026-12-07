# General Slocum picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 4.362, 2: 7.645, 3: 13.057, 4: 16.69, 5: 21.022, 6: 26.493, 7: 30.738, 8: 34.138, 9: 38.325, 10: 41.753, 11: 45.153, 12: 47.707, 13: 52.127, 14: 55.818, 15: 60.355, 16: 63.026}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[2]                       # 5.729 hook -> setting
SETTING_END = SENT[4]                    # 14.004 dangerous secret
HOOP = SENT[4]
SLIP = SENT[5]                           # nobody tested
BURST_SENT = SENT[7]                     # roll sentence (dropout)
BURST = SENT[7]                             # final list begins
NOWARN = SENT[5]
BLAST = SENT[7]                             # capsize completes
WALL = SENT[7] + 1.5
GALLONS = SENT[9]
WAVE = SENT[6]
TEA = SENT[11]
WAKE = SENT[10]
SNAP = SENT[7]
DIED2 = SENT[13]
LUCKILY = SENT[9]
UNLUCKY = SENT[10]
VAT = SENT[11]
HOOPS = SENT[11]
STRAIN = SENT[12]
BALLOON = SENT[11]
POP = SENT[12] + 1.0                              # bookcase tips
AFTER = SENT[13]
CENTURY = SENT[14]
THEATRE = SENT[15]
STILL = SENT[15]
END = DUR

# music dropout: silent from the impact sentence through the deadpan start
QUAKE = BURST_SENT
DROPOUT_START = QUAKE
RETURN = LUCKILY
CRASH = SNAP
BOWL_ANALOGY = BALLOON
LAKE = THEATRE

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
