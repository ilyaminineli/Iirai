# イーライ / 茜音イーライ・暁 — Japanese UTAU Voicebank Project

Official repository for the **イーライ** voicebank family by **Ilya Minin (Eli)**.

> **Stay Determined.**

The repository contains three released voicebanks:

- **イーライ (Iirai)** — Generation 1, the original voicebank.
- **茜音イーライ (Akane Iirai)** — Generation 2, the established expanded CVVC release.
- **茜音イーライ・暁 (Akane Iirai · Akatsuki)** — Generation 3, **v3.0**, now released with expanded CVVC coverage, additional samples and consonant material, and generation-specific visual design.

Each release is kept separately, with its own recordings, artwork and download links.

## Official Website

https://ilyaminineli.github.io/Iirai/

## Read the generations

- [イーライ — Generation 1 profile](iirai.html)
- [茜音イーライ — Generation 2 profile](akane-iirai.html)
- [茜音イーライ・暁 — Generation 3 profile](akane-iirai-akatsuki.html)
- [Three-generation Character page](character.html)
- [Lineup](info.html)

## Downloads

### イーライ

- [GitHub Release](https://github.com/ilyaminineli/Iirai/releases/tag/%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4)
- [BowlRoll](https://bowlroll.net/file/349204)

### 茜音イーライ

- [GitHub Release](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4)
- [BowlRoll](https://bowlroll.net/file/350273)

### 茜音イーライ・暁

- [GitHub Release — v3.0](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4%E3%83%BB%E6%9A%81)
- [BowlRoll distribution](https://bowlroll.net/file/361799)
- [Generation 3 profile](akane-iirai-akatsuki.html)

The Generation 3 documentation is published as **v3.0**. Distribution is kept with the release archive so the repository can preserve the full generation history.

## Documentation

- [Documentation hub](docs/README.md)
- [Official Manual](docs/MANUAL.md)
- [Technical Specification](docs/VOICEBANK.md)
- [Usage Guide](docs/USAGE.md)
- [Character](docs/CHARACTER.md)
- [Generation History](docs/VERSIONS.md)
- [Media Archive](docs/MEDIA.md)
- [Release Documentation](docs/RELEASES.md)
- [Terms of Use](TERMS.md)
- [Generation Manifest](metadata/generations.json)

## Subbank layouts

| Generation | Subbank | Range |
|---|---|---|
| イーライ | `_C4` | C1–B7 |
| 茜音イーライ | `_A3` | G#3–B7 |
| 茜音イーライ | `_F3` | D#3–G3 |
| 茜音イーライ | `_C3` | C1–D3 |
| 茜音イーライ・暁 | `_C4` | A#3–B7 |
| 茜音イーライ・暁 | `_G3` | G3–A3 |
| 茜音イーライ・暁 | `_F3` | D3–F#3 |
| 茜音イーライ・暁 | `_C3` | C1–C#3 |

## Current released voicebank — 茜音イーライ・暁

| Property | Official value |
|---|---|
| Name | 茜音イーライ・暁 (Akane Iirai · Akatsuki) |
| Generation | 3 |
| Version | v3.0 |
| Engine | UTAU / OpenUtau |
| Language | Japanese |
| Recording method | CVVC |
| Encoding | Romaji-encoded, CVVC aliased |
| Subbanks and ranges | `_C4` A#3–B7 / `_G3` G3–A3 / `_F3` D3–F#3 / `_C3` C1–C#3 |
| Ranges | A#3–B7 / G3–A3 / D3–F#3 / C1–C#3 |
| Sample format | 44.1kHz / 16-bit |
| Approx. sample size | ~500MB |
| Recommended resamplers | Moresampler / TIPS / WORLDLINE-R |
| Bass setup | `g-30 MG40 Mb20` |

The release also includes additional samples and consonant releases, with Moresampler expressions such as Breathiness, Tension and Growl supported by the documented workflow.

## Character & Credits

**Creator:** Ilya Minin (Eli)  
**Voice Provider:** Ilya Minin (Eli)  
**Character Design:** Schenchik  
**OTO / Technical:** eikton

The three generations are part of one voicebank line. Each has its own recordings, artwork and release history.

## Repository Structure

- `assets/character/イーライ/` — Generation 1 artwork
- `assets/character/茜音イーライ/` — Generation 2 artwork
- `assets/character/茜音イーライ・暁/` — Generation 3 artwork
- `assets/promotional/` — promotional artwork
- `assets/patterns/` — decorative patterns
- `assets/textures/` — shared paper textures
- `docs/` — canonical documentation and project history
- `metadata/` — machine-readable manifests
- `sample.wav`, `solfege.wav` — current audio samples
- root HTML files — GitHub Pages site

## Historical Reference

The original **イーライ (Iirai)** and the released **茜音イーライ** remain part of the archive. Their release pages and distribution links are intentionally preserved so the three generations can be compared historically.

## Source of Truth

For current Generation 3 metadata, use the Generation 3 manual/profile and current repository documentation. Earlier generations remain authoritative for their own archived releases.
