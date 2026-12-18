# WhPerDollar 커뮤니티 노출 준비 — Reddit 규칙 조사 + 게시글/Pinterest 초안

> 조사일: 2026-12-18 (KST). 실제 게시·가입·제출은 하지 않음. 조사와 초안만.
> 데이터 출처: https://whperdollar.com/data/products.json (generated_at 2026-12-17T16:45:16Z, prices_last_checked 2026-12-17, CC BY 4.0)
> 방법론(데이터셋 명시): usable Wh = 정격 용량 × 0.85, 가격은 제조사 브랜드 스토어 USD, 7일 내 미확인 가격은 비공개 처리. **실측 테스트 아님, 런타임은 추정치.**

## 핵심 결론 먼저

- 조사한 서브레딧 대부분이 자기홍보/제휴 링크를 금지하거나 강하게 제한한다. **링크 포함 게시글을 그대로 올리는 것은 r/CPAP·r/solar에서 규칙 위반 소지가 크고, r/preppers도 상업적 자기 콘텐츠 링크는 허용 범위를 벗어난다.**
- 안전한 순서: ① 계정으로 해당 커뮤니티에서 링크 없는 유용한 댓글 참여로 이력 쌓기 → ② 모드메일로 사전 허가 문의 → ③ 허가받은 경우에만 아래 초안 사용. 허가가 없으면 본문 데이터만(링크 없이) 공유하거나, 질문 스레드에 계산법만 답변.
- Reddit 전체 정책: 9:1(10%) 규칙은 2017년 사이트 전체 강제 집행이 중단됐고, 지금은 각 서브레딧 규칙이 결정한다. 스팸 정책상 기여 대부분이 자기 사업 링크인 계정은 스팸으로 취급될 수 있다. 출처: https://www.verticality.co/blog/reddit-self-promotion-rules-by-subreddit/ , https://redseed.ai/blog/reddit-self-promotion-rules

---

## 1. 서브레딧별 규칙 확인

주의: Reddit 공식 규칙 페이지 직접 열람이 아닌, 규칙을 미러링/요약한 제3자 페이지 검색 결과 기준이다. 게시 전 반드시 해당 서브레딧 사이드바/규칙 페이지에서 재확인할 것. 확인 못 한 항목은 "미확인"으로 표시.

### r/preppers
- 자기홍보: 규칙 16 "Advertising, Self-promotion, Monetization" — 광고·자기홍보·판매/구매 게시글 **불허**. 제품 언급은 URL 단축기 없이, **추천으로 수익화하지 않는 경우**에만 가능. 제품/세일 공지 목적 게시글 부적합.
- 자기 콘텐츠 링크: 규칙 17 — 정기적으로 참여하는 경우에 한해, **비상업적(noncommercial)** 자기 콘텐츠 링크를 가끔 게시 가능(뒷부분 잘려 전체 문구 미확인). → 제휴 링크가 있는 WhPerDollar는 "상업적"으로 해석될 가능성이 높아 이 예외에 기대기 어려움.
- 링크 게시 형식: 규칙 22 — 외부 링크 게시글은 페이지 설명 + 토론 포인트 필수, 클릭해야만 내용을 알 수 있는 링크는 부적합.
- 계정 요건: 제3자 분석 기준 최소 카르마/계정 기간 관련 수치(30)가 있으나 어느 쪽인지 표기가 엇갈려 **미확인**. 신규 계정 게시 제한(카르마 요건)이 있다는 언급은 복수 출처에서 확인.
- 플레어: 필요. 예: 일반 대비 질문은 "Prepping for Tuesday", 인프라 붕괴급은 "Prepping for Doomsday" 플레어 사용 안내가 있음.
- 출처: https://reddifier.com/free-subreddit-analysis-tool/r/preppers (규칙 미러, rules updated 2026-07-23 표기), https://www.replyhey.com/subreddits/preppers (2026-09-15 확인 표기)

### r/solar
- 자기홍보: 규칙 "Self-Promotion / Lead generation / Solicitation of Business / Referrals" — 본인이 관련된(affiliated) 것을 논의/링크하는 게시글·댓글, 리드 생성, 추천 코드 **제한/금지**, 반복 위반·DM 우회 시 밴. (과거 2018 규칙은 자기홍보 10% 이내였으나 현재 규칙은 더 엄격한 것으로 보임)
- 주제 적합성: "No battery, EV, crypto, AI, etc. posts/comments; r/solar is for discussion of solar PV systems" — 배터리 중심 글은 주제 외. 파워스테이션 랭킹 글은 부적합할 가능성 높음.
- 계정 요건: 신규/저카르마 계정 게시 금지(구체 수치 미확인).
- 기타: 블로그 복사-붙여넣기 금지, 제목에 URL 금지, 이미지는 Reddit 업로드만, 일부 사이트 제한.
- 플레어 요건: 미확인.
- 출처: https://reddifier.com/free-subreddit-analysis-tool/r/solar , https://kissmypost.com/subreddit/solar , https://www.replyhey.com/subreddits/solar (2026-08-15 확인 표기)

### r/CPAP
- 자기홍보: 규칙 "No spam or advertisements" — 자기 광고, 브랜드 게시글/설문, 유료 후기, **판매 수수료를 받는 링크 게시**, 근무 회사 홍보, 교육 콘텐츠로 위장한 광고 **전부 금지**. → 제휴 관계가 있는 사이트 링크는 명시적으로 금지 범주.
- 기타: CPAP 장비 판매/모집 금지(마켓플레이스 아님), 잘못된 정보·노골적 AI 생성 콘텐츠 금지, 진단 요청 금지.
- 계정 요건(카르마/기간): 미확인.
- 플레어: 플레어 시스템 존재하나 필수 여부 미확인.
- 출처: https://reddifier.com/free-subreddit-analysis-tool/r/CPAP (rules updated 2026-07-07 표기), https://kissmypost.com/subreddit/CPAP
- 판단: 아래 CPAP 초안은 r/CPAP에 링크 포함 게시하면 안 된다. 링크 없이 계산법만 공유하거나 모드 사전 허가가 전제. 의료 조언으로 읽히지 않게 "용량 산수"로만 한정할 것.

### r/PortablePowerStations
- 존재 여부: **존재 확인** — 복수 외부 사이트가 이 서브레딧의 소유자 댓글/스레드를 인용·집계하고 있음.
- 자기홍보/링크/계정/플레어 규칙: **미확인** (규칙 미러 페이지를 찾지 못함). 게시 전 사이드바 직접 확인 필수.
- 출처(존재 근거): https://cafiresupply.com/portable-power-stations/ , https://cafiresupply.com/methodology/ , https://theverdictlab.com/reviews/ecoflow-delta-2-max-vs-anker-solix-c1000
- 판단: 주제 적합성은 가장 높지만 규칙 미확인 상태에서는 1순위 후보로 두되, 모드메일 문의 후 진행이 안전.

### r/VanLife
- 자기홍보: 순수 자기홍보(참여 없이 자기 채널/링크만 게시) 금지·밴 사유라는 요약이 있음. 세부 허용 범위 미확인.
- 계정 요건: 2026-02부터 AutoMod 필터 — 게시글은 **계정 7일 이상 + 카르마 2 이상** 필요, 미달 시 무통보 삭제(제3자 분석 기준).
- 플레어 요건: 미확인.
- 출처: https://vanderlust.app/blog/vanlife-reddit-bots-and-ai-2026/ , https://sfwdog.com/nomads/vanlife/van-life
- 판단: 냉장고/전력 글은 주제와 맞을 수 있으나, 밴 생활 맥락(실사용 셋업)이 없는 데이터 글은 광고로 읽힐 위험. 댓글 참여 이력 선행.

### r/urbancarliving
- 자기홍보: 규칙 2 "Keep posts on topic / limited self promotion / No spam" — 제한적 자기홍보만 허용(구체 기준 미확인). 규칙 4 "No AI-Generated or Low Effort Content".
- 계정 요건/플레어: 미확인.
- 출처: https://kissmypost.com/subreddit/urbancarliving , https://sfwdog.com/nomads/vanlife/urban-car-living
- 판단: 차박 전력 수요와 관련은 있으나 커뮤니티 성격상 상업 링크 반감이 큼. 후순위.

### 요약표

| 서브레딧 | 자기홍보/제휴 링크 | 계정 요건 | 플레어 | 권장 |
|---|---|---|---|---|
| r/preppers | 광고·수익화 추천 금지, 비상업 자기링크만 정기 참여자 예외 | 수치 미확인, 신규 제한 있음 | 필요 (Tuesday/Doomsday 등) | 모드 문의 후, 링크 없는 데이터 글 우선 |
| r/solar | 관련 링크·리드생성 금지, 배터리 글 주제 외 | 신규/저카르마 게시 금지 | 미확인 | 비권장 |
| r/CPAP | 수수료 링크 포함 광고 전면 금지 | 미확인 | 미확인 | 링크 게시 금지, 계산법만 |
| r/PortablePowerStations | 미확인 (존재는 확인) | 미확인 | 미확인 | 규칙 확인+모드 문의 후 1순위 |
| r/VanLife | 순수 자기홍보 금지 | 7일+카르마 2 (2026-02~) | 미확인 | 참여 이력 후 검토 |
| r/urbancarliving | 제한적 허용, AI/저노력 금지 | 미확인 | 미확인 | 후순위 |

---

## 2. 데이터 기반 게시글 초안 (영어)

공통 원칙: 본문만으로 완결되는 가치, 사이트 링크 1회(출처 표기), 제휴+비실측 투명 공개, 가짜 개인 경험담 없음. 수치는 전부 products.json (가격 확인일 2026-12-17, 제조사 US 스토어 가격). 재고 상태(in_stock=false인 모델 다수)는 게시 시점에 재확인 필요 — 아래 표에 병기함.

### 초안 A — 냉장고 백업 런타임

**제목 후보**
1. How many Wh does a fridge actually need for 12 hours? I ran the numbers across 44 power stations
2. Fridge backup sizing: usable Wh vs rated Wh, with a worked table (prices checked Dec 17, 2026)

**본문**

> A common sizing mistake is comparing rated Wh directly to runtime. Two adjustments matter:
>
> 1. **Usable capacity is less than rated.** I use usable Wh = rated Wh × 0.85 as a planning factor (inverter losses + not draining to zero). Your mileage will vary by unit and load.
> 2. **Fridges cycle.** What matters is average draw, not the nameplate. Using a planning assumption of 100W average draw, 12 hours needs 1,200Wh *usable* — that's about 1,412Wh *rated* (1,200 / 0.85). For 24 hours, double it: ~2,824Wh rated.
>
> Surge is the other filter: compressor startup can spike well above running draw, so I screen for ≥1,200W surge in my dataset. Check your fridge's startup draw if you can measure it.
>
> Worked examples from manufacturer specs and brand-store prices checked **2026-12-17** (runtime = usable Wh / 100W, an estimate, not a test):
>
> | Model | Rated Wh | Usable Wh (×0.85) | Est. fridge runtime | Price (Dec 17) | $/usable Wh |
> |---|---|---|---|---|---|
> | Pecron E1000LFP | 1,024 | 870 | ~8.7 h | $399 | $0.46 |
> | BLUETTI AC180 | 1,152 | 979 | ~9.8 h | $499 | $0.51 |
> | VTOMAN Jump 1800 | 1,408 | 1,197 | ~12.0 h | $499 | $0.42 |
> | Pecron E1500LFP V3 | 1,536 | 1,306 | ~13.1 h | $549 | $0.42 |
> | FOSSiBOT F2400 | 2,048 | 1,741 | ~17.4 h | $599 | $0.34 |
> | OUPES Mega 2 V2 | 2,048 | 1,741 | ~17.4 h | $649 | $0.37 |
> | Pecron E3600LFP | 3,072 | 2,611 | ~26.1 h | $999 | $0.38 |
>
> Two takeaways: (1) the ~1kWh class that gets recommended a lot lands under 10 hours at a 100W average — fine for an overnight outage, short for a full day; (2) $/usable Wh drops a lot in the 2kWh class, so if fridge runtime is the goal, upsizing is usually cheaper per hour than buying small.
>
> Caveats: if your fridge averages 75W, multiply runtimes by 1.33; at 150W, multiply by 0.67. Ambient temperature, door openings, and defrost cycles move the average a lot. Measuring your own fridge with a plug-in meter for 24h beats any assumption here, mine included.
>
> Disclosure: I run WhPerDollar, a small data site that ranks power stations by $/usable Wh and estimated runtime by use case; it may earn affiliate commissions, and nothing there is hands-on tested — specs are manufacturer-published and runtimes are estimates like the ones above. Full dataset (CC BY 4.0) if you want to check my math: https://whperdollar.com/for/refrigerator/
>
> If you've measured your fridge's actual average draw, I'd be interested in the number and fridge type — trying to sanity-check the 100W assumption.

**게시 메모 (한국어)**
- 적합 후보: r/PortablePowerStations(규칙 확인 후), r/preppers(모드 허가 시, "Prepping for Tuesday" 플레어 추정 — 게시 전 확인).
- 재고: 데이터 기준 BLUETTI AC180·OUPES Mega 2 V2만 in_stock=true, 나머지는 false. 게시 직전 가격·재고 재확인하고, 품절 모델은 표에서 빼거나 표기할 것.
- 마지막 문단의 질문은 실제 토론 유도용. 답글이 오면 100W 가정을 업데이트하는 후속이 자연스러움.

### 초안 B — CPAP 하룻밤 필요 용량 계산

**제목 후보**
1. CPAP backup sizing math: how many Wh for one night, two nights, three nights
2. Sizing a power station for CPAP: the 0.85 factor most listings don't mention

**본문**

> This is just sizing arithmetic, not medical advice — for anything about your therapy settings, your clinician and your machine's manual come first.
>
> The formula: **rated Wh needed = (average draw W × hours) / 0.85**. The 0.85 accounts for inverter losses and not running the battery to empty; treat it as a planning factor, not a guarantee.
>
> Using a planning assumption of 50W average draw and an 8-hour night:
>
> - 1 night: 50W × 8h = 400Wh usable → **~471Wh rated minimum**
> - 2 nights: 800Wh usable → **~941Wh rated**
> - 3 nights: 1,200Wh usable → **~1,412Wh rated**
>
> Your actual draw depends heavily on settings — heated humidification and heated tubing raise it substantially. Sensitivity check for one 8-hour night: at 30W average you need ~282Wh rated; at 50W, ~471Wh; at 90W, ~847Wh. If you can, measure your machine's overnight consumption with a plug-in meter before buying anything; one measured night is worth more than any table, including this one.
>
> Examples from manufacturer specs, brand-store prices checked **2026-12-17** (runtime = usable Wh / 50W, an estimate, not a test):
>
> | Model | Rated Wh | Usable Wh (×0.85) | Est. nights @50W, 8h | Price (Dec 17) |
> |---|---|---|---|---|
> | Pecron E1000LFP | 1,024 | 870 | ~2.2 nights | $399 |
> | OUPES Mega 1 Lite | 1,024 | 870 | ~2.2 nights | $489 |
> | BLUETTI AC180 | 1,152 | 979 | ~2.4 nights | $499 |
> | Pecron E1500LFP V3 | 1,536 | 1,306 | ~3.3 nights | $549 |
>
> Note the pattern: a ~1kWh unit covers about two nights at 50W, but if your measured draw is closer to 90W, that same unit is roughly one night (870 / 90 ≈ 9.7h). Sizing to your measured draw matters more than brand choice at this scale. Also check whether your machine has a manufacturer DC adapter option — running DC-to-DC can avoid inverter losses entirely, which changes the math in your favor.
>
> Disclosure: I run WhPerDollar, a data site ranking power stations by $/usable Wh and estimated runtime by use case; it may earn affiliate commissions, and nothing there is hands-on tested — specs are manufacturer-published and runtimes are estimates. Dataset (CC BY 4.0): https://whperdollar.com/for/cpap/
>
> If you've measured your machine's overnight Wh, sharing the machine model, humidifier setting, and measured number would help everyone sanity-check these assumptions.

**게시 메모 (한국어)**
- r/CPAP에는 링크 포함 게시 금지(수수료 링크 명시 금지). 사용처는 ① 모드 허가 받은 경우 ② 링크·사이트명 제거한 계산법 버전으로 질문 스레드 답변 ③ r/PortablePowerStations 등 규칙 확인된 곳.
- 재고: 데이터 기준 OUPES Mega 1 Lite·BLUETTI AC180 in_stock=true, Pecron 2종 false. 게시 전 재확인.
- 의료 조언 경계: 설정 변경 권유 없음, 측정 권유와 제조사 DC 어댑터 확인까지만.

---

## 3. Pinterest 핀 초안 3개

공통: 세로형 1000×1500px 권장, 실제 이미지 제작은 하지 않음(구성안만). 핀 설명에 제휴 가능성 문구 포함 권장(Pinterest 정책상 제휴 링크는 공개 필요 — 게시 전 정책 재확인). 링크는 각 용도 페이지로.

### 핀 1 — 냉장고 백업
- 제목: How Long Will a Power Station Run Your Fridge? Runtime Chart by Battery Size (Wh)
- 설명: Fridge backup sizing without the guesswork: usable Wh = rated Wh × 0.85, and at a 100W average draw you need ~1,412Wh rated for 12 hours. Chart shows estimated fridge runtime for 1kWh, 1.5kWh, 2kWh and 3kWh portable power stations, with $/usable Wh from manufacturer-store prices checked Dec 17, 2026. Estimates from published specs, not hands-on tests. Full data table at WhPerDollar (may contain affiliate links). #PowerStation #FridgeBackup #PowerOutage #EmergencyPreparedness #SolarGenerator
- 이미지 구성안: 상단 큰 텍스트 오버레이 "How long will it run your FRIDGE?" / 중단 막대 차트 4개(1,024Wh≈8.7h, 1,536Wh≈13.1h, 2,048Wh≈17.4h, 3,072Wh≈26.1h, 100W 평균 가정 표기) / 하단 "Usable Wh = Rated × 0.85 · Prices checked Dec 17, 2026 · whperdollar.com". 배경은 냉장고+파워스테이션 일러스트/사진, 텍스트 대비 확보.
- 링크: https://whperdollar.com/for/refrigerator/
- 보드 제안: "Power Outage Preparedness" 또는 "Home Backup Power"

### 핀 2 — CPAP
- 제목: CPAP Battery Backup: How Many Wh Do You Need for One Night? (Sizing Chart)
- 설명: CPAP backup power math: at a 50W average draw, one 8-hour night needs ~471Wh rated, two nights ~941Wh, three nights ~1,412Wh (using usable Wh = rated × 0.85). Heated humidifiers raise draw a lot — measure your machine overnight if you can. Example models with prices checked Dec 17, 2026; estimates from manufacturer specs, not hands-on tests, and not medical advice. Full table at WhPerDollar (may contain affiliate links). #CPAP #SleepApnea #BatteryBackup #PowerOutage #CPAPTravel
- 이미지 구성안: 상단 텍스트 오버레이 "CPAP backup: how many Wh per night?" / 중단 3행 표(1 night ≈471Wh rated, 2 nights ≈941Wh, 3 nights ≈1,412Wh, 50W·8h 가정 명시) / 하단 주의 문구 "Heated humidifier = higher draw. Measure yours." + whperdollar.com. 차분한 야간 톤 배경, 의료기기 사진 사용 시 과장 연출 금지.
- 링크: https://whperdollar.com/for/cpap/
- 보드 제안: "CPAP Tips & Travel" 또는 "Sleep Apnea Resources"

### 핀 3 — $/Wh 랭킹
- 제목: Cheapest Power Station per Usable Wh? 44 Models Ranked by $/Wh (Dec 2026 Prices)
- 설명: Watt-hours per dollar is the spec that decides value. We ranked portable power stations by $/usable Wh (usable = rated × 0.85) using manufacturer-store prices checked Dec 17, 2026 — the 2kWh class came in near $0.34–0.37/usable Wh vs ~$0.46–0.51 for popular 1kWh models. Spec-based estimates, not hands-on reviews; prices and stock change, check the date. Full ranking at WhPerDollar (may contain affiliate links). #PortablePowerStation #SolarGenerator #OffGrid #VanLife #EmergencyPower
- 이미지 구성안: 상단 텍스트 오버레이 "$ per usable Wh — 44 power stations ranked" / 중단 순위 리스트형 그래픽(상위 5개 모델명 + $/usable Wh + 가격, 확인일 표기) / 하단 "Rated Wh lies. Usable Wh doesn't. · whperdollar.com". 숫자 가독성 우선, 브랜드 로고 도용 금지(텍스트 표기만).
- 링크: https://whperdollar.com/
- 보드 제안: "Portable Power Stations" 또는 "Off-Grid & Solar Gear"
- 주의: "44 models"는 사이트 페이지 수 기준 수치로, 게시 전 실제 모델 수 재확인 필요. 상위 모델 다수가 데이터상 품절(in_stock=false)이므로 핀 제작 시점에 재고·가격 갱신 후 수치 교체할 것.

---

## 부록: 사용한 실제 수치 (products.json, 가격 확인일 2026-12-17)

| 모델 | 정격 Wh | usable Wh | 냉장고(100W) | CPAP(50W) | 가격 | $/usable Wh | 재고(데이터) |
|---|---|---|---|---|---|---|---|
| FOSSiBOT F2400 | 2,048 | 1,740.8 | 17.41h | 34.82h | $599 | 0.3441 | false |
| OUPES Mega 2 V2 | 2,048 | 1,740.8 | 17.41h | 34.82h | $649 | 0.3728 | true |
| Pecron E3600LFP | 3,072 | 2,611.2 | 26.11h | 52.22h | $999 | 0.3826 | false |
| VTOMAN Jump 1800 | 1,408 | 1,196.8 | 11.97h | 23.94h | $499 | 0.4169 | false |
| Pecron E1500LFP V3 | 1,536 | 1,305.6 | 13.06h | 26.11h | $549 | 0.4205 | false |
| Pecron E1000LFP | 1,024 | 870.4 | 8.70h | 17.41h | $399 | 0.4584 | false |
| BLUETTI AC180 | 1,152 | 979.2 | 9.79h | 19.58h | $499 | 0.5096 | true |
| OUPES Mega 1 Lite | 1,024 | 870.4 | 8.70h | 17.41h | $489 | 0.5618 | true |

용도 가정값(데이터셋): 냉장고 평균 100W·서지 1,200W·목표 12h / CPAP 평균 50W·서지 200W·목표 8h.
