# 데이터 스키마

`products.csv` 한 행 = 모델 1개(스펙 전용). 가격은 `prices.csv`에 모델×지역 1행으로 분리한다
(2026-12-19 지역별 링크 분리 0단계). 파생 지표는 빌드 시 계산한다 (CSV에 저장하지 않음).

## 파생 지표 공식
- 사용가능Wh = capacity_wh × 0.85 (AC 인버터 효율 가정, 방법론 페이지에 근거 명시)
- $/사용가능Wh = prices.csv의 us 행 price ÷ 사용가능Wh (기본 정렬, 낮을수록 좋음)
- Wh/$ = capacity_wh ÷ price (높을수록 좋음)
- 평생 $/kWh = price ÷ ((capacity_wh ÷ 1000) × cycle_life)
- 용도 가동시간 = 사용가능Wh ÷ 기기 평균소비전력(W), 단 ac_surge_w가 기동전력 미만이면 해당 용도에서 제외

## 입력 규칙
- prices.csv: `model_id,region,currency,price,price_source,price_url,price_checked_at,in_stock,affiliate_url,awin_mid,local_model_name,spec_note,notes`.
  region은 소문자 국가 코드(us/de/uk/fr/nl/ca/au/es/it), 현재 공개 지역은 us뿐이다.
  비미국 행을 추가해도 미국 가격·링크는 건드리지 않는다. 유럽·영국 가격은 VAT 포함 표시가 그대로 기록.
- price는 제조사 공식 스토어 가격만. Amazon 가격은 Creators API 자격 획득 전까지 입력·표시 금지.
- price_checked_at은 ISO 8601 (예: 2026-12-17T09:00:00Z). 신선도 규칙은 지역 오퍼별로 독립 적용:
  72시간 경과 시 stale 배지, 7일 경과 시 가격 숨김.
- 스펙은 공식 스펙시트/매뉴얼 기준. 확인 못 한 값은 비워 둔다 (추정 입력 금지).
- affiliate_url은 해당 지역 제휴 승인 후에만 채우고 awin_mid를 함께 기록한다. 그 전에는 price_url(공식 스토어 링크)로 연결.
- 가격 이력은 갱신할 때마다 `price-history.csv`에 행을 추가해 누적한다 (model_id, region, currency, price, checked_at, in_stock).
