# イーライ Voicebank Line — Voicebank Specification

Technical reference for the three released Japanese CVVC voicebanks. Subbank labels and ranges below are taken from the release information.

## Generation 1 — イーライ (Iirai)

- Engine: UTAU / OpenUtau-compatible
- Language: Japanese
- Recording method: CVVC
- Encoding: Romaji CVVC
- Subbank: `_C4`
- Range: C1–B7

- [Character profile](../iirai.html)
- [GitHub release](https://github.com/ilyaminineli/Iirai/releases/tag/%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4)
- [BowlRoll distribution](https://bowlroll.net/file/349204)

## Generation 2 — 茜音イーライ (Akane Iirai)

- Engine: UTAU / OpenUtau
- Language: Japanese
- Recording method: CVVC
- Encoding: Romaji-encoded, CVVC aliased
- Optimum BPM: 70–120
- Subbanks and ranges:
  - `_A3` — G#3–B7
  - `_F3` — D#3–G3
  - `_C3` — C1–D3
- Recommended resamplers: TIPS, Moresampler, WORLDLINE-R and wavtool4vcv

- [Character profile](../akane-iirai.html)
- [GitHub release](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4)
- [BowlRoll distribution](https://bowlroll.net/file/350273)

## Generation 3 — 茜音イーライ・暁 (Akane Iirai · Akatsuki)

**Released as v3.0.**

- Engine: UTAU / OpenUtau
- Language: Japanese
- Recording method: CVVC
- Encoding: Romaji-encoded, CVVC aliased
- Subbanks and ranges:
  - `_C4` — A#3–B7
  - `_G3` — G3–A3
  - `_F3` — D3–F#3
  - `_C3` — C1–C#3
- Sample format: 44.1kHz / 16-bit
- Approximate sample size: ~500MB
- Additional samples and consonant releases
- Moresampler expressions: Breathiness, Tension and Growl
- Recommended resamplers: Moresampler, TIPS and WORLDLINE-R
- Recommended bass setup: `g-30 MG40 Mb20`

- [Character profile](../akane-iirai-akatsuki.html)
- [GitHub Release — v3.0](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4%E3%83%BB%E6%9A%81)
- [BowlRoll distribution](https://bowlroll.net/file/361799)
- [Release archive](https://github.com/ilyaminineli/Iirai/releases)

## Moresampler expression controls

- Velocity (0–200): consonant strength
- Gender (-100 to 100): formant shift
- Tone Shift (-36 to 36): pitch selection
- Breathiness (0–100): added noise
- Tension (-200 to 200): voice strength
- Growl (0–100): guttural effect

## Credits

- Creator / Voice Provider: Ilya Minin (Eli)
- Character Design: Schenchik
- OTO / Technical: eikton

Use each generation's own subbank layout. Do not apply the later layouts to the archived releases.
