# Solar street light power check

An 80 W luminaire is scheduled for 30 W for two hours, 20 W for three and 10 W for three. Moving one hour from low to high raises nightly use from 150 to 170 Wh. The proposed 40 Ah pack provides 512 Wh nominal. At an assumed 80% delivery it falls 40.4 Wh short over three baseline nights. With a hypothetical 50 Ah upgrade at the same fraction, the three-night cushion falls from 62 to 2 Wh.

[Open calculator](https://huggingface.co/spaces/JieyaoLighting/solar-street-light-power-check) · [Report and data](https://doi.org/10.5281/zenodo.25548621) · [Buyer guide](https://www.jieyaolighting.com/news/how-to-check-the-real-wattage-of-a-solar-street-light) · [Jieyao Lighting](https://www.jieyaolighting.com) · [Source](https://github.com/Jay-xu888/solar-street-light-power-check)

## Reproduce

Open index.html offline or run Python 3.9+ in this directory. No packages needed.

    python -m unittest
    python power.py

The second command regenerates scenarios.csv. Rows for 40 Ah (proposal) and 50 Ah (hypothetical upgrade) each move the stated minutes per night from 10 to 30 W while holding eight hours fixed. Call power.check with (luminaire W, hours) pairs. Defaults are a 12.8 V 40 Ah pack, net delivery 0.80, three nights without charge and a separate 120 W PV estimate at three equivalent sun hours and 0.65 overall yield. Both fractions and sun hours are illustrative. Net includes discharge losses. PV yield already includes storage and delivery losses. Do not multiply the two factors together. Reserve and daily balance are separate tests. Minimum net fraction above one means even nominal capacity falls short.

## Evidence and limits

Two anonymized Jieyao planning documents, no bench measurements. A split-light request uses 250 W as a model designation with 80 W PV, 12.8 V 30 Ah and motion control. A constant 250 W for eight hours is a counterfactual test only. A separate proposal supplies the 80 W rating and three scheduled loads above. Neither verifies actual draw, maintained road lighting or battery performance. Auxiliary loads excluded. See report for assumptions and a measurement protocol.

Jay · Yangzhou Jieyao Lighting Equipment Co., Ltd. · jay@jieyaolighting.com · v1.0. Prepared with AI assistance for drafting, software and checks. Code under MIT (LICENSE-MIT.txt). Report, text and original scenario data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Jay, link the DOI and license, and indicate changes. Source quotations, photos and third-party materials excluded.
