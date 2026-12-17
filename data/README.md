# 데이터 스키마

`products.csv` 한 행 = 모델 1개. 파생 지표는 빌드 시 계산한다 (CSV에 저장하지 않음).

## 파생 지표 공식
- 사용가능Wh = capacity_wh × 0.85 (AC 인버터 효율 가정, 방법론 페이지에 근거 명시)
- $/사용가능Wh = price_usd ÷ 사용가능Wh (기본 정렬, 낮을수록 좋음)
- Wh/$ = capacity_wh ÷ price_usd (높을수록 좋음)
- 평생 $/kWh = price_usd ÷ ((capacity_wh ÷ 1000) × cycle_life)
- 용도 가동시간 = 사용가능Wh ÷ 기기 평균소비전력(W), 단 ac_surge_w가 기동전력 미만이면 해당 용도에서 제외

## 입력 규칙
- price_usd는 제조사 공식 스토어 가격만. Amazon 가격은 Creators API 자격 획득 전까지 입력·표시 금지.
- price_checked_at은 ISO 8601 (예: 2026-12-17T09:00:00Z). 72시간 경과 시 stale 배지, 7일 경과 시 가격 숨김.
- 스펙은 공식 스펙시트/매뉴얼 기준. 확인 못 한 값은 비워 둔다 (추정 입력 금지).
- affiliate_url은 제휴 승인 후에만 채운다. 그 전에는 price_url(공식 스토어 링크)로 연결.
- 가격 이력은 갱신할 때마다 `price-history.csv`에 행을 추가해 누적한다 (model_id, price_usd, checked_at, in_stock).
