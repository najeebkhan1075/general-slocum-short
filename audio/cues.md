# General Slocum - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,213,606 samples = 66.950 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.3 LU, max momentary -8.5 LUFS, max short-term -12.6 LUFS
- Stems: voice -13.6 LUFS, music -23.9 LUFS, sfx -32.3 LUFS (voice gain +7.29 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 5.34 dB, active (>0.1 dB) on 19.20 % of samples, >0.5 dB on 9.56 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.2 LUFS
  Loudness range:
    LRA:         2.3 LU
    Threshold: -34.2 LUFS
    LRA low:   -15.3 LUFS
    LRA high:  -13.0 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-7.64 | -13.0 | -22.5 | -42.5 | -22.4 | 9.5 | 10.5 | 4.6 |
| setting | 7.64-16.69 | -13.5 | -24.0 | -30.7 | -23.2 | 9.8 | 9.6 | 5.1 |
| action | 16.69-30.74 | -12.9 | -23.7 | -36.2 | -24.7 | 11.8 | 17.5 | 5.9 |
| burst (dropout) | 30.74-38.33 | -13.9 | -22.2 | -28.9 | -21.4 | 7.5 | 6.8 | 2.6 |
| return | 38.33-45.15 | -13.6 | -25.6 | -33.1 | -24.9 | 11.4 | 9.9 | 4.5 |
| bowl | 45.15-52.13 | -13.8 | -25.3 | -30.1 | -24.5 | 10.7 | 10.2 | 4.8 |
| consequence | 52.13-60.35 | -14.6 | -25.1 | -42.6 | -25.1 | 10.5 | 10.8 | 4.9 |
| callback | 60.35-66.95 | -14.3 | -38.1 | -38.7 | -38.2 | 24.0 | 25.9 | 20.6 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -12.0, setting -9.8, action -6.4, return -10.7, bowl -9.7, consequence -11.0, callback +33.0, dropout -6.4.

Rides (music only, dB): 5.90-6.50 s -3.0, 23.70-24.30 s -4.0, 58.20-59.10 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'killed eight people.' |
| 6.90 | 207 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under the great vat holding thousands of barrels of porter |
| 16.00 | 480 | action: soft oompah as Crick watches the hoop, snare roll crescendo into the dead stop |
| 18.10 | 543 | DEAD STOP on the burst - music silent through the burst, the wave and the deadpan |
| 42.35 | 1270 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes on 'Luckily, the brewery survived...' |
| 54.50 | 1635 | balloon: music-box theme A1 over the balloon analogy |
| 57.00 | 1710 | consequence: march returns soft, 6 whistlers, theme A1-A2 |
| 63.40 | 1902 | callback: relaxed swung version, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.20 | 2016 | final Bb chord on 'drowned in beer', rings out, faded to silence at 67.60 |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.6 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | forest town air: breeze, river, distant birds (hook-setting) | -29 | -29.0 | -42.6 | +0.00 |
| 2 | 7.645 | 229.3 | family_murmur | dock crowd murmur | -10 | -16.0 | -29.6 | +0.00 |
| 3 | 21.022 | 630.7 | warning_clank | waiting ship: metal clank on dock | -7 | -13.0 | -26.6 | +0.00 |
| 4 | 26.493 | 794.8 | fall_whistle | great wave whoosh | -6 | -12.0 | -25.6 | +0.00 |
| 5 | 30.738 | 922.1 | amb_blast (bed, integrated) | typhoon wind and sea rumble bed | -18 | -18.0 | -31.6 | +0.00 |
| 6 | 30.738 | 922.1 | exploded_hit | aircraft swept, metal clank | -6 | -12.0 | -25.6 | +0.00 |
| 7 | 30.738 | 922.1 | impact_boom | capsize wave, then quiet | -12 | -18.0 | -31.6 | +0.00 |
| 8 | 30.738 | 922.1 | release_clank | capsizing wave crash | -10 | -16.0 | -29.6 | +0.00 |
| 9 | 32.238 | 967.1 | house_wreck | carrier deck wave | -5 | -11.0 | -24.6 | +0.00 |
| 10 | 38.325 | 1149.8 | amb_farm2 (bed, integrated) | quiet river returns (deadpan-analogy-callback) | -30 | -30.0 | -43.6 | +0.00 |
| 11 | 38.325 | 1149.8 | doors_smash | seawater pumped into tanks | -5 | -11.0 | -24.6 | +0.00 |
| 12 | 41.753 | 1252.6 | chickens_gone | hushed dock murmur | -13 | -19.0 | -32.6 | +0.00 |
| 13 | 45.153 | 1354.6 | cat_bell | bathtub bottle clink | -16 | -22.0 | -35.6 | +0.20 |
| 14 | 45.153 | 1354.6 | empty_swell | bathtub water swell | -10 | -16.0 | -29.6 | +0.00 |
| 15 | 45.153 | 1354.6 | squeeze_creak | hull timbers creak | -9 | -15.0 | -28.6 | +0.00 |
| 16 | 47.707 | 1431.2 | hands_strain | wind strain whoosh | -10 | -16.0 | -29.6 | +0.00 |
| 17 | 48.707 | 1461.2 | empty_pop | bottle settling soft pop | -5 | -11.0 | -24.6 | +0.00 |
| 18 | 52.127 | 1563.8 | survived_clank | memorial quiet clanks | -11 | -17.0 | -30.6 | +0.00 |
| 19 | 60.355 | 1810.6 | crater_steps | footsteps by memorial | -16 | -22.0 | -35.6 | +0.00 |
| 20 | 61.155 | 1834.6 | theatre_step | quiet footstep 2/3 by the crater | -16 | -22.0 | -35.6 | +0.20 |
| 21 | 61.955 | 1858.6 | theatre_step | quiet footstep 3/3 by the crater | -16 | -22.0 | -35.6 | +0.00 |
| 22 | 66.050 | 1981.5 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.6 | +0.30 |
