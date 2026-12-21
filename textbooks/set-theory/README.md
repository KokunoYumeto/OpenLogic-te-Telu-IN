# సమితి సిద్ధాంతం: ఒక బహిరంగ పరిచయం

*సమితి సిద్ధాంతం: ఒక బహిరంగ పరిచయం* అనేది టిమ్ బటన్ రచించిన, సమితి సిద్ధాంత తత్వశాస్త్రానికి
క్లుప్త పరిచయమైన [*Set Theory: An Open Introduction*](https://st.openlogicproject.org/)కు తెలుగు
అనువాదం. తర్కంలో కొంచెం నేపథ్యమూ, కొంత ఉన్నత పాఠశాల గణితమూ ఉన్న విద్యార్థుల కోసం ఇది
రాయబడింది. ఈ పుస్తకం ముగిసేసరికి, దీన్ని చదివే విద్యార్థులకు కింది విషయాలపై కొంత అవగాహన
కలగవచ్చు:

- సమితి సిద్ధాంతం ఎందుకు పుట్టింది;
- గణితంలోని విస్తారమైన భాగాలను సమితి సిద్ధాంతం + అంకగణితానికి ఎలా తగ్గించాలి;
- అంకగణితాన్ని సమితి సిద్ధాంతంలో ఎలా ఇమడ్చాలి;
- సమితి యొక్క సంచిత దశలవారీ భావన అంటే ఏమిటి;
- ZFC స్వీకృతాలను సమర్థించడానికి ఎలా ప్రయత్నించవచ్చు.

పాఠంలోని విషయంలో చాలా భాగం [టిమ్ బటన్](http://www.nottub.com/) రాసిన *Open Set Theory* నుంచి
వచ్చింది.

అనువాదం కృత్రిమ మేధ చేసినది; ఏ మనిషీ దాన్ని సమీక్షించలేదు. ఈ పుస్తకపు సొంత పాఠాలను (ఈ పుస్తకం గురించి, అధ్యాయాల సారాంశాలు, ఈ పుస్తకానికే చెందిన
పరిచయాలు) Claude Opus 5.5 (Anthropic, effort xhigh) అనువదించింది;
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
- `locale/te/textbooks/set-theory/`లో
  `latexmk -r ../../latexmkrc settheory-screen.tex`ను, లేదా కేవలం `make`ను నడపండి.

git ద్వారా:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN.git te
cd te/textbooks/set-theory
latexmk -r ../../latexmkrc settheory-screen.tex
```

`settheory-screen.tex` తెరపై చదవడానికి రంగుల రూపాన్ని (`settheory-screen-te.pdf`)
తయారుచేస్తుంది. అది అసలు పుస్తకం ఉన్న `settheory.tex`ను లోడ్ చేస్తుంది; అది
`locale/te/content/`లోని అనువదించిన పాఠాలను చేర్చుకుంటుంది.

[![క్రియేటివ్ కామన్స్ అనుమతి](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.te)

[టిమ్ బటన్](http://nottub.com/) రచించిన
[*Set Theory*](https://st.openlogicproject.org/)
[క్రియేటివ్ కామన్స్ అట్రిబ్యూషన్ 4.0 అంతర్జాతీయ
అనుమతి](https://creativecommons.org/licenses/by/4.0/deed.te) కింద
లభిస్తుంది; ఈ అనువాదం కూడా అంతే. ముఖచిత్రంలోని చిత్తరువులు మాథ్యూ లెడ్‌బీటర్ వేసినవి, CC BY-NC 4.0 అనుమతి కింద ఉన్నాయి; జీవిత చరిత్రలలోని ఛాయాచిత్రాలకు వాటి సొంత షరతులు ఉన్నాయి, అవి పుస్తకం చివర
పేర్కొనబడ్డాయి.

---
title: 'సమితి సిద్ధాంతం: ఒక బహిరంగ పరిచయం'
lang: te
author:
- Tim Button
- Open Logic Project
description: |
  టిమ్ బటన్ రాసిన బహిరంగ పాఠ్యపుస్తకం Set Theoryకు కృత్రిమ మేధ చేసిన తెలుగు అనువాదం: సమితి సిద్ధాంతం, దాని తత్వశాస్త్రం
---
