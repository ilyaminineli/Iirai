# イーライ Voicebank Line — Voicebank Specification

This is the technical reference for the three released Japanese voicebanks. Use the subbank label and range for the selected generation; the layouts are different and are not interchangeable.

## Generation 1 — イーライ (Iirai)

| Field           | Specification                                      |
| --------------- | -------------------------------------------------- |
| Release         | v1.5                                               |
| Language        | Japanese                                           |
| Engine          | UTAU; the release includes an OpenUtau-ready setup |
| Recording       | CVVC                                               |
| Subbank         | `_C4`                                              |
| Range           | C1–B7                                              |
| Release package | `JPN.v_1.5.zip`                                    |
| Package size    | 38,271,335 bytes                                   |

The v1.5 release notes list a detailed manual, an added Breath sample, an organized voicebank folder, an OpenUtau setup and Moresampler configurations. The release notes do not publish the range endpoints; the `_C4` / C1–B7 mapping in this specification is the maintainer-confirmed project map.

- [GitHub release — イーライ v1.5](https://github.com/ilyaminineli/Iirai/releases/tag/%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4)
- [BowlRoll distribution](https://bowlroll.net/file/349204)
- [Character profile](../iirai.html)

## Generation 2 — 茜音イーライ (Akane Iirai)

| Field             | Specification                                                    |
| ----------------- | ---------------------------------------------------------------- |
| Language          | Japanese                                                         |
| Engine            | UTAU / OpenUtau                                                  |
| Recording         | CVVC                                                             |
| Subbanks          | Three                                                            |
| Recommended tempo | 70–120 BPM (retained from the project's earlier technical notes) |
| Release package   | `Akane_Iirai_JPN.zip`                                            |
| Package size      | 105,058,603 bytes                                                |

| Subbank | Range  |
| ------- | ------ |
| `_A3`   | G#3–B7 |
| `_F3`   | D#3–G3 |
| `_C3`   | C1–D3  |

The 2026-03-13 release notes list the three labels `_A3`, `_F3` and `_C3`, improved pronunciation and accent, included resamplers, an OpenUtau-ready setup and refined Moresampler configurations. The endpoints above are the maintainer-confirmed range map.

**Legacy source conflict:** the README included in the Generation 2 tag describes the bank as “Single pitch”. That line conflicts with the release notes for the same release, which explicitly list three pitches. An older family-level specification also collapsed the ranges into the incorrect aggregate value `G#3–D3`. Neither legacy statement should be used; the three-row map above is the corrected project specification.

- [GitHub release — 茜音イーライ](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4)
- [BowlRoll distribution](https://bowlroll.net/file/350273)
- [Character profile](../akane-iirai.html)

## Generation 3 — 茜音イーライ・暁 (Akane Iirai · Akatsuki)

**Released as v3.0 on 2026-10-05.**

| Field                   | Specification                                        |
| ----------------------- | ---------------------------------------------------- |
| Language                | Japanese                                             |
| Engine                  | UTAU / OpenUtau                                      |
| Recording               | Japanese CVVC                                        |
| Encoding                | Romaji-encoded; CVVC-aliased                         |
| Sample format           | 44.1kHz / 16-bit                                     |
| Approximate sample size | ~500MB (as recorded in the v3.0 generation manifest) |
| Release package         | `AkaneIiraiAkatsuki.zip`                             |
| Package size            | 139,705,502 bytes                                    |
| Recommended resamplers  | Moresampler / TIPS / WORLDLINE-R                     |
| Recommended bass setup  | `g-30 MG40 Mb20`                                     |

| Subbank | Range  |
| ------- | ------ |
| `_C4`   | A#3–B7 |
| `_G3`   | G3–A3  |
| `_F3`   | D3–F#3 |
| `_C3`   | C1–C#3 |

The release notes confirm four pitch layers, additional samples and consonants, included resamplers, an OpenUtau-ready setup and refined Moresampler configurations. The same four subbank ranges are recorded in `metadata/generations.json` at the v3.0 release tag. The approximate bank-size figure and sample format are also present in that tagged manifest. The 139,705,502-byte figure above is the downloadable ZIP size; it is not the uncompressed bank size.

- [GitHub release — Akatsuki v3.0](https://github.com/ilyaminineli/Iirai/releases/tag/%E8%8C%9C%E9%9F%B3%E3%82%A4%E3%83%BC%E3%83%A9%E3%82%A4%E3%83%BB%E6%9A%81)
- [BowlRoll distribution](https://bowlroll.net/file/361799)
- [Generation 3 manifest at the v3.0 tag](https://github.com/ilyaminineli/Iirai/blob/c77e8badbcb03d15c713cf68f513364fb72b79fc/metadata/generations.json)
- [Character profile](../akane-iirai-akatsuki.html)

## Moresampler expression controls

The project documentation records the following controls:

| Control     |       Range | Documented use     |
| ----------- | ----------: | ------------------ |
| Velocity    |       0–200 | Consonant strength |
| Gender      | -100 to 100 | Formant shift      |
| Tone Shift  |   -36 to 36 | Pitch selection    |
| Breathiness |       0–100 | Added noise        |
| Tension     | -200 to 200 | Voice strength     |
| Growl       |       0–100 | Guttural effect    |

The release notes confirm Moresampler configuration files for each release, but do not describe every parameter's behaviour in detail. Treat the table as the project's documented control reference, not a guarantee that every bank has an identical configuration.

## Source and verification notes

- GitHub release records identify the attached package names, file sizes, publication dates and release-note contents.
- The Generation 1 and Generation 2 release notes do not enumerate all note-range endpoints. Their range maps above are the maintainer-confirmed project values.
- The Generation 3 ranges are also present in the machine-readable manifest committed with the v3.0 release.
- The voicebank ZIP packages are release attachments, not files tracked in this Git repository. This repository therefore does not provide the raw sample folders or `oto.ini` files for an independent per-alias audit. Do not infer alias coverage, recording sample rate or oto completeness from the subbank range table alone.

## Credits

- Creator / Voice Provider: Ilya Minin (Eli)
- Character Design: Schenchik
- OTO / Technical: eikton
