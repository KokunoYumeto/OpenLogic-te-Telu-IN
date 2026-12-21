# సమితులు, తర్కం, గణన

[![సమితులు, తర్కం, గణన](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/releases/latest/download/slc-te.png)](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/releases/latest/download/slc-screen-te.pdf)

*సమితులు, తర్కం, గణన* అనేది రిచర్డ్ జాక్ రచించిన, అధితర్కానికి పరిచయ
పాఠ్యపుస్తకమైన [*Sets, Logic, Computation*](https://slc.openlogicproject.org/)కు
తెలుగు అనువాదం. అనౌపచారిక సమితి సిద్ధాంతం, మొదటిస్థాయి విధేయ తర్కం,
సీక్వెంట్ కలనం, సహజ నిగమనం, సంపూర్ణతా, సంహతత్వ, లొవెన్‌హైమ్–స్కోలెమ్
సిద్ధాంతాలు, ట్యూరింగ్ యంత్రాలు, నిలుపు సమస్యనూ మొదటిస్థాయి విధేయ
తర్కాన్నీ నిర్ణయించలేకపోవడం దీనిలోని విషయాలు. ఔపచారిక తర్కంలో కొంత
నేపథ్యం ఉన్న—ఉదాహరణకు [*forall x*](https://forallx.openlogicproject.org)
ఇచ్చే నేపథ్యం—డిగ్రీ విద్యార్థుల కోసం ఇది ఉద్దేశించబడింది.

- [తెరపై చదవడానికి (PDF)](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/releases/latest/download/slc-screen-te.pdf)
- [ముద్రణకు (PDF)](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/releases/latest/download/slc-print-te.pdf)
- [ముఖచిత్రం (PDF)](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/releases/latest/download/slc-print-cover-te.pdf)

అనువాదం కృత్రిమ మేధ చేసినది; ఏ మనిషీ దాన్ని సమీక్షించలేదు. ఈ పుస్తకపు
ముందుమాటను, అధ్యాయాల సారాంశాలను, పదకోశాన్ని Claude Opus 5.5 (Anthropic,
effort max) అనువదించింది; అధ్యాయాలు KokunoYumeto సంకలనంలోని [Open Logic
Project తెలుగు అనువాదం](https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN/blob/main/README.md) నుంచి తీసుకున్నవి; వాటిని
అనువదించిన మోడళ్ల పేర్లు దాని READMEలో ఉన్నాయి.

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
- `locale/te/textbooks/sets-logic-computation/`లో
  `latexmk -r ../../latexmkrc slc-screen.tex`ను, లేదా కేవలం `make`ను నడపండి.

git ద్వారా:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN.git te
cd te/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` తెరపై చదవడానికి రంగుల రూపాన్ని (`slc-screen-te.pdf`),
`slc-print.tex` ముద్రణకు నలుపు-తెలుపు రూపాన్ని (`slc-print-te.pdf`)
తయారుచేస్తాయి. రెండూ అసలు పుస్తకం ఉన్న `slc.tex`ను లోడ్ చేస్తాయి; అది
`locale/te/content/`లోని అనువదించిన పాఠాలను చేర్చుకుంటుంది.

[![క్రియేటివ్ కామన్స్ అనుమతి](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.te)

[రిచర్డ్ జాక్](https://richardzach.org/) రచించిన
[*Sets, Logic, Computation*](https://slc.openlogicproject.org/)
[క్రియేటివ్ కామన్స్ అట్రిబ్యూషన్ 4.0 అంతర్జాతీయ
అనుమతి](https://creativecommons.org/licenses/by/4.0/deed.te) కింద
లభిస్తుంది; ఈ అనువాదం కూడా అంతే. ముఖచిత్రంలోనూ చిత్రాలలోనూ ఉన్న
చిత్తరువులు మాథ్యూ లెడ్‌బీటర్ వేసినవి, CC BY-NC 4.0 అనుమతి కింద
ఉన్నాయి; ఛాయాచిత్రాలకు వాటి సొంత షరతులు ఉన్నాయి, అవి ఛాయాచిత్రాల
మూలాలలో ఉన్నాయి.

---
title: 'సమితులు, తర్కం, గణన: అధితర్కానికి ఒక బహిరంగ పరిచయం'
lang: te
author:
- Richard Zach
- Open Logic Project
description: |
  రిచర్డ్ జాక్ రాసిన అధితర్కపు బహిరంగ పాఠ్యపుస్తకం Sets, Logic, Computationకు కృత్రిమ మేధ చేసిన తెలుగు అనువాదం: మొదటిస్థాయి విధేయ తర్కపు నిరూపణ సిద్ధాంతం, నమూనా సిద్ధాంతం, సంపూర్ణతా సిద్ధాంతం, ట్యూరింగ్ యంత్రాల ద్వారా గణనీయత, మొదటిస్థాయి విధేయ తర్కం నిర్ణయించదగినది కాకపోవడం
---
