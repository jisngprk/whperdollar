# WhPerDollar AI 검색 인용 베이스라인

- 측정일: 2026-12-18
- 대상: https://whperdollar.com (휴대용 파워스테이션 $/사용가능Wh 랭킹)
- 방법: 고정 질문 10개를 웹 검색(`browser.search`)으로 실행하고, 반환된 상위 결과(질문당 4~6건)의 출처 도메인·형태·whperdollar.com 노출 여부를 기록.
- **주의: 이 검색 결과는 AI 검색 답변의 대리 지표(proxy)입니다. 실제 ChatGPT/Perplexity 등 AI 답변에서 인용되는지를 직접 측정한 것이 아닙니다.** AI 답변 엔진은 검색 인덱스와 다른 소스를 인용할 수 있으므로, 이 베이스라인은 "검색 상위권에 누가 있는가"의 기록으로만 해석해야 합니다.
- 게시·가입 등 외부 행동은 하지 않았습니다.

## 요약

- **whperdollar.com 노출: 0/10 질문.** 브랜드명과 가장 가까운 질문 10번("Wh per dollar power station ranking")에서도 나타나지 않았습니다.
- 상위권은 대형 미디어가 아니라 **니치 데이터/어필리에이트 사이트**가 장악하고 있습니다. 같은 도메인이 여러 질문에 반복 등장합니다:
  - `portable-power-guide.com` — Q1, Q3, Q6 (3회)
  - `backup-power.org` — Q2, Q4 (2회)
  - `volt-vanguard.com` — Q2, Q9 (2회)
  - `powerthatlasts.com`, `sharpest.ai`, `outdoorpricer.com` — Q1, Q6 ($/Wh 축)
- 경쟁 형태는 크게 세 가지입니다.
  1. **$/Wh 랭킹 표** (Q1·Q6·Q10): 모델별 가격÷용량 표. 가격 출처가 제각각입니다 — 브랜드 공식 스토어(priceperbuck.com, prepperprices.com), eBay 최저 호가(sharpest.ai), Amazon 오퍼(powerthatlasts.com), MSRP(portable-power-guide.com). "사용가능Wh" 기준은 소수(lockergnome.com이 다룬 Power Station Value Index, solargeneratorpicks.com의 usable Wh/$)뿐이라, WhPerDollar의 사용가능Wh 각도는 아직 비어 있는 편입니다.
  2. **용도별 구매 가이드** (Q2·Q4·Q8·Q9): "Best overall / Best value" 픽 + 비교 표. 대부분 실측이 아닌 제조사 스펙·계산 기반임을 명시합니다.
  3. **사이징/계산 가이드** (Q3·Q5): CPAP·냉장고 런타임 계산식과 표. 일부는 계산기(wattsizing.org)를 제공합니다.
- 신선도가 높습니다. 상위 결과 다수가 2026-12월 초~중순 업데이트/가격 확인일을 표기합니다. 주간 가격 갱신 루프가 경쟁 조건입니다.
- Q7(모델 대결)은 전용 vs 페이지(stationarena.com 등)가, Q9(섬프펌프)는 브랜드 공식 블로그(oukitelpower.com)까지 상위에 오릅니다.

## 질문별 결과

| # | 질문 | 상위 출처 도메인 (순위순) | whperdollar.com | 경쟁 형태 |
|---|------|--------------------------|-----------------|-----------|
| 1 | cheapest portable power station per watt hour | priceperbuck.com, sharpest.ai, powerthatlasts.com, portable-power-guide.com, prepperprices.com, outdoorpricer.com | 미노출 | $/Wh 랭킹 표 (브랜드 스토어/eBay/Amazon/MSRP 등 가격 출처 상이) |
| 2 | best power station for refrigerator backup | stayoutageready.com, backup-power.org, specwatt.com, volt-vanguard.com, thetestedhub.com | 미노출 | 용도별 구매 가이드 (픽+런타임 표, CNET 실측 인용 포함) |
| 3 | CPAP overnight power station how big | whatstayson.com, homepowerbench.com, stockedandcharged.com, global24info.com, portable-power-guide.com | 미노출 | 사이징 가이드 (소비전력 표·밤수 계산, 의료 고지) |
| 4 | best value LiFePO4 power station under $1000 | kilowattlink.com, thewattlist.com, rogerbaconoutdoors.com, outputreport.com, backup-power.org | 미노출 | 가격대 구매 가이드 (페르소나/용도별 픽+비교 표, usable Wh 병기 사례 있음) |
| 5 | how long will a 1000Wh power station run a fridge | wattandwarden.com, wattsizing.org, roofandrouter.com, powerfy.com, testedwatts.com | 미노출 | 런타임 계산 가이드·계산기 (공식+가정 명시, 답이 5.7~17시간으로 갈림) |
| 6 | portable power station cost per watt hour comparison | powerthatlasts.com, portable-power-guide.com, sharpest.ai, lockergnome.com, outdoorpricer.com | 미노출 | $/Wh 비교 표·데이터 스냅샷 기사 (중앙값·수명 $/kWh 등 통계형 포함) |
| 7 | EcoFlow DELTA 3 vs Jackery 2000 which is better value | stationarena.com, electricservice101.com, powerstationwatts.com, offgridpick.com, stationarena.com | 미노출 | 1:1 vs 페이지·브랜드 대결 가이드 ($/Wh·시나리오 판정) |
| 8 | best power station for camping 2026 | blackoutwise.com, theoutdoorsupplylab.com, tech-review.cc, aquamarinepower.com, solutionenergy.com, gridspeclab.com | 미노출 | 용도별 구매 가이드 (픽+비교 표, 실측 주장 포함) |
| 9 | power station for sump pump backup surge watts | power-station-guide-c45.pages.dev, machinefanatic.com, oukitelpower.com, volt-vanguard.com | 미노출 | 사이징 가이드+구매 가이드 (HP별 서지 표), 브랜드 공식 블로그 포함 |
| 10 | Wh per dollar power station ranking | backuppowerrecs.com, powerstationranking.com, getstackversus.com, crunchyourdollars.com, solargeneratorpicks.com | 미노출 | Wh/$ 랭킹 표·종합 스코어 랭킹 (64개·56개 모델 규모 주장) |

### 질문별 메모

1. **Q1** — 1위 priceperbuck.com은 브랜드 공식 스토어 가격 기준 $/Wh 표(최저 Bluetti Elite 400 $0.390/Wh). sharpest.ai는 eBay 호가 기준이라 $0.29/Wh까지 내려갑니다. 가격 출처 정의가 곧 차별화 지점입니다.
2. **Q2** — stayoutageready.com은 CNET 랩 실측(2kWh급 냉장고 26~29시간)을 인용해 신뢰도를 확보. 나머지는 스펙·계산 기반임을 스스로 밝힙니다.
3. **Q3** — 전원이 ResMed 공표 소비전력 기반 계산. "가습기 포함 1박 ≈ 510Wh 이상"처럼 답이 수렴합니다. DC vs AC 인버터 손실이 핵심 논점입니다.
4. **Q4** — kilowattlink.com·backup-power.org는 usable Wh(85%)를 병기하기 시작했습니다. 사용가능Wh 각도가 경쟁사에 스며드는 중입니다.
5. **Q5** — 같은 질문에 5.7시간(wattandwarden, 평균 150W 가정)부터 17시간(powerfy, 듀티사이클 반영)까지 답이 갈립니다. 가정 명시가 인용 경쟁의 핵심입니다.
6. **Q6** — powerthatlasts.com은 32개 모델 스냅샷 통계(중앙값 $0.498/Wh, 수명 $/kWh)로 기사형 데이터 콘텐츠를 만듭니다. lockergnome.com 기사는 usable Wh 기준 인덱스(CC BY 4.0 CSV 공개)를 다룹니다 — 데이터 공개가 인용을 부르는 사례입니다.
7. **Q7** — stationarena.com이 vs 페이지 2건으로 상·하위를 차지. 시나리오별 판정("870Wh 이하 용도면 DELTA 3 Classic") 형식이 강합니다.
8. **Q8** — 캠핑은 일반 구매 가이드 경쟁이 가장 치열하고, $/Wh 각도는 약합니다. WhPerDollar의 주 전장은 아닙니다.
9. **Q9** — HP별 서지 표가 표준 형태. oukitelpower.com 같은 브랜드 블로그도 상위에 오르므로, 브랜드 제휴 콘텐츠와도 경쟁합니다.
10. **Q10** — 브랜드명에 가장 가까운 질문인데도 미노출. backuppowerrecs.com(64개 모델 Wh/$ 표), powerstationranking.com(56개 모델 종합 스코어)이 자리를 잡고 있습니다. 모델 수(44개)와 갱신 주기가 비교 대상입니다.

## 주간 루프 추적용 고정 질문 목록

매주 같은 질문·같은 방법으로 재측정하고, whperdollar.com 노출 여부와 순위, 상위 도메인 변화를 이 파일에 날짜별로 추가합니다. 질문 문구는 바꾸지 않습니다(바꾸면 추적 불가).

1. cheapest portable power station per watt hour
2. best power station for refrigerator backup
3. CPAP overnight power station how big
4. best value LiFePO4 power station under $1000
5. how long will a 1000Wh power station run a fridge
6. portable power station cost per watt hour comparison
7. EcoFlow DELTA 3 vs Jackery 2000 which is better value
8. best power station for camping 2026
9. power station for sump pump backup surge watts
10. Wh per dollar power station ranking

### 추적 기록

| 날짜 | whperdollar.com 노출 | 비고 |
|------|----------------------|------|
| 2026-12-18 | 0/10 | 베이스라인. 상위권은 니치 데이터/가이드 사이트, 사용가능Wh 각도는 소수만 사용 |
