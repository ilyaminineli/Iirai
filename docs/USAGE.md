# Usage Guide

This guide lists the released banks, their subbanks and the available setup notes.

## Generation 1 — イーライ

The original Japanese CVVC voicebank has one subbank:

- `_C4` — C1–B7

- [Character profile](../iirai.html)
- [GitHub release](https://github.com/ilyaminineli/Iirai/releases/tag/%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4)
- [BowlRoll](https://bowlroll.net/file/349204)

## Generation 2 — 茜音イーライ

Japanese CVVC, Romaji-encoded, with CVVC aliases.

| Subbank | Range  |
| ------- | ------ |
| `_A3`   | G#3–B7 |
| `_F3`   | D#3–G3 |
| `_C3`   | C1–D3  |

- Optimum BPM: 70–120
- TIPS is the primary recommendation when preserving the warm low register is important.
- Moresampler, WORLDLINE-R and wavtool4vcv are also listed as recommended tools.

- [Character profile](../akane-iirai.html)
- [GitHub release](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4)
- [BowlRoll](https://bowlroll.net/file/350273)

## Generation 3 — 茜音イーライ・暁

Released as v3.0. The bank uses Japanese CVVC with Romaji-encoded aliases.

| Subbank | Range  |
| ------- | ------ |
| `_C4`   | A#3–B7 |
| `_G3`   | G3–A3  |
| `_F3`   | D3–F#3 |
| `_C3`   | C1–C#3 |

The release includes additional samples and consonant releases. Moresampler expressions documented for this release include Breathiness, Tension and Growl.

- Recommended resamplers: Moresampler, TIPS and WORLDLINE-R
- Recommended bass setup: `g-30 MG40 Mb20`
- Sample format: 44.1kHz / 16-bit
- Approximate sample size: ~500MB

- [Character profile](../akane-iirai-akatsuki.html)
- [GitHub Release — v3.0](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4%E3%83%BB%E6%9A%81)
- [BowlRoll](https://bowlroll.net/file/361799)

## Moresampler expressions

- Velocity: 0–200
- Gender: -100 to 100
- Tone Shift: -36 to 36
- Breathiness: 0–100
- Tension: -200 to 200
- Growl: 0–100

See [the technical specification](../technical.html) for the parameter descriptions.

## Examples

This section is reserved for UST/USTX examples, phonemizer notes, tuning examples, pronunciation tests and troubleshooting.
