# WhPerDollar 무료 디렉터리·리스트 등재 후보 조사 (초안)

- 대상: https://whperdollar.com — 휴대용 파워스테이션을 $/사용가능Wh와 용도별 런타임으로 랭킹하는 데이터 사이트. 데이터 CC BY 4.0 공개, `products.json`/`llms.txt` 제공.
- 조사일: 2026-12-18 (KST). **실제 제출·가입·PR은 하지 않음. 조사만 수행.**
- 유료 등재는 제외. 무료 경로가 있어도 유료 우선심사가 섞인 곳은 그 사실을 명시.
- 확인 못 한 항목은 "미확인"으로 표시. 스타 수는 검색 결과에서 확인된 것만 적음.
- 핵심 판단: WhPerDollar는 "소프트웨어 제품"이 아니라 **데이터셋 + 비교 도구**다. 그래서 소프트웨어 디렉터리(Product Hunt 피처링, AlternativeTo)보다 **데이터셋 호스팅(Kaggle/HF/Zenodo) + 데이터셋 인덱스(Google Dataset Search, awesome-public-datasets) + llms.txt 디렉터리**가 성격이 맞고 승인 확률도 높다. 파워스테이션/프레핑 커뮤니티는 등재 "신청"이 아니라 에디토리얼 링크 제안이라 확률이 낮고 연락처 확인이 필요하다.

## 우선순위 요약

| 우선순위 | 후보 | 유형 | 예상 노력 |
|---|---|---|---|
| 상 | Kaggle Datasets | 데이터셋 디렉터리 | 30–45분 |
| 상 | Hugging Face Datasets | 데이터셋 디렉터리 | 30–45분 |
| 상 | Zenodo | 데이터셋 리포지토리(DOI) | 20–30분 |
| 상 | Google Dataset Search (schema.org Dataset 마크업) | 데이터셋 인덱스 | 30–60분 (코드) |
| 상 | awesomedata/awesome-public-datasets | GitHub awesome-list | 20–40분 |
| 상 | llms.txt Directory (llmstxt.site) | llms.txt 디렉터리 | 5분 |
| 상 | generaltranslation/llmstxt-site | GitHub llms.txt 리스트 | 10–15분 |
| 중 | data.world | 데이터셋 디렉터리 | 20–30분 |
| 중 | Open Sustainable Technology | GitHub awesome-list (조건부) | 20–30분 |
| 중 | Appropedia | 태양광/지속가능성 위키 | 30–60분 |
| 중 | SaaSHub | 소프트웨어 디렉터리 (경계선) | 10–15분 |
| 중 | Product Hunt | 런칭 플랫폼 (피처링 리스크) | 60–120분 + 당일 대응 |
| 중 | Hacker News Show HN | 커뮤니티 런칭 (리스트는 오프토픽) | 30분 + 당일 대응 |
| 중 | SurvivalBlog 링크 롤 / USL 오프그리드 디렉터리 | 프레핑 리소스 페이지 | 15–30분 (연락처 미확인) |
| 하/제외 | AlternativeTo, awesome-solar-forecasting, awesome-battery-data, awesome-survival, awesome-smartgrid, awesome-decarbonization, whatUseek | 아래 사유 참조 | — |

---

## 1. GitHub awesome-list

### 1-1. awesomedata/awesome-public-datasets — 우선순위 상

- URL: https://github.com/awesomedata/awesome-public-datasets
- 유형: 주제별 고품질 공개 데이터셋 리스트. 포크 12,006 (검색 결과 확인), 스타 수 미확인(검색 결과에서 잘림). 대부분 무료 데이터셋, 일부 유료 포함.
- 등재 조건: README를 직접 수정하면 안 됨. repo가 `apd-core`로 자동 생성되며, 기여는 apd-core의 CONTRIBUTING 경로(메타데이터 YAML 추가)로 해야 함. 카테고리(예: Energy 관련 섹션 존재 여부는 미확인 — 제출 전 확인 필요)에 맞는 공개 데이터셋이어야 함.
- 제출 방식: apd-core에 PR (메타데이터 파일 추가). 상업 사이트 자체가 아니라 **데이터셋**으로 등재하는 형태라 CC BY 4.0 공개 데이터와 잘 맞음. 링크는 데이터셋 랜딩 페이지(whperdollar 데이터 페이지 또는 products.json)로 거는 것이 자연스러움.
- 예상 노력: 20–40분 (CONTRIBUTING 확인 + YAML 작성 + PR).
- 리스크/주의: 승인 기준이 "HQ(high quality)"라 설명·출처·라이선스 명시가 중요. 가격 데이터는 시점성이 있어 "weekly updated" 같은 갱신 주기를 명시하면 유리. 거절돼도 비용 없음.
- 출처: https://github.com/awesomedata/awesome-public-datasets , 기여 안내 원문은 README 내 apd-core CONTRIBUTING 링크 (검색 결과에서 확인).

### 1-2. OpenEnergyPlatform/awesome-sustainable-technology (Open Sustainable Technology) — 우선순위 중 (조건부)

- URL: https://github.com/OpenEnergyPlatform/awesome-sustainable-technology
- 유형: 기후·지속가능 에너지 오픈소스 프로젝트 디렉터리. 약 2.6k 스타, 2,621개 항목 (awesomelist.link 기준, 2026-12-01 푸시).
- 등재 조건: **오픈소스 프로젝트 전용에 가깝다.** 기여 가이드 기준: 프로젝트 대부분이 오픈소스 라이선스로 공개, 활발히 사용/개발 중, 개발자 외 사용자 존재 증빙, 재사용 가능한 문서화, Git 링크 사용 권장. 상업 사이트 단독 등재는 기준 미달 가능성이 높음.
- 제출 방식: 포크 → `- [이름](URL) - 설명` 형식 추가 → PR. 또는 이슈로 제안, Discord 문의도 가능.
- 예상 노력: 20–30분. 단, WhPerDollar 데이터/사이트 코드를 공개 repo로 만들 경우에만 의미 있음 (데이터 CC BY + 코드 오픈소스면 "open data" 각도로 가능).
- 리스크/주의: 코드 비공개 상태로 PR하면 거절 확률 높음. 공개 repo를 만들 계획이 있을 때만 시도.
- 출처: https://opensustain.tech/contributing/ , https://www.awesomelist.link/lists/open-sustainable-technology/

### 1-3. awelist/awesome-open-data — 우선순위 중하

- URL: https://github.com/awelist/awesome-open-data
- 유형: 오픈 데이터 리소스·도구·플랫폼 큐레이션 리스트. 2026-12-14 게시로 보이는 신규 리스트, 스타 수 미확인.
- 등재 조건: CONTRIBUTING.md의 포맷·범위·카테고리 규칙 준수, 안 맞으면 PR 닫힘. Environment & Climate Data 카테고리 존재.
- 제출 방식: PR.
- 예상 노력: 15분.
- 리스크/주의: 신규·소규모 리스트라 트래픽 기대 낮음. 비용이 낮아 곁다리로만.
- 출처: https://github.com/awelist/awesome-open-data

### 1-4. okhosting/awesome-open-data — 우선순위 하

- URL: https://github.com/okhosting/awesome-open-data
- 유형: ML용 무료/오픈 데이터셋 리스트. 스타 29, 포크 151.
- 등재 조건: 미확인 (기여 규칙 별도 확인 필요). awesome-public-datasets에서 가져온 항목이 많음.
- 예상 노력: 15분.
- 리스크/주의: 규모 작음. 1-1이 되면 여기는 중복 성격.
- 출처: https://github.com/okhosting/awesome-open-data

### 1-5. generaltranslation/llmstxt-site — 우선순위 상

- URL: 미확인 (검색 결과 본문에 `github.com/generaltranslation/llmstxt-site`로 언급됨; 정확한 URL은 제출 전 확인)
- 유형: llms.txt를 공개한 사이트들의 GitHub 리스트/디렉터리.
- 등재 조건: 사이트 루트에 공개 llms.txt 존재 (WhPerDollar 충족).
- 제출 방식: 포크 → `data.json`에 항목 추가 → PR ("Add [이름] llms.txt entry").
- 예상 노력: 10–15분.
- 리스크/주의: 리뷰에 며칠 걸릴 수 있음. AI 에이전트/GEO 관점에서 성격이 정확히 맞음.
- 출처: https://www.digitalmiddleground.com/post/adding-llms-txt-to-directory , https://thebaileyperspective.com/tools/llms-txt-generator/

### 제외/부적합 awesome-list

- **samuel-koob/awesome-solar-forecasting** (https://github.com/samuel-koob/awesome-solar-forecasting): 태양광 예측 연구 논문·데이터셋 리스트. 소비자 파워스테이션 가격 데이터와 무관. 제외.
- **pauljgasper/awesome-battery-data**: 전기화학 배터리 셀 데이터·모델링 코드 리스트 (7,581개 셀 데이터 등 연구용). 소비자 제품 스펙/가격 데이터는 범위 밖. 제외. (검색 결과 URL 표기가 깨져 있어 정확한 URL 미확인으로 둠)
- **alx-xlx/awesome-survival / galileotech/awesome-survival** (https://github.com/galileotech/awesome-survival): 생존 서적·가이드 리스트이나 마그넷 링크(토렌트) 중심. 브랜드/법적 리스크로 제외.
- **PVKonovalov/awesome-smartgrid** (https://github.com/PVKonovalov/awesome-smartgrid): 스마트그리드 프레임워크·라이브러리 리스트, 스타 28. 범위 밖. 제외.
- **co3org/awesome-decarbonization**: 탈탄소 오픈소스 소프트웨어·데이터셋 리스트. 오픈소스 전제 + 에너지 시스템 모델링 중심이라 소비자 비교 데이터와 거리 있음. 하/제외.
- **awesome-solar / awesome-battery**라는 이름의 소비자용 리스트는 검색에서 확인되지 않음 (Solar2D 게임 엔진 리스트 등 동명이인만 존재). 즉 "awesome-solar에 PR" 같은 경로는 실재하지 않을 가능성이 높음 — 미확인으로 표시하되 기대하지 말 것.

---

## 2. 파워스테이션/태양광/프레핑 리소스 페이지·디렉터리

이 유형은 대부분 "등재 신청 폼"이 없고, 운영자에게 링크 추가를 제안하는 에디토리얼 아웃리치다. 확률은 낮지만 타깃 독자(프레퍼, 오프그리드, 백업 전원 구매자)와 정확히 겹친다.

### 2-1. SurvivalBlog — JWR's Roll of Essential Links and Resources — 우선순위 중

- URL: https://survivalblog.com/links/
- 유형: 프레핑 분야 대형 블로그의 링크 롤. Alternative Energy/Photovoltaics, Generators 등 카테고리 존재.
- 등재 조건: 명시된 제출 규칙 미확인. 제3자 링크는 편의 제공이며 보증 아님이라는 면책 문구 있음. 연락 방법은 사이트 내 연락 페이지 확인 필요 (미확인).
- 예상 노력: 15–30분 (연락처 확인 + 제안 메일 작성).
- 리스크/주의: 상업 링크(제휴 수익 사이트)는 광고로 간주돼 거절될 수 있음. "CC BY 공개 데이터, $/Wh 비교"라는 공공재 각도로 제안할 것. 답장 없을 가능성 높음.
- 출처: https://survivalblog.com/links/

### 2-2. The Ultimate Survival Library (uslweb.com) 오프그리드 토픽 디렉터리 — 우선순위 중하

- URL: https://www.uslweb.com/topics/offgrid
- 유형: 생존/오프그리드 관련 사이트들을 카테고리별로 모은 디렉터리성 페이지. 파워스테이션 브랜드·비교 사이트도 등재돼 있음 (예: Backup Power Hub 등).
- 등재 조건/연락 방법: 미확인 (제출 폼 존재 여부 확인 필요).
- 예상 노력: 15분 (확인 + 제안).
- 리스크/주의: 사이트 규모·트래픽 미확인. 스팸 디렉터리인지 판단 불가 — 등재 전 사이트 품질 육안 확인 권장.
- 출처: https://www.uslweb.com/topics/offgrid

### 2-3. Appropedia (지속가능성 위키) — 우선순위 중

- URL: https://www.appropedia.org/Help:Basic_guide_to_editing_on_Appropedia (편집 가이드)
- 유형: 적정기술·지속가능성 위키, 약 22,929개 문서. 누구나 편집 가능(open edit), 계정 생성 권장(필수 아님).
- 등재 조건: 광고성 링크가 아니라 **문서 기여** 형태여야 함. 예: 휴대용 파워스테이션/태양광 발전기 관련 문서에 $/Wh 비교 방법론과 데이터 출처로 인용 추가, 또는 데이터셋 소개 문서 작성. 콘텐츠 라이선스는 CC-BY-SA 계열.
- 예상 노력: 30–60분 (계정 + 문서 작성/편집).
- 리스크/주의: 자기 홍보로 보이면 되돌려질 수 있음. 방법론·데이터 공개를 앞세우고 링크는 출처 표기로 넣을 것.
- 출처: https://www.appropedia.org/Open_edit , https://www.Appropedia.org/Appropedia:Tutorial

### 2-4. DIY Solar Power Forum (Will Prowse) — 우선순위 하 (등재처 아님)

- 유형: DIY 태양광 커뮤니티 포럼. 공식 리소스 등재 절차는 검색에서 확인되지 않음 (미확인).
- 판단: 디렉터리 등재가 아니라 커뮤니티 참여(질문에 데이터로 답하기) 영역이라 이 문서 범위 밖. 자기 사이트 링크 도배는 스팸으로 제재될 수 있음.
- 출처: https://ecodessa.com/will-prowse-diy-solar-generator/ (포럼 성격 설명)

### 2-5. 동종 비교 사이트 (PowerStationTips, Outlet Powered, Watt48 등) — 등재 대상 아님

- 검색에서 확인된 동종 사이트들: https://powerstationtips.com/about/ , https://outletpowered.com/press/ , https://www.watt48.com/about
- 판단: 경쟁/동종 사이트라 등재 신청 대상이 아님. 단, Outlet Powered처럼 "기자·연구자용 데이터 페이지"를 운영하는 곳은 데이터 인용·교환 제안의 상대가 될 수 있으나, 이는 디렉터리 등재가 아닌 별도 아웃리치로 분류.

---

## 3. 데이터셋 디렉터리

WhPerDollar 데이터(products.json, CC BY 4.0)를 그대로 올릴 수 있는 곳들. 등재 = 데이터셋 페이지 생성이라 승인 심사가 거의 없고, 각 페이지에서 whperdollar.com으로 링크백을 걸 수 있다. **가장 확실한 채널.**

### 3-1. Kaggle Datasets — 우선순위 상

- URL: https://www.kaggle.com/datasets (검색 결과 본문에서 확인)
- 유형: 데이터셋 호스팅/디렉터리. 무료.
- 등재 조건: Kaggle 계정 필요. 웹 UI(Datasets → New Dataset) 또는 CLI로 업로드, 제목·설명·라이선스·공개 여부 설정. 라이선스 선택지에 `CC-BY-4.0` 포함 확인됨. CSV/JSON 등 파일 업로드, GitHub repo나 원격 URL에서 가져오는 방식도 가능(미확인 세부).
- 예상 노력: 30–45분 (CSV 변환 + 설명문 + 컬럼 설명). 이후 주간 갱신은 새 버전 업로드로 자동화 가능.
- 리스크/주의: 가격 데이터는 시점 명시 필수 ("prices as of YYYY-MM-DD, updated weekly"). 설명문에 출처로 whperdollar.com 링크와 CC BY 표기. Kaggle 이용자층은 데이터 분석가라 직접 구매 전환보다 인용·백링크 가치가 큼.
- 출처: https://xiaoqianran.github.io/kaggle-docs/cli/datasets_metadata.html (라이선스 목록에 CC-BY-4.0 확인)

### 3-2. Hugging Face Datasets — 우선순위 상

- URL: https://huggingface.co/docs/datasets/en/create_dataset.md (공식 문서)
- 유형: 데이터셋 호스팅 (Hub). 무료.
- 등재 조건: HF 계정 필요. 데이터셋 repo 생성 후 CSV/JSON/Parquet 파일 + README.md(데이터셋 카드, YAML 프론트매터에 `license: cc-by-4.0` 등) 업로드. 웹 UI 드래그앤드롭 또는 CLI.
- 예상 노력: 30–45분 (카드 작성 포함).
- 리스크/주의: ML 데이터셋 중심 플랫폼이라 소비자 제품 데이터는 이례적이지만 금지 사항은 확인되지 않음. 카드에 수집 방법·갱신 주기·한계를 성실히 적을 것. Park의 기존 HF 계정(@jisng-prk) 사용 가능 여부 확인 필요.
- 출처: https://huggingface.co/docs/datasets/en/create_dataset.md , https://huggingface.co/docs/datasets/v2.5.1/share

### 3-3. Zenodo — 우선순위 상

- URL: https://zenodo.org (검색 결과 본문에서 확인)
- 유형: CERN 운영 무료 연구 리포지토리. 업로드마다 DOI 발급.
- 등재 조건: 계정(이메일/GitHub/ORCID) 후 New Upload, 파일 + 메타데이터 입력, 라이선스 선택(CC BY 권장). 심사 큐 없이 즉시 공개.
- 예상 노력: 20–30분.
- 리스크/주의: **한 번 공개하면 파일 삭제/교체 불가** (새 버전만 추가 가능, 버전별 DOI + 전체 DOI 구조). 그래서 "주간 갱신 데이터"의 본진으로는 부적합하고, 분기/연 단위 스냅샷 아카이브 + DOI 인용용으로 적합. Google Dataset Search에 자동 인덱싱된다는 안내 있음.
- 출처: https://zenodo.org/records/17287918/files/PUBL_Cheatsheet15-Publishing-Zenodo-PDFA_20251007_pub.pdf , https://scispace.com/publishers/zenodo-h2k86lde6fnm

### 3-4. Google Dataset Search (schema.org Dataset 마크업) — 우선순위 상

- URL: https://developers.google.com/search/docs/appearance/structured-data/dataset
- 유형: 데이터셋 검색 인덱스. 제출이 아니라 **사이트에 구조화 데이터(JSON-LD Dataset)를 넣으면 크롤링으로 인덱싱**되는 방식. 무료.
- 등재 조건: 데이터셋 랜딩 페이지에 `name`, `description`(50–5,000자) 필수, `license`, `distribution.contentUrl`(products.json 직접 링크), `creator` 등 권장. 페이지가 크롤링 가능해야 하고, 사이트맵 제출 권장. 인덱싱 보장 없음.
- 예상 노력: 30–60분 (마크업 추가 + Rich Results Test 검증). 기존 JSON-LD 109블록 체계에 Dataset 타입 1개 추가하는 수준.
- 리스크/주의: 반영까지 며칠–수 주. Zenodo/Kaggle/HF에 올리면 그쪽 페이지도 함께 인덱싱될 수 있음.
- 출처: https://developers.google.com/search/docs/appearance/structured-data/dataset

### 3-5. data.world — 우선순위 중

- URL: https://docs.data.world/en/214274-common-license-types-for-datasets.html (라이선스 문서)
- 유형: 데이터셋 호스팅/커뮤니티. 라이선스 메뉴에 CC-BY(4.0) 존재 확인.
- 등재 조건: 계정 후 데이터셋 생성, 라이선스 지정. 무료 플랜의 공개 데이터셋 제한(개수/용량)은 미확인 — 가입 전 확인 필요.
- 예상 노력: 20–30분.
- 리스크/주의: 플랫폼 활력이 Kaggle/HF보다 낮다는 평가가 일반적이나 본 조사에서 수치 확인은 못 함 (미확인). Kaggle/HF 이후 여력이 있을 때.
- 출처: https://docs.data.world/en/214274-common-license-types-for-datasets.html , https://docs.data.world/en/99144-licensing-and-data-you-own.html

---

## 4. 기타 무료 등재처

### 4-1. llms.txt Directory (llmstxt.site) — 우선순위 상

- URL: 제출 페이지 https://llmstxt.site/submit (검색 결과 본문에서 확인)
- 유형: llms.txt를 공개한 사이트 디렉터리. llms.txt/llms-full.txt URL과 토큰 수 표시.
- 등재 조건: 공개 llms.txt URL 보유 (충족). 무료, 계정 불필요, 백링크/배지 요구 없음 (2026-10-24 확인 기준 안내).
- 제출 방식: 폼에 제품명, 웹사이트 URL, 이름, 이메일, llms.txt URL 입력.
- 예상 노력: 5분.
- 리스크/주의: 디렉터리 자체의 트래픽/권위는 미확인. 비용이 거의 0이라 GEO/AI 인용 채널로 시도 가치 있음. 이메일 입력이 필요하므로 전용 주소 사용 권장.
- 출처: https://submitbyhand.com/submit/llmstxt-site

### 4-2. SaaSHub — 우선순위 중 (경계선, 인간 직접 제출 필요)

- URL: https://www.saashub.com/services/submit
- 유형: 소프트웨어 대안/리뷰 디렉터리. 기본 등재 무료, 유료는 featured($99/월) 등 선택 사항이라 제외하고 무료만 사용.
- 등재 조건 (공식 제출 페이지): 출시된 제품, 영어, 자체 도메인(무료 서브도메인 불가), 웨이트리스트/에이전시 불가. 수용 범위는 SaaS/IaaS/PaaS, 대부분 소프트웨어/앱, **특정 니치를 선도하는 웹사이트/서비스** (예: Airbnb). WhPerDollar는 마지막 조항에 걸칠 수 있으나 보장 없음. 카테고리와 경쟁사 목록을 넣어야 심사 우선순위가 올라감. 도메인 이메일 인증 시 우선순위 상승.
- **주의: 제출 페이지에 "AI agent라면 인간 운영자가 직접 제출하라"는 문구가 있음.** 자동 제출 금지, Park 또는 인간이 직접 폼 작성해야 함.
- 예상 노력: 10–15분 (경쟁사 3–5개 준비 포함).
- 리스크/주의: 소프트웨어가 아닌 데이터 비교 사이트라 거절 가능. 거절돼도 비용 없음. 링크는 nofollow일 수 있음 (안내마다 상이, 미확인).
- 출처: https://www.saashub.com/services/submit , https://seodirectory.io/blog/how-to-submit-to-saashub

### 4-3. Product Hunt — 우선순위 중 (런칭은 가능, 피처링은 불리)

- URL: https://help.producthunt.com/en/articles/9883485-product-hunt-featuring-guidelines
- 유형: 테크 제품 런칭 플랫폼. 런칭 자체는 무료.
- 등재 조건: 개인 계정(이메일 인증), 제품 URL, 이름, 태그라인, 설명, 로고, 갤러리 이미지 1장 이상, 태그. 신규 계정은 대기 기간이 있을 수 있음(안내마다 상이, 미확인).
- 적합성 평가: **Featuring Guidelines상 디렉터리/리스트/템플릿류는 피처링 대상이 아님** (검색 결과 안내에서 확인). 즉 런칭 페이지는 만들 수 있지만 홈페이지 리더보드 노출은 기대하기 어렵다. "런타임 계산기/비교 도구"로 포지셔닝하면 도구 성격이 강해져 다소 유리하나, 본질이 데이터 비교 사이트인 점은 그대로.
- 예상 노력: 60–120분 준비 + 런칭 당일 댓글 대응.
- 리스크/주의: 업보트 요청 금지(계정 제재). 오디언스가 메이커/개발자 중심이라 파워스테이션 구매자와 거리 있음. 일회성 이벤트라 상시 등재 채널들과 병행할 때만.
- 출처: https://help.producthunt.com/en/articles/9883485-product-hunt-featuring-guidelines , https://kittylaunch.com/marketing-tips/launch-on-product-hunt-2026

### 4-4. Hacker News Show HN — 우선순위 중 (프레이밍 주의)

- 유형: 커뮤니티 런칭. 무료.
- 등재 조건: 본인이 만든, 지금 써볼 수 있는 것. **리스트/읽을거리는 Show HN 오프토픽** (일반 제출로 돌려야 함). 업보트 solicitation 금지, 본인이 스레드에 남아 답변해야 함, 생성형 텍스트로 쓴 글 금지 안내 있음.
- 적합성 평가: "파워스테이션 랭킹 리스트"로 내면 오프토픽. "사용가능Wh 기준 $/Wh 계산 + 용도별 런타임 시뮬레이터 + CC BY 데이터 공개"라는 **도구/데이터 공개** 프레이밍이면 성립 가능. HN 오디언스는 오픈 데이터 각도에 반응할 수 있음.
- 예상 노력: 30분 준비 + 당일 수 시간 대응.
- 리스크/주의: 제휴 링크가 보이면 홍보로 간주될 수 있음. 데이터 방법론 질문에 답할 준비 필요.
- 출처: https://dev.to/tombakerbuilds/show-hn-how-to-post-on-hacker-news-without-getting-buried-2026-guide-3l7b , https://mentio.dev/blog/show-hn/

### 4-5. AlternativeTo — 제외 (명시적 거절 대상)

- URL: https://alternativeto.net/faq/
- 유형: 소프트웨어 대안 디렉터리. 무료 제출 가능하나 심사 백로그가 수개월, 유료 우선심사 존재(제외 대상).
- 제외 사유: 공식 FAQ의 거절 목록에 **"review and comparison sites" (리뷰·비교 사이트)가 명시**돼 있고, 단순 계산기류 온라인 도구도 거절 대상. WhPerDollar는 정확히 이 범주라 제출해도 거절 확률이 매우 높음.
- 출처: https://alternativeto.net/faq/

### 4-6. whatUseek Directory 등 구형 웹 디렉터리 — 제외 (스팸성)

- URL: https://dir.whatuseek.com/Business/Industries/Energy/Renewable/Hydro
- 판단: 수십 년 된 범용 링크 디렉터리로, 현대 검색/GEO 관점에서 가치 없음. 이런 류의 "무료 사이트 제출" 디렉터리는 스팸 신호만 될 수 있어 일괄 제외 권장.

---

## 추천 실행 순서 (제출 시)

1. **데이터셋 3종 + 인덱스**: Kaggle → Hugging Face → Google Dataset Search 마크업 → (분기 스냅샷용) Zenodo. 각 페이지 설명에 whperdollar.com 링크 + CC BY 4.0 + 갱신 주기 + 가격 시점 명시. 데이터 파일은 products.json을 CSV로도 변환해 함께 제공하면 재사용성이 올라감.
2. **llms.txt 디렉터리 2종**: llmstxt.site 폼(5분) + llmstxt-site PR.
3. **awesome-public-datasets PR** (apd-core 경로 확인 후).
4. 여력 있으면: data.world, Appropedia 문서 기여, SurvivalBlog/USL 링크 제안 메일.
5. 이벤트성: Show HN(도구 프레이밍) 또는 Product Hunt 중 하나만, 데이터셋 등재가 끝난 뒤 "오픈 데이터 공개" 스토리로 묶어서.
6. 하지 말 것: AlternativeTo, 구형 웹 디렉터리, 마그넷 링크 리스트, 유료 우선심사/featured.

## 미확인 항목 모음

- awesome-public-datasets 스타 수, Energy 카테고리 존재 여부, apd-core 기여 세부 규칙.
- generaltranslation/llmstxt-site 정확한 repo URL.
- data.world 무료 플랜 제한.
- SurvivalBlog/USL 링크 제안 연락처와 수용 기준.
- SaaSHub 링크 rel 속성(nofollow 여부), Product Hunt 신규 계정 대기 기간.
- awesome-solar/awesome-battery 소비자용 리스트 존재 여부 (검색에서 미발견).
