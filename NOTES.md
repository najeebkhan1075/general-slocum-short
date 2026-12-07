# Build notes
- Facts verified 2026-12-07 (Wikipedia, NYPL, Firehouse, World History
  Project): 15 June 1904, St Mark's Lutheran church picnic, paddle
  steamer General Slocum, East River NYC, ~1,358 passengers mostly
  women/children, Capt William Van Schaick; lamp-room fire ~30 min out;
  no fire drill, rotten hoses burst, captain told after ~10 min; steered
  to North Brother Island, wind fanned flames; lifeboats wired/painted
  stuck; 1891 life preservers rotted, cork powdered; ~1,021 died;
  Van Schaick convicted criminal negligence; steamboat safety laws /
  inspection service reformed.
- Template: douglas-bader-short structure/voice/audio/scripts +
  sultana-short paddle-steamer world (families cast, umbrella analogy,
  inquiry + memorial). Sensitive: no death jokes/bodies, fire distant.
- Script 231 words 17 sentences, voice avocado_v2:vdc_3756 speed135,
  66.950s, 2009 frames, words scale 0.9843.
- Shots: 0-229 hook golden deck, 229-392 dock boarding, 392-501
  underway, 501-922 fire grows, 922-1150 distant burning/lifeboats,
  1150-1355 rescue, 1355-1564 umbrella analogy, 1564-1811 inquiry
  toll/laws, 1811-2009 memorial callback golden.
- On finish verify exactly 2009 frames, 1440x2560, 30fps, ending,
  blackdetect; save out/general-slocum/video.mp4; GitHub repo
  najeebkhan1075/general-slocum-short Release v1.0 video.mp4.
- Audio mix -14.0 LUFS / -1.2 dBTP (ffmpeg loudnorm -14.15 / -1.06).
  tsc clean; stills inspected (hook/dock/underway/fire/rescue/umbrella/
  inquiry/memorial) with camera + fire-position fixes; 5-frame 2K test
  on Modal 1440x2560, 5.16 s/frame.
- Modal render complete: 41 chunks, 3 parallel, cpu=8/memory=16384,
  volume general-slocum-frames. VM restart killed local driver at
  13/41; relaunched 650-2008, verified skip (650-699 only 9 rendered).
  Stitch repair: Remotion zero-pads frame names by range width
  (element-05.jpeg), breaking image2 %d at frame 5 — stitch now
  normalizes to frame-%04d.jpeg, -framerate 30 before -i, explicit
  maps, no -shortest. No frames re-rendered.
- Final out/general-slocum/video.mp4: 2009 frames, 1440x2560, 30fps,
  66.967s, 118148265 bytes, AAC 48kHz stereo, blackdetect none,
  ending memorial wreath verified.
- Modal cost estimate ~$1.0-1.3 of $30/mo free credit, $0 paid.
