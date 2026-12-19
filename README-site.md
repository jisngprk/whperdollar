# WhPerDollar 사이트 빌드·배포 가이드

정적 사이트. Python 표준 라이브러리만 쓰는 `build.py`가 `data/products.csv`를 읽어
`site/` 폴더에 HTML을 생성한다. 프레임워크·패키지 설치 없음.

## 빌드

```bash
cd ~/workspace/side-projects/wh-per-dollar
python3 build.py                 # 실제 데이터(data/products.csv) → site/
```

옵션:

- `--csv <path>` 다른 CSV 사용 (예: `data/fixture.csv` 테스트 데이터)
- `--out <dir>` 출력 폴더 변경 (기본 `site/`)
- `--now <ISO8601>` 빌드 시각 고정 (가격 신선도 판정 기준, 테스트용)

fixture 검증 빌드 (가짜 모델 6개, 전 페이지에 FIXTURE 배너 + noindex 자동 적용):

```bash
python3 build.py --csv data/fixture.csv --now 2026-12-17T15:00:00Z
```

로컬 미리보기:

```bash
python3 -m http.server 8000 --directory site
# http://localhost:8000
```

## 페이지 구조

- `/` 홈 랭킹 표 ($/사용가능Wh 기본 정렬, JS 정렬·필터: 용량 구간/예산/브랜드/확장/검색)
- `/for/refrigerator|cpap|router-nas|furnace-blower|sump-pump/` 용도 페이지
  (가정 명시, 서지 미달 제외, 목표시간 충족/미충족 분리)
- `/models/<model_id>/` 모델 상세 (CSV 행마다 자동 생성)
- `/methodology/`, `/disclosure/`
- `/uk/` 영국 섹션 (2026-12-19 공개): `/uk/` 홈 랭킹(영국 오퍼 있는 모델만,
  GBP·VAT 포함, £/사용가능Wh), `/uk/models/<model_id>/`, `/uk/methodology/`,
  `/uk/disclosure/`. 용도 페이지는 2단계. 제휴 승인 전이라 링크는 `price_url`로
  연결되고, 승인 후 해당 지역 행 `affiliate_url`만 채우면 자동 교체된다.
  헤더 나라 탭 US | UK, hreflang은 대응 페이지가 있는 지역끼리만 상호 링크.
- `/sitemap.xml`, `/robots.txt`, `/style.css`, `/app.js`

## 데이터 갱신 방법

1. 스펙은 `data/products.csv`, 가격은 `data/prices.csv`(모델×지역 1행) 편집 (스키마·입력 규칙은 `data/README.md`).
   - `price`는 제조사 공식 스토어 가격만. Amazon 가격 입력 금지
     (Creators API 자격 획득 전까지).
   - 가격을 확인하면 `price_checked_at`을 확인 시각(ISO 8601 UTC)으로 갱신.
   - `affiliate_url`은 해당 지역 제휴 승인 후에만 채우고 `awin_mid`를 함께 기록한다. 비어 있으면 `price_url`로 연결.
   - 확인 못 한 스펙은 비워 둔다 (추정 입력 금지).
2. 가격 이력 누적: 갱신할 때마다 `data/price-history.csv`에 행 추가
   (`model_id,region,currency,price,checked_at,in_stock`).
3. 재빌드: `python3 build.py` 후 배포.

가격 신선도 규칙은 빌드 시 자동 적용된다: 확인 72시간 경과 시 stale 배지,
7일 경과 시 가격과 가격 파생 지표($/사용가능Wh·Wh/$·평생$/kWh)를 숨기고
"Check price" 링크만 표시, 랭킹 최하단 정렬. 그래서 **최소 주 1회 가격 확인 +
재빌드**가 필요하다. 재빌드 없이 방치하면 가격이 하나씩 숨겨진다 (의도된 동작).

## 배포 (Cloudflare Pages) — Park 단계 포함

전제: 도메인 whperdollar.com 구매와 Cloudflare 계정은 Park 본인 단계.
구매 전에는 배포하지 않는다.

방법 A — Git 연동 (권장, 갱신이 push 한 번으로 끝남):

1. 이 폴더를 GitHub repo로 push (`.gitignore`에 `site/` 포함 권장 — 빌드 산출물).
2. Cloudflare 대시보드 → Workers & Pages → Create → Pages → Connect to Git.
3. Build command: `python3 build.py`, Build output directory: `site`.
4. 배포 후 Custom domains에서 whperdollar.com 연결 (Cloudflare Registrar로
   구매했다면 DNS 자동 설정).
5. 이후 데이터 갱신 = CSV 수정 + push → 자동 재빌드·배포.

방법 B — 직접 업로드:

1. `python3 build.py` 실행.
2. Cloudflare Pages → Create → Upload assets → `site/` 폴더 업로드.

주의:

- **fixture 빌드 결과를 배포하지 말 것.** fixture 빌드는 배너·noindex·
  robots 전체 차단이 자동 적용되지만, 배포 전에는 반드시 실제 CSV로 재빌드한다.
- canonical·sitemap은 `https://whperdollar.com` 기준 하드코딩 (`build.py`의
  `BASE_URL`). 도메인이 바뀌면 그 상수만 수정.
- 제휴 승인 후: `affiliate_url` 채우고 재빌드. Amazon Associates 가입 후에는
  고지 문구에 "As an Amazon Associate I earn from qualifying purchases." 추가
  (`build.py`의 disclosure 페이지와 `DISCLOSURE_SHORT`).
