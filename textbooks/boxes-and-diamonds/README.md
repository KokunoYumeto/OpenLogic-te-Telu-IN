# పెట్టెలు, డైమండ్‌లు

*పెట్టెలు, డైమండ్‌లు* అనేది రిచర్డ్ జాక్ రచించిన, Open Logic Project ఆధారంగా రూపొందిన మోడల్
తర్కాలపైనా ఇతర అంతర్భావాత్మక తర్కాలపైనా పాఠ్యపుస్తకమైన
[*Boxes and Diamonds*](https://bd.openlogicproject.org/)కు తెలుగు అనువాదం. నార్మల్ మోడల్ తర్కాలు,
సంబంధాత్మక అర్థవిచారం, స్వీకృతాధారిత, టాబ్లో నిరూపణ వ్యవస్థలు, అంతఃప్రజ్ఞావాద తర్కం,
ప్రతివాస్తవ సోపాధికాలు దీనిలోని విషయాలు.

అనువాదం కృత్రిమ మేధ చేసినది; ఏ మనిషీ దాన్ని సమీక్షించలేదు. ఈ పుస్తకపు సొంత పాఠాలను (ముందుమాట, పరిచయం, ఈ పుస్తకానికే చెందిన శీర్షికలు) Claude
Opus 5.5 (Anthropic, effort xhigh) అనువదించింది;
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
- `locale/te/textbooks/boxes-and-diamonds/`లో
  `latexmk -r ../../latexmkrc bd-screen.tex`ను, లేదా కేవలం `make`ను నడపండి.

git ద్వారా:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN.git te
cd te/textbooks/boxes-and-diamonds
latexmk -r ../../latexmkrc bd-screen.tex
```

`bd-screen.tex` తెరపై చదవడానికి రంగుల రూపాన్ని (`bd-screen-te.pdf`),
`bd-print.tex` ముద్రణకు నలుపు-తెలుపు రూపాన్ని (`bd-print-te.pdf`)
తయారుచేస్తాయి. రెండూ అసలు పుస్తకం ఉన్న `bd.tex`ను లోడ్ చేస్తాయి; అది
`locale/te/content/`లోని అనువదించిన పాఠాలను చేర్చుకుంటుంది.

[![క్రియేటివ్ కామన్స్ అనుమతి](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.te)

[రిచర్డ్ జాక్](https://richardzach.org/) రచించిన
[*Boxes and Diamonds*](https://bd.openlogicproject.org/)
[క్రియేటివ్ కామన్స్ అట్రిబ్యూషన్ 4.0 అంతర్జాతీయ
అనుమతి](https://creativecommons.org/licenses/by/4.0/deed.te) కింద
లభిస్తుంది; ఈ అనువాదం కూడా అంతే. ముఖచిత్రంలోని చిత్తరువులు మాథ్యూ లెడ్‌బీటర్ వేసినవి, CC BY-NC 4.0 అనుమతి కింద ఉన్నాయి.

---
title: 'పెట్టెలు, డైమండ్‌లు: మోడల్ తర్కానికి ఒక బహిరంగ పరిచయం'
lang: te
author:
- Richard Zach
- Open Logic Project
description: |
  రిచర్డ్ జాక్ రాసిన బహిరంగ పాఠ్యపుస్తకం Boxes and Diamondsకు కృత్రిమ మేధ చేసిన తెలుగు అనువాదం: మోడల్ తర్కం, ఇతర అంతర్భావాత్మక తర్కాలు
---
