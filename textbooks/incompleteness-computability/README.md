# అసంపూర్ణత, గణనీయత

*అసంపూర్ణత, గణనీయత* అనేది రిచర్డ్ జాక్ రచించిన, గ్యోడెల్ అసంపూర్ణతా సిద్ధాంతాలపైనా గణనీయతా
సిద్ధాంతంపైనా పాఠ్యపుస్తకమైన [*Incompleteness and Computability*](https://ic.openlogicproject.org/)కు
తెలుగు అనువాదం. Open Logic Project ఆధారంగా, కాల్గరీ విశ్వవిద్యాలయపు Logic III కోర్సు కోసం ఇది
రూపొందింది. పునరావృత్త ప్రమేయాల సిద్ధాంతం, వాక్యనిర్మాణపు అంకగణితీకరణ, మొదటి, రెండవ
అసంపూర్ణతా సిద్ధాంతాలు, అంకగణిత నమూనాలు, ద్వితీయ-స్థాయి తర్కం, లాంబ్డా కలనశాస్త్రం దీనిలోని విషయాలు.

అనువాదం కృత్రిమ మేధ చేసినది; ఏ మనిషీ దాన్ని సమీక్షించలేదు. ఈ పుస్తకపు సొంత పాఠాలను (ముందుమాట, అధ్యాయాల సారాంశాలు, ఈ పుస్తకానికే చెందిన
విభాగాలు) Claude Opus 5.5 (Anthropic, effort xhigh) అనువదించింది;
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
- `locale/te/textbooks/incompleteness-computability/`లో
  `latexmk -r ../../latexmkrc ic-screen.tex`ను, లేదా కేవలం `make`ను నడపండి.

git ద్వారా:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-te-Telu-IN.git te
cd te/textbooks/incompleteness-computability
latexmk -r ../../latexmkrc ic-screen.tex
```

`ic-screen.tex` తెరపై చదవడానికి రంగుల రూపాన్ని (`ic-screen-te.pdf`),
`ic-print.tex` ముద్రణకు నలుపు-తెలుపు రూపాన్ని (`ic-print-te.pdf`)
తయారుచేస్తాయి. రెండూ అసలు పుస్తకం ఉన్న `ic.tex`ను లోడ్ చేస్తాయి; అది
`locale/te/content/`లోని అనువదించిన పాఠాలను చేర్చుకుంటుంది.

[![క్రియేటివ్ కామన్స్ అనుమతి](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.te)

[రిచర్డ్ జాక్](https://richardzach.org/) రచించిన
[*Incompleteness and Computability*](https://ic.openlogicproject.org/)
[క్రియేటివ్ కామన్స్ అట్రిబ్యూషన్ 4.0 అంతర్జాతీయ
అనుమతి](https://creativecommons.org/licenses/by/4.0/deed.te) కింద
లభిస్తుంది; ఈ అనువాదం కూడా అంతే. ముఖచిత్రంలోని చిత్తరువులు మాథ్యూ లెడ్‌బీటర్ వేసినవి, CC BY-NC 4.0 అనుమతి కింద ఉన్నాయి; జీవిత చరిత్రలలోని ఛాయాచిత్రాలకు వాటి సొంత షరతులు ఉన్నాయి, అవి పుస్తకం చివర
పేర్కొనబడ్డాయి.

---
title: 'అసంపూర్ణత, గణనీయత: గ్యోడెల్ అసంపూర్ణతా సిద్ధాంతాలకు ఒక బహిరంగ పరిచయం'
lang: te
author:
- Richard Zach
- Open Logic Project
description: |
  రిచర్డ్ జాక్ రాసిన బహిరంగ పాఠ్యపుస్తకం Incompleteness and Computabilityకు కృత్రిమ మేధ చేసిన తెలుగు అనువాదం: పునరావృత్త ప్రమేయాల సిద్ధాంతం, గ్యోడెల్ అసంపూర్ణతా సిద్ధాంతం, అంకగణిత నమూనాలు, ద్వితీయ-స్థాయి తర్కం, లాంబ్డా కలనశాస్త్రం
---
