# Open Logic — తెలుగు

## సంకలనం మరియు సవరణ

ఈ తెలుగు సంచిక అప్‌స్ట్రీమ్ Open Logic Project ఆంగ్ల పాఠ్యం (`a699128f`) నుంచి కృత్రిమ మేధ (AI) ద్వారా అనువదించబడింది. స్వతంత్ర మానవ లేదా మాతృభాషా సమీక్ష జరిగిందని ఇందులో దావా చేయబడలేదు.

ఈ రిపోజిటరీని OpenLogic లో locale/te గా క్లోన్ చేయండి. కింది ఆదేశాలు పూర్తి పాఠాన్ని, డీబగ్ సంచికను, ఒక అధ్యాయాన్ని సంకలనం చేస్తాయి. content/ ఫైళ్ల సవరణలకు పుల్ రిక్వెస్ట్ పంపండి. పదజాలానికి TERMS.tsv చూడండి; “X పదాన్ని Y గా అనువదించాలి” అని సూచించవచ్చు.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```


# Open Logic — Telugu

Clone upstream OpenLogic, then clone this repository as `OpenLogic/locale/te`. Start the following commands in `locale/te`. The root `latexmkrc` selects xelatex; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. This release is aligned to the accepted upstream English baseline `a699128f` (`722/722` units).

The original credits and licenses remain in this repository. This Telugu edition is AI-translated from the upstream Open Logic Project English text at commit `a699128f` (with earlier translation work by GPT-5.6 Sol and GPT-6 Sol (OpenAI Codex), at reasoning effort ultra, and later work on versions 1.0.x by GPT-6.1 Sol (OpenAI Codex), at reasoning effort ultra; the v1.1.0 revision, layout migration and documentation by GPT-6 Astra (ChatGPT Pro mode); and restoration to `a699128f`, typography fixes, and visual verification by Gemini 4 Neon (Google) at extra high effort with review by Claude Opus 5.5 (Anthropic) at effort max). No independent human or native-speaker review is claimed.

## Provenance and earlier instructions

The supplied release instructions and credits are preserved byte for byte:

- [README-RECONSTRUCTION.md](edition/README-RECONSTRUCTION.original.md)
- [README.md](edition/README.original.md)

The commands above use the current common layout. Historical release and packaging commands remain in those linked originals.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Exact migration record](README_MIGRATION.json)

[Published editions](EDITIONS.tsv)

[LICENSE.md](LICENSE.md)

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

New documentation: CC BY 4.0.


## అవుట్‌పుట్ ఫైళ్లు / Output filenames (26.12)

- `open-logic-complete-te.pdf`
- `open-logic-debug-te.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-te.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.
