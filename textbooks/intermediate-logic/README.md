# మధ్యస్థాయి తర్కం

*మధ్యస్థాయి తర్కం* అనేది మైకేల్ హాలెట్, రిచర్డ్ జాక్ రచించిన, ప్రాథమిక సమితి సిద్ధాంతం, మొదటిస్థాయి
విధేయ తర్కం, గ్యోడెల్ అసంపూర్ణతా సిద్ధాంతాలపై పాఠ్యపుస్తకమైన
[*Intermediate Logic*](https://builds.openlogicproject.org/textbooks/intermediate-logic/)కు తెలుగు
అనువాదం. Open Logic Project ఆధారంగా, మెక్‌గిల్ విశ్వవిద్యాలయపు Intermediate Logic కోర్సు కోసం
ఇది రూపొందింది.

అనువాదం కృత్రిమ మేధ చేసినది; ఏ మనిషీ దాన్ని సమీక్షించలేదు. ఈ పుస్తకపు సొంత పాఠాలలో, 1 నుంచి 12 వరకు అధ్యాయాల సారాంశాలను Claude Opus 5.5 (Anthropic,
effort max) [*సమితులు, తర్కం, గణన*](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/tree/main/textbooks/sets-logic-computation) అనువాదం కోసం అనువదించింది;
మిగతావాటిని (ముందుమాట, మిగతా సారాంశాలు, ఈ పుస్తకానికే చెందిన విభాగాలు) Claude Opus 5.5
(Anthropic, effort xhigh) అనువదించింది;
అధ్యాయాలు KokunoYumeto సంకలనంలోని [Open Logic Project తెలుగు
అనువాదం](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN) నుంచి తీసుకున్నవి; వాటిని అనువదించిన మోడళ్ల పేర్లు దాని
READMEలో ఉన్నాయి.

ఈ డైరెక్టరీలో ఈ పుస్తకానికి మాత్రమే చెందిన LaTeX ఫైళ్లు, చిత్రాలు మాత్రమే
ఉన్నాయి. మిగతా విషయమంతా
[*Open Logic Text*](https://github.com/OpenLogicProject/OpenLogic/)లోనూ
దాని తెలుగు అనువాదంలోనూ ఉంది.

దీన్ని సంకలనం చేయడానికి:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) నుంచి
  *Open Logic Text*ను డౌన్‌లోడ్ చేసుకోండి;
  [ఛాయాచిత్రాలను](https://github.com/OpenLogicProject/photos) `assets/photos`లోనూ
  [చిత్తరువులను](https://github.com/OpenLogicProject/portraits) `assets/portraits`లోనూ
  ఉంచండి.
- తెలుగు అనువాదాన్ని ఆ ప్రతిలో `locale/te`గా క్లోన్ చేయండి.
- `locale/te/textbooks/intermediate-logic/`లో
  `latexmk -r ../../latexmkrc il-screen.tex`ను, లేదా కేవలం `make`ను నడపండి.

git ద్వారా:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN.git te
cd te/textbooks/intermediate-logic
latexmk -r ../../latexmkrc il-screen.tex
```

`il-screen.tex` తెరపై చదవడానికి రంగుల రూపాన్ని (`il-screen-te.pdf`),
`il-print.tex` ముద్రణకు నలుపు-తెలుపు రూపాన్ని (`il-print-te.pdf`)
తయారుచేస్తాయి. రెండూ అసలు పుస్తకం ఉన్న `il.tex`ను లోడ్ చేస్తాయి; అది
`locale/te/content/`లోని అనువదించిన పాఠాలను చేర్చుకుంటుంది.

[![క్రియేటివ్ కామన్స్ అనుమతి](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.te)

[మైకేల్ హాలెట్](https://www.mcgill.ca/philosophy/michael-frank-hallett),
[రిచర్డ్ జాక్](https://richardzach.org/) రచించిన
[*Intermediate Logic*](https://builds.openlogicproject.org/textbooks/intermediate-logic/)
[క్రియేటివ్ కామన్స్ అట్రిబ్యూషన్ 4.0 అంతర్జాతీయ
అనుమతి](https://creativecommons.org/licenses/by/4.0/deed.te) కింద
లభిస్తుంది; ఈ అనువాదం కూడా అంతే. ముఖచిత్రంలోని చిత్తరువులు మాథ్యూ లెడ్‌బీటర్ వేసినవి, CC BY-NC 4.0 అనుమతి కింద ఉన్నాయి; జీవిత చరిత్రలలోని ఛాయాచిత్రాలకు వాటి సొంత షరతులు ఉన్నాయి, అవి పుస్తకం చివర
పేర్కొనబడ్డాయి.

---
title: 'మధ్యస్థాయి తర్కం: ఒక బహిరంగ పరిచయం'
lang: te
author:
- Michael Hallett
- Richard Zach
- Open Logic Project
description: |
  మైకేల్ హాలెట్, రిచర్డ్ జాక్ రాసిన బహిరంగ పాఠ్యపుస్తకం Intermediate Logicకు కృత్రిమ మేధ చేసిన తెలుగు అనువాదం: ప్రాథమిక సమితి సిద్ధాంతం, మొదటిస్థాయి విధేయ తర్కం, గ్యోడెల్ అసంపూర్ణతా సిద్ధాంతాలు
---
