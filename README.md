# NexaloidMyanmar

The **Burmese repository** of the Nexaloid tokenizer family. Burmese is written without
spaces between words, so segmentation is a lexicon problem: this repository holds the
corpus provenance, the frozen evaluation split, the lexicon and the language pack.

General capability stays in `Nexaloid` (core, pack builder, quality gate) and
`NexaloidData` (generic data tools).

## Status

- **Evaluation**: 116 dev + 54 test sentences from Burmese Wikipedia random article
  extracts. Whitespace is removed before labelling (pyidaungsu drops it), and sentences
  whose silver tokens split a grapheme cluster are dropped. The labels are **silver**:
  `pyidaungsu` 0.1.4 segmentation, not human gold.
- **Lexicon**: 791 entries, frequency + length scored, from the same corpus.
- **Pack**: builds for `my` (NFC, no case folding) and passes the L1 gate against the
  silver reference: **boundary F1 0.936** vs the cluster baseline **0.332**
  (error reduction 0.904), merge ratio 0.016.
- **Released**: `v0.1.0` (`releases/pack-my`, 791 entries). A 54-sentence silver test
  split and a 791-entry lexicon are a smoke test, not a quality claim, so this is a
  pilot release: the pack ships with its provenance and gate result.

## Get the pack

The released pack is a GitHub release, not a package:

```powershell
gh release download v0.1.0 --repo Nexaloid/NexaloidMyanmar --pattern "*.zip" --dir pack-my
Expand-Archive pack-my/nexaloid-pack-my-0.1.0.zip -DestinationPath pack-my/0.1.0
```

```python
from nexaloid import Tokenizer

tokenizer = Tokenizer(language="my")
tokenizer.load_language_pack("pack-my/0.1.0")
```

`https://github.com/Nexaloid/NexaloidMyanmar/releases/latest/download/nexaloid-pack-my-0.1.0.zip`
always resolves to the newest pack.

## Build and verify

```powershell
cd NexaloidMyanmar
python tools/check_repo.py                 # invariants, no native library needed
python tools/build_pack.py --version 0.1.0 # lexicon -> releases/pack-my
python tools/check_release.py              # gate against the silver test split
```

`tools/fetch_corpus.py` refetches the Burmese Wikipedia extracts (it records a SHA-256
for the download); the tracked gold is a frozen subset, so a refetch does not change it.

## Licence

Code: Apache-2.0. The lexicon and pack derive from Burmese Wikipedia (**CC BY-SA 4.0**)
and must carry attribution and share-alike. `pyidaungsu` is MIT-licensed and contributes
evaluation labels only; it is not shipped. See `NOTICE.md`.
