# イーライ Releases & Revisions

This file records the published release packages and the technical details available from their release records.

## Generation 1 — イーライ

**Release:** v1.5 · 2026-03-02  
**Asset:** `JPN.v_1.5.zip` · 38,271,335 bytes

Maintained subbank map:

- `_C4` — C1–B7

The release notes list a detailed manual, an added Breath sample, organization of the voicebank contents, an OpenUtau-ready setup and Moresampler configurations. The release note does not enumerate the note-range endpoints; see the provenance note in [VOICEBANK.md](VOICEBANK.md).

- [GitHub release](https://github.com/ilyaminineli/Iirai/releases/tag/%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4)
- [BowlRoll distribution](https://bowlroll.net/file/349204)

## Generation 2 — 茜音イーライ

**Release:** 2026-03-13  
**Asset:** `Akane_Iirai_JPN.zip` · 105,058,603 bytes

Maintained subbank map:

- `_A3` — G#3–B7
- `_F3` — D#3–G3
- `_C3` — C1–D3

The release notes list the three pitch labels, improved pronunciation and accent, included resamplers, an OpenUtau-ready setup and refined Moresampler configurations. The README bundled in the tag still says “Single pitch”; that line conflicts with the release note and is not used as the technical source.

- [GitHub release](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4)
- [BowlRoll distribution](https://bowlroll.net/file/350273)

## Generation 3 — 茜音イーライ・暁

**Release:** v3.0 · 2026-10-05  
**Asset:** `AkaneIiraiAkatsuki.zip` · 139,705,502 bytes

Subbanks:

- `_C4` — A#3–B7
- `_G3` — G3–A3
- `_F3` — D3–F#3
- `_C3` — C1–C#3

The v3.0 release notes list four pitch layers, additional samples and consonants, included resamplers, an OpenUtau-ready setup and refined Moresampler configurations. The tagged generation manifest records the same range map, 44.1kHz / 16-bit sample format, approximate sample size of ~500MB, recommended resamplers and the bass setup `g-30 MG40 Mb20`.

The ZIP download size above is the compressed release attachment; it is not the approximate bank size in the tagged manifest.

- [GitHub Release — v3.0](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4%E3%83%BB%E6%9A%81)
- [Generation manifest at the v3.0 tag](https://github.com/ilyaminineli/Iirai/blob/c77e8badbcb03d15c713cf68f513364fb72b79fc/metadata/generations.json)
- [BowlRoll distribution](https://bowlroll.net/file/361799)

## Revision numbering

- **1.x:** maintenance and compatibility fixes for the original generation.
- **2.x:** maintenance and expansion of the second generation.
- **3.x:** releases for 茜音イーライ・暁.

Use the release-specific package and technical section for each generation. Do not assume that a later generation's subbank labels or ranges apply to an earlier package.
