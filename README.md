# イーライ / 茜音イーライ・暁 — Japanese UTAU Voicebank Project

Official repository for the **イーライ** voicebank family by **Ilya Minin (Eli)**.

> **Stay Determined.**

The repository contains three released voicebanks:

- **イーライ (Iirai)** — Generation 1, original release v1.5.
- **茜音イーライ (Akane Iirai)** — Generation 2, three-subbank Japanese CVVC release.
- **茜音イーライ・暁 (Akane Iirai · Akatsuki)** — Generation 3, v3.0, with four CVVC subbanks, additional samples and consonants.

## Official Website

https://ilyaminineli.github.io/Iirai/

## Profiles

- [イーライ — Generation 1](iirai.html)
- [茜音イーライ — Generation 2](akane-iirai.html)
- [茜音イーライ・暁 — Generation 3](akane-iirai-akatsuki.html)
- [Three-generation overview](character.html)

## Downloads and release records

| Generation       | Release package                              | Published  | Download                                                                                                                                                                                  |
| ---------------- | -------------------------------------------- | ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| イーライ         | `JPN.v_1.5.zip` · 38,271,335 bytes           | 2026-03-02 | [GitHub](https://github.com/ilyaminineli/Iirai/releases/tag/%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4) · [BowlRoll](https://bowlroll.net/file/349204)                                          |
| 茜音イーライ     | `Akane_Iirai_JPN.zip` · 105,058,603 bytes    | 2026-03-13 | [GitHub](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4) · [BowlRoll](https://bowlroll.net/file/350273)                        |
| 茜音イーライ・暁 | `AkaneIiraiAkatsuki.zip` · 139,705,502 bytes | 2026-10-05 | [GitHub v3.0](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4%E3%83%BB%E6%9A%81) · [BowlRoll](https://bowlroll.net/file/361799) |

## Subbank and range map

| Generation       | Subbank | Range  |
| ---------------- | ------- | ------ |
| イーライ         | `_C4`   | C1–B7  |
| 茜音イーライ     | `_A3`   | G#3–B7 |
| 茜音イーライ     | `_F3`   | D#3–G3 |
| 茜音イーライ     | `_C3`   | C1–D3  |
| 茜音イーライ・暁 | `_C4`   | A#3–B7 |
| 茜音イーライ・暁 | `_G3`   | G3–A3  |
| 茜音イーライ・暁 | `_F3`   | D3–F#3 |
| 茜音イーライ・暁 | `_C3`   | C1–C#3 |

See [VOICEBANK.md](docs/VOICEBANK.md) for recording method, tools, parameter notes and source provenance. Generation 1 and Generation 2 range endpoints are maintained project values; the corresponding release notes do not list every endpoint. The v3.0 tagged manifest also records the Generation 3 map.

**Generation 2 source correction:** the README bundled in its release tag says “Single pitch”, but the same release's notes explicitly list three pitch layers. The three-row mapping above is the maintained specification; do not use the stale single-pitch statement or the older aggregate range `G#3–D3`.

## Documentation

- [Documentation hub](docs/README.md)
- [Manual](docs/MANUAL.md)
- [Technical specification](docs/VOICEBANK.md)
- [Usage guide](docs/USAGE.md)
- [Character](docs/CHARACTER.md)
- [Generation history](docs/VERSIONS.md)
- [Music archive](docs/MEDIA.md)
- [Release notes](docs/RELEASES.md)
- [Terms of use](TERMS.md)
- [Generation manifest](metadata/generations.json)

## Credits

**Creator / Voice Provider:** Ilya Minin (Eli)  
**Character Design:** Schenchik  
**OTO / Technical:** eikton

Earlier releases remain available as separate packages. Use the technical details for the generation you downloaded.
