# 참조 — ETL오케스트레이션

> 이 파일은 `facts/ETL오케스트레이션.json`(사실표)에서 자동으로 만든다. 직접 고치지 않는다 — 고칠 것은 원장(비공개)과 사실표다. 설계: `docs/근거원장_설계.md`.

사실표 갱신: 2026-12-02 · 출처 116개 · 현재 주장 476건 · 이력(대체됨) 10건 · 충돌 2건

**읽는 법.** 칸 = 선택지 × 평가 축의 보는 항목(`rubric/평가축.md`). 요약의 [c-…]는 주장 id이고, 주장 · 원문 인용 · 출처는 사실표에서 찾는다. 판정(상 · 중 · 하)은 없다 — ③④⑤가 이 칸으로 판정한다. 「판정 상한」은 칸의 가장 좋은 근거 등급으로 코드가 계산한 값이다(`rubric/평가축.md` 「근거 등급과 판정의 상한」). 〔미정〕 칸은 공개 자료에서 근거를 찾지 못한 칸이다.

## 선택지 요약

| 선택지 | 채운 칸 | 〔미정〕 칸 | 충돌 | 출처 수 | 최근 변경 |
|---|---|---|---|---|---|
| AWS Glue | 27 / 32 | 5 | 0 | 32 | 2026-12-02 |
| Amazon MWAA | 21 / 32 | 11 | 1 | 17 | 2026-12-02 |
| AWS Step Functions | 20 / 32 | 12 | 0 | 10 | 2026-12-02 |
| Apache Airflow 직접 운영 | 24 / 32 | 8 | 0 | 19 | 2026-12-02 |
| dbt | 25 / 32 | 7 | 0 | 12 | 2026-12-02 |
| Cloud Composer | 21 / 32 | 11 | 0 | 12 | 2026-12-02 |
| Apache Hop | 11 / 32 | 21 | 0 | 10 | 2026-12-02 |
| Pentaho Data Integration | 7 / 32 | 25 | 0 | 6 | 2026-12-02 |

---

## AWS Glue

관리형 ETL — Glue 작업 · 워크플로 · Data Catalog 포함. 상태: GA — 최신 런타임 Glue 6.1이 2026-11-29 GA(근거 2, 6.0은 2026-08-21 GA). 구버전 0.9 / 1.0 / 2.0은 2026-04-01 EOL, Python shell 3.6은 2026-06-01 EOL(근거 3). 2026-11-12부터 Spark 작업 버전을 「Auto」로 두면 검증 · 동의를 거쳐 최신 런타임으로 자동 업그레이드(근거 3).

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | 신원 전파(TIP)는 추가 비용이 없고 [c-gm-097], Glue Schema Registry는 무료 서버리스 기능이다 [c-gm-116]. | [AWS simplifies trusted identity propagation (TIP) and extends it to IAM federation across analytics and storage](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-simplifies-tip-iam-analytics-and-storage/) (A) | 2 · 2026-11-29 | 상 · 중 · 하 |
| 비용 | 인프라 사용료 | Spark ETL은 DPU-시간당 $0.44, Flex 실행은 $0.29이고 Glue 6.0 이상은 초 단위 과금에 최소 1분이다 [c-gm-001][c-gm-002][c-gm-003]. Glue 6.0이 가격을 30% 내렸고 Graviton 워커는 그 위에 x86보다 10% 더 낮다 [c-gm-016][c-gm-009][c-gm-010]. Data Catalog는 객체 100만 개 · 접근 100만 건까지 무료이고, FGAC를 켜면 워커가 더 필요하다 [c-gm-004][c-gm-052]. (주장 13건 중 요약 인용 8건) | [AWS Glue 요금](https://aws.amazon.com/glue/pricing/) (A) | 5 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 운영 인력 규모를 다룬 공개 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 전환 비용을 다룬 공개 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | 워크플로는 일정 · 수동 · EventBridge 이벤트로 시작하고, 작업 · 크롤러 완료를 조건으로 의존 체인을 만든다 [c-gm-043][c-gm-045]. SaaS · REST API용 네이티브 커넥터 100종이 추가됐고, Data Catalog가 Snowflake Horizon Catalog · Databricks Unity Catalog와 연동한다 [c-gm-107][c-gm-088]. Glue 6.0에는 Spark Declarative Pipelines가 들어왔다 [c-gm-020]. (주장 14건 중 요약 인용 5건) | [Overview of workflows in AWS Glue](https://docs.aws.amazon.com/glue/latest/dg/workflows_overview.html) (A) | 11 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | Glue 6.0에 1초 미만 지연의 Real-Time Mode 스트리밍이 들어왔다 [c-gm-019]. 동시 실행 한도를 넘어 실패한 워크플로 실행은 재시도하지 않는다 [c-gm-047]. | [Overview of workflows in AWS Glue](https://docs.aws.amazon.com/glue/latest/dg/workflows_overview.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 이관 요구 | 자동 업그레이드 대상은 Glue 2.0 이상 Spark ETL 작업이고, 코드 수정이 필요한 작업은 현재 버전에 머물며 수정안이 담긴 분석을 받는다 [c-gm-042][c-gm-039]. 이관 대상 버전으로 Glue 6.1 가이드를 안내하고, 생성형 AI 기반 Spark 업그레이드 에이전트를 쓴다 [c-gm-037][c-gm-028]. 사례(참고)로 Intuit은 Hive Metastore에서 Data Catalog로 양방향 동기화를 두고 단계적으로 옮겼다 [c-gm-105]. (주장 6건 중 요약 인용 5건) | [AWS Glue version support policy](https://docs.aws.amazon.com/glue/latest/dg/glue-version-support-policy.html) (A) | 6 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 관리할 구성요소 | 워크플로당 작업 · 크롤러 · 트리거를 100개 이하로 두라고 권고한다 [c-gm-046]. dbt-glue를 쓰면 모델마다 Spark SQL을 Glue 대화형 세션에 제출한다 [c-gm-100]. | [Overview of workflows in AWS Glue](https://docs.aws.amazon.com/glue/latest/dg/workflows_overview.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 방식 | Glue 6.1부터 작업은 기본으로 Graviton 워커와 최적화된 오토스케일링에서 돈다 [c-gm-014][c-gm-023]. 콘솔이 워크플로를 그래프로 보여 주고 실행 상태를 기록한다 [c-gm-049]. | [Overview of workflows in AWS Glue](https://docs.aws.amazon.com/glue/latest/dg/workflows_overview.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | CloudTrail 로그를 여러 리전 · 여러 계정에서 모아 받는다 [c-gm-073]. | [Logging AWS Glue API calls with AWS CloudTrail](https://docs.aws.amazon.com/glue/latest/dg/monitor-cloudtrail.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | EOS 버전에는 보안 패치가 없고, EOL 버전은 새 실행을 시작할 수 없으며 돌던 실행도 중지된다 [c-gm-031][c-gm-032]. 버전을 Auto로 두면 호환성 평가와 출력 대조를 거쳐 최신 런타임(Glue 6.1은 Spark 4.1.3 · Python 3.14)으로 자동 업그레이드하고, 실패하면 이전 버전으로 되돌린다 [c-gm-038][c-gm-022][c-gm-041]. 이전에는 직전 버전 런타임이 최신으로 기록돼 있었다. (주장 6건 중 요약 인용 5건) | [AWS Glue version support policy](https://docs.aws.amazon.com/glue/latest/dg/glue-version-support-policy.html) (A) | 5 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 새 기술 | S3 Tables 적재는 커넥터가 아니라 ETL 작업 스크립트가 맡는다 [c-gm-102]. | [Analyze Anthropic usage, spend, and access with AWS Glue, Amazon S3 Tables, and AWS Quick](https://aws.amazon.com/blogs/big-data/analyze-anthropic-usage-spend-and-access-with-aws-glue-amazon-s3-tables-and-aws-quick/) (A) | 1 · 2026-11-16 | 상 · 중 · 하 |
| 동향 적합성 | 성숙도 | Glue 6.1이 GA됐고 상용 · GovCloud(US) · 중국 리전 전체에서 제공된다 [c-gm-021][c-gm-029]. Glue 0.9 · 1.0 · 2.0은 2026-04-01에 EOL이 됐다 [c-gm-033][c-gm-034][c-gm-035]. 이전에는 직전 버전의 GA가 최신 상태로 기록돼 있었다. (주장 11건 중 요약 인용 5건) | [AWS Glue now offers AWS Graviton-based workers](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-graviton-processors-lower-costs/) (A) | 7 · 2026-11-29 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | 관련 MCP 서버가 AWS Labs GitHub 저장소에 오픈소스로 공개돼 있다 [c-gm-069]. | [Accelerating development with the AWS Data Processing MCP Server and Agent](https://aws.amazon.com/blogs/big-data/accelerating-development-with-the-aws-data-processing-mcp-server-and-agent) (A) | 1 · 2025-07-22 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | Glue 6.0이 Apache Iceberg v3를 완전 지원하고 Hudi · Delta Lake도 지원한다 [c-gm-017]. Hudi 테이블을 Iceberg로 제자리 이관하는 경로가 있고, 외부(Workday)가 Data Catalog Iceberg REST 엔드포인트로 AWS Iceberg 테이블을 직접 조회한다 [c-gm-104][c-gm-110]. Glue Data Quality 엔진은 EMR Spark에서도 추가 비용 없이 쓴다 [c-gm-117]. (주장 5건 중 요약 인용 4건) | [Connecting to the Data Catalog using AWS Glue Iceberg REST endpoint](https://docs.aws.amazon.com/glue/latest/dg/connect-glu-iceberg-rest.html) (A) | 5 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 방향 | 주요 구성요소의 커뮤니티 LTS가 끝나면 그 Glue 버전의 지원도 끝낸다 [c-gm-030]. | [AWS Glue version support policy](https://docs.aws.amazon.com/glue/latest/dg/glue-version-support-policy.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 계정 · OU 배치 | 교차 계정 테이블은 리소스 링크로 공유된 경우에만 조회한다 [c-gm-053]. | [Considerations and limitations (Glue with Lake Formation)](https://docs.aws.amazon.com/glue/latest/dg/security-lf-enable-considerations.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | S3 → S3 작업은 VPC 설정이 필요 없다 [c-gm-082]. VPC 안 작업은 지정 서브넷 ENI에 사설 IP만 붙고, S3 접근에는 VPC 엔드포인트가 필요하며, 작업 하나는 한 번에 VPC 하나에만 붙는다 [c-gm-083][c-gm-085][c-gm-086]. | [Setting up network access to data stores](https://docs.aws.amazon.com/glue/latest/dg/start-connecting.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | IAM Identity Center에 더해 외부 IdP 기반 IAM 페더레이션에도 신원 전파(TIP)를 지원한다 [c-gm-094]. OIDC 신원 토큰을 단기 Glue 범위 bearer 토큰으로 교환(RFC 8693)한다 [c-gm-080]. | [AWS simplifies trusted identity propagation (TIP) and extends it to IAM federation across analytics and storage](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-simplifies-tip-iam-analytics-and-storage/) (A) | 2 · 2026-11-29 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | 〔미정〕 — 가드레일 예외 필요 여부를 다룬 공개 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | 태깅 · 로깅 | Glue의 모든 API 작업이 CloudTrail에 기록되고, 역할이 아니라 요청마다 실제 사용자를 남긴다 [c-gm-070][c-gm-096]. ConnectionProperties 같은 민감 값은 기록하지 않고, FGAC 작업의 시스템 드라이버 로그는 접근이 제한된다 [c-gm-072][c-gm-056]. | [Considerations and limitations (Glue with Lake Formation)](https://docs.aws.amazon.com/glue/latest/dg/security-lf-enable-considerations.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 분류 | 〔미정〕 — 분류 · 민감정보 식별 근거를 넣지 못함(Detect PII 문서는 상한으로 제외) | — | 0 | 〔미정〕 |
| 데이터 정책 | 접근 | Lake Formation FGAC는 Spark 작업의 Hive · Iceberg 테이블에만 적용되고, RDD · 스트리밍 · 중첩 컬럼 통제는 미지원이다 [c-gm-050][c-gm-051][c-gm-054]. Lake Formation 테이블 쓰기는 IAM 권한을 쓴다 [c-gm-055]. 외부 테이블 조회와 OAuth 접근도 Lake Formation이 행 · 열 단위까지 통제한다 [c-gm-112][c-gm-081]. (주장 11건 중 요약 인용 6건) | [Considerations and limitations (Glue with Lake Formation)](https://docs.aws.amazon.com/glue/latest/dg/security-lf-enable-considerations.html) (A) | 6 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | VPC 자원과 인터넷에 모두 접근하려면 NAT 게이트웨이가 필요하다 [c-gm-084]. Glue Schema Registry는 AWS 유럽 소버린 클라우드(독일) 리전에서도 제공된다 [c-gm-115]. | [Setting up network access to data stores](https://docs.aws.amazon.com/glue/latest/dg/start-connecting.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | 테이블 최적화가 보존 설정을 넘은 스냅샷과 참조 없는 파일을 지운다 [c-gm-114]. | [AWS Glue Data Catalog now supports Apache Iceberg table optimization in the US West (N. California) Region](https://aws.amazon.com/about-aws/whats-new/2026/10/glue-data-catalog-optimizers-us-west-1/) (A) | 1 · 2026-10-30 | 상 · 중 · 하 |
| 데이터 정책 | 리니지 | Glue 6.1 작업은 테이블 쓰기마다 OpenLineage 리니지 이벤트를 Data Catalog로 자동 전송하고, 리니지는 기본으로 켜진다 [c-gm-024][c-gm-062]. OpenLineage 라이브러리는 Glue 5.0 이상에서 DataFrame만 지원하고 이벤트 하나는 300KB 한도다 [c-gm-060][c-gm-061]. 외부 카탈로그 리니지도 하나의 의존 그래프로 합친다 [c-gm-089]. (주장 7건 중 요약 인용 5건) | [Automate lineage capture from tools](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/datazone-data-lineage-automate-capture-from-tools.html) (A) | 5 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 데이터 제공 경로 | Data Catalog가 Apache Iceberg REST 사양 API 엔드포인트를 제공하고, S3와 S3 Tables의 Iceberg 테이블 모두에 접근한다 [c-gm-074][c-gm-076]. | [Connecting to the Data Catalog using AWS Glue Iceberg REST endpoint](https://docs.aws.amazon.com/glue/latest/dg/connect-glu-iceberg-rest.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 메타데이터 노출 | 리니지 · 작업 실행 메타데이터를 읽기 전용 Iceberg 시스템 테이블로 게시해 Athena 등으로 조회한다 [c-gm-025]. Data Catalog 검색 API는 업무 맥락을 포함한 의미 기준으로 결과를 돌려주고, 모델 · 벡터 인덱스 등의 메타데이터까지 수집한다 [c-gm-090][c-gm-091]. (주장 5건 중 요약 인용 3건) | [AWS Glue 6.1 delivers up to 40% lower costs with built-in lineage, system tables, and improved Iceberg materialized views](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-61-lower-costs-lineage-iceberg/) (A) | 4 · 2026-11-29 | 상 · 중 · 하 |
| AI 인프라 적합성 | 권한 전파 | Glue가 사용자 신원을 하위로 전달해 Lake Formation · S3 Access Grants가 그 사람 권한으로 요청마다 인가한다 [c-gm-095]. Iceberg REST 엔드포인트는 SigV4와 OAuth 2.0 bearer 토큰을 지원하고, AWS 자격 증명 없이 외부 파트너에게 연합 접근을 준다 [c-gm-077][c-gm-079]. (주장 5건 중 요약 인용 3건) | [Connecting to the Data Catalog using AWS Glue Iceberg REST endpoint](https://docs.aws.amazon.com/glue/latest/dg/connect-glu-iceberg-rest.html) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | MCP 서버의 쓰기 작업은 --allow-write 인자로 따로 켜야 한다 [c-gm-066]. | [Accelerating development with the AWS Data Processing MCP Server and Agent](https://aws.amazon.com/blogs/big-data/accelerating-development-with-the-aws-data-processing-mcp-server-and-agent) (A) | 1 · 2025-07-22 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | AWS Data Processing MCP Server가 Glue 작업 상태와 Data Catalog 메타데이터를 EMR · Athena와 함께 하나의 인터페이스로 에이전트에 노출한다 [c-gm-065]. | [Accelerating development with the AWS Data Processing MCP Server and Agent](https://aws.amazon.com/blogs/big-data/accelerating-development-with-the-aws-data-processing-mcp-server-and-agent) (A) | 1 · 2025-07-22 | 상 · 중 · 하 |

---

## Amazon MWAA

Amazon Managed Workflows for Apache Airflow. 상태: GA — 첫 버전 v1.10.12가 2020-11-24부터 제공, 현재 최신 지원 v3.3.1(MWAA 제공 2026-09-01)(근거 2. 페이지에 "GA"라는 단어가 직접 나오지는 않음).

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 인프라 사용료 | Provisioned 환경은 us-east-1에서 small 시간당 $0.49, large $0.99이고 추가 워커는 small $0.055, large $0.22다 [c-gm-119][c-gm-118][c-gm-121][c-gm-120]. 메타DB 저장은 GB-월당 $0.10이다 [c-gm-124]. MWAA Serverless는 large 기준 태스크 시간당 $0.080, 초 단위에 최소 1분이며 실행 동안 쓴 컴퓨트만 낸다 [c-gm-125][c-gm-126][c-gm-169]. (주장 12건 중 요약 인용 8건) | [Amazon MWAA Pricing](https://aws.amazon.com/managed-workflows-for-apache-airflow/pricing/) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 운영 인력 규모를 다룬 공개 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | 워크플로는 YAML이나 Python DAG로 정의하고 AWS 오퍼레이터 80개 이상을 지원한다 [c-gm-170]. Airflow 3.3.1은 Task · Asset State Store로 재시도를 거쳐도 태스크 상태를 유지하고, Provisioned 환경에서 DuckDB 오퍼레이터를 네이티브로 지원한다 [c-gm-173][c-gm-183]. Airflow 3부터 REST API 경로가 /api/v2로 바뀌었다 [c-gm-163]. (주장 5건 중 요약 인용 4건) | [Using the Apache Airflow REST API](https://docs.aws.amazon.com/mwaa/latest/userguide/access-mwaa-apache-airflow-rest-api.html) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | InvokeRestApi 기본 타임아웃은 10초이고 응답 페이로드는 6MB를 넘을 수 없다 [c-gm-160][c-gm-161]. 10 TPS를 넘으면 웹 세션 토큰 방식을 쓴다 [c-gm-162]. | [Using the Apache Airflow REST API](https://docs.aws.amazon.com/mwaa/latest/userguide/access-mwaa-apache-airflow-rest-api.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 이관 요구 | Airflow 3.3.1은 새 환경으로 만들거나 3.2 이상에서 업그레이드하고, v2.7.2부터 requirements 파일에 --constraint가 필요하다 [c-gm-176][c-gm-139]. 사례(참고)로 커스텀 오퍼레이터 격리 문제로 rehost가 refactor 이관으로 바뀐 경우가 있다 [c-gm-166]. 충돌 — 유경 확인 대기: 에이전트 스킬 블로그는 Provisioned 환경을 Airflow 3으로 제자리 업그레이드하는 경로를 적고, 버전 문서는 메이저 버전 업그레이드가 안 된다고 적는다. | [Apache Airflow versions on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/airflow-versions.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 관리할 구성요소 | 환경 크기는 Micro부터 2XL까지이고 Micro는 DAG 25개까지 권장한다 [c-gm-127]. 스케줄러는 기본 2개(2~5), 워커는 기본 10개(1~25)다 [c-gm-137][c-gm-138]. 사례(참고)로 무거운 태스크를 ECS Fargate 태스크로 격리한 구성이 있다 [c-gm-167]. | [Amazon MWAA Pricing](https://aws.amazon.com/managed-workflows-for-apache-airflow/pricing/) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 방식 | MWAA Serverless는 리소스를 자동으로 프로비저닝 · 확장한다 [c-gm-168]. | [Amazon MWAA Introduces Serverless Deployment Option for Apache Airflow Workflows](https://aws.amazon.com/about-aws/whats-new/2025/11/mwaa-serverless-deployment-apache-airflow-workflows/) (A) | 1 · 2025-11-17 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | 콘솔 환경 상세 페이지에 CloudWatch 지표 대시보드가 생겼고, AWS 관리형 템플릿으로 권장 알람을 한 번에 만든다 [c-gm-141][c-gm-142]. 이 내장 모니터링은 Provisioned 환경 대상이다 [c-gm-143]. | [Amazon MWAA adds built-in monitoring with Amazon CloudWatch](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-mwaa-cloudwatch-monitoring/) (A) | 1 · 2026-09-03 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | 버전을 최신으로 유지할 책임은 고객에게 있다 [c-gm-136]. 지원 종료 뒤 기존 환경은 계속 쓸 수 있지만 기술 지원은 없다 [c-gm-135]. | [Apache Airflow versions on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/airflow-versions.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | 첫 버전 v1.10.12가 2020-11-24부터 제공됐다 [c-gm-129]. Serverless는 출시 때 서울 포함 15개 리전에서 제공됐고, v2.4.3 · v2.5.1 · v2.6.3은 2025-12-30에 지원 종료됐다 [c-gm-172][c-gm-133]. 사례(참고)로 LaunchDarkly가 하루 14,000건 넘는 태스크를 운영한다 [c-gm-165]. (주장 5건 중 요약 인용 4건) | [Apache Airflow versions on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/airflow-versions.html) (A) | 4 · 2026-10-23 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | MWAA 최신 지원 버전은 Airflow 3.3.1이다 [c-gm-128]. | [Apache Airflow versions on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/airflow-versions.html) (A) | 1 · 2026-09-01 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | 〔미정〕 — 공개 포맷 · 이관 경로를 다룬 별도 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 방향 | Airflow 마이너 버전을 최소 3개 동시에 지원하고, 버전마다 최소 12개월 지원하며 종료는 최소 180일 전에 공지한다 [c-gm-130][c-gm-132][c-gm-131]. Java · Go Task SDK는 실험 기능이다 [c-gm-175]. | [Apache Airflow versions on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/airflow-versions.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 계정 · OU 배치 | Airflow 3.3.1부터 멀티팀 환경을 지원하고, 여러 계정이 함께 쓰는 공유 VPC를 지원한다 [c-gm-140][c-gm-145]. 다른 계정의 키는 ARN으로 지정한다 [c-gm-154]. | [Apache Airflow versions on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/airflow-versions.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | 프라이빗 서브넷 2개가 필요하고 보안 그룹은 최대 5개다 [c-gm-146][c-gm-147]. VPC 엔드포인트는 프라이빗 DNS를 켜야 하고, 웹서버 공개+사설 접근 모드는 v3.2.1 이상에서 쓴다 [c-gm-150][c-gm-151]. | [About networking on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/networking-about.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | MWAA Serverless는 외부 IdP IAM 페더레이션 기반 신원 전파를 지원한다 [c-gm-098]. Airflow REST API는 SigV4로 기존 AWS 자격 증명을 써서 호출한다 [c-gm-164]. | [AWS simplifies trusted identity propagation (TIP) and extends it to IAM federation across analytics and storage](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-simplifies-tip-iam-analytics-and-storage/) (A) | 2 · 2026-11-29 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | 보안 그룹 자기참조 규칙이 모든 트래픽을 허용해야 한다 [c-gm-148]. 키 별칭과 멀티리전 키는 지원하지 않는다 [c-gm-155]. | [About networking on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/networking-about.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 태깅 · 로깅 | 환경 태그가 워커 · 스케줄러 · 웹서버 컴퓨트로 전파된다 [c-gm-177]. 비용 할당에 쓰려면 Billing and Cost Management 콘솔에서 태그 키를 따로 활성화해야 한다 [c-gm-179]. | [Amazon MWAA now supports cost allocation tags](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-mwaa-cost-allocation-tags/) (A) | 1 · 2026-11-04 | 상 · 중 · 하 |
| 데이터 정책 | 분류 | 〔미정〕 — 분류 · 민감정보 식별 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 접근 | 고객 관리형 키는 선택 사항이고, 쓰면 MWAA가 키에 grant 4개를 붙여 로그 · 큐 · DB 등을 암호화한다 [c-gm-152][c-gm-156]. aws:SourceVpc · aws:SourceVpce 조건으로 InvokeRestApi 호출을 VPC 안으로 묶는다 [c-gm-159]. | [Using customer-managed keys for encryption](https://docs.aws.amazon.com/mwaa/latest/userguide/custom-keys-certs.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | 프라이빗 라우팅은 서브넷에 NAT · 인터넷 게이트웨이 경로가 없어야 한다 [c-gm-149]. 고객 관리형 키는 환경 · S3 버킷과 같은 리전에 있어야 한다 [c-gm-153]. | [About networking on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/networking-about.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | 〔미정〕 — 보존 · 삭제 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 리니지 | 〔미정〕 — 리니지 · 카탈로그 연결 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 데이터 제공 경로 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 메타데이터 노출 | 〔미정〕 — 메타데이터 · 스키마 노출 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 권한 전파 | airflow:InvokeRestApi 권한을 Admin · Op · User · Viewer · Public 역할 단위로 준다 [c-gm-158]. Serverless는 워크플로마다 격리 실행되고 IAM 권한도 따로다 [c-gm-171]. | [Using the Apache Airflow REST API](https://docs.aws.amazon.com/mwaa/latest/userguide/access-mwaa-apache-airflow-rest-api.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | v2.4.3 이상에서 Airflow REST API로 환경을 직접 다룬다 [c-gm-157]. 워크플로 작성 · 디버깅 · 테스트 · 환경 업그레이드용 AI 에이전트 스킬 4종을 Provisioned · Serverless 모두에서 쓴다 [c-gm-185][c-gm-186]. | [Using the Apache Airflow REST API](https://docs.aws.amazon.com/mwaa/latest/userguide/access-mwaa-apache-airflow-rest-api.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | MWAA 스킬은 공개 Agent Skills 표준을 따라 여러 코딩 어시스턴트에서 동작한다 [c-gm-182]. AWS 공식 MCP 저장소에는 MWAA · Airflow 전용 서버가 없다(2026-10-11 확인) [c-gm-180]. | [Upgrading and troubleshooting Amazon MWAA with AWS agent skills](https://aws.amazon.com/blogs/big-data/upgrading-and-troubleshooting-amazon-mwaa-with-aws-agent-skills/) (A) | 2 · 2026-11-16 | 상 · 중 · 하 |

---

## AWS Step Functions

관리형 서버리스 워크플로 오케스트레이션. 상태: 〔미정〕 — GA를 명시한 페이지는 열어 보지 못함. What's New(2025-10-30, https://aws.amazon.com/about-aws/whats-new/2025/10/aws-step-functions-metrics-dashboard)에는 "Step Functions가 제공되는 모든 리전"이라고만 있고, 열어 본 자료 안에 지원 종료 예고는 없음.

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 인프라 사용료 | Standard는 us-east-1에서 상태 전환 1회당 $0.000025이고 재시도도 전환으로 과금되며, 월 4,000회 무료 구간은 프리 티어가 끝나도 유지된다 [c-gm-187][c-gm-188][c-gm-189][c-gm-190]. Express는 요청 100만 건당 $1.00에 실행 시간 단가가 첫 1,000 GB-시간 $0.06이다 [c-gm-191][c-gm-193]. 고객 관리형 키를 쓰면 KMS 요금이 붙는다 [c-gm-209]. (주장 11건 중 요약 인용 7건) | [AWS Step Functions Pricing](https://aws.amazon.com/step-functions/pricing/) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 운영 인력 규모를 다룬 공개 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 전환 비용을 다룬 공개 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | AWS SDK 통합으로 200개 넘는 서비스를 호출한다 [c-gm-201]. Glue 완료 대기(.sync)는 Standard에서만 되고 Express는 Request Response 통합만 지원한다 [c-gm-200][c-gm-202]. 사례(참고)에 따르면 자체 스케줄러가 없어 CloudWatch Events로 트리거한다 [c-gm-225]. (주장 5건 중 요약 인용 4건) | [Integrating optimized services with Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/integrate-optimized.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | 사례(참고)로, 단계 간 페이로드가 256KB 한도라 청크로 나눠 대응했고 [c-gm-224], Express는 at-least-once 실행이라 멱등 모듈로 감수했으며 실행은 5분 한도 안에서 끝났다 [c-gm-228]. | [How Zillow runs 100 million daily notifications on AWS Step Functions](https://aws.amazon.com/blogs/architecture/how-zillow-runs-100-million-daily-notifications-on-aws-step-functions/) (B) | 2 · 2026-11-11 | 상 · 중 · 하 |
| 효과 | 이관 요구 | 〔미정〕 — 다른 오케스트레이터 정의를 ASL로 옮기는 이관 경로 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 관리할 구성요소 | 사례(참고)로, 큐 폴링 · 멱등성 · 일시정지 · 재처리 제어를 Step Functions 밖 SQS 기반 자체 라우터에 둔 구성이 있다 [c-gm-229]. | [How Zillow runs 100 million daily notifications on AWS Step Functions](https://aws.amazon.com/blogs/architecture/how-zillow-runs-100-million-daily-notifications-on-aws-step-functions/) (B) | 1 · 2026-11-11 | 상 · 중 · 하 |
| 효율 | 운영 방식 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 운영 체계 연결 | 콘솔 지표 대시보드에서 계정 · 상태 머신 단위 사용량과 과금 지표를 본다 [c-gm-231]. 고객 관리형 키를 쓰면 EventBridge 상태 변경 이벤트에서 입력 · 출력 · 오류가 빠진다 [c-gm-213]. | [Data at rest encryption in Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/encryption-at-rest.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | 〔미정〕 — 업그레이드 · 패치 부담을 직접 다룬 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | 사례(참고)로, Zillow는 알림마다 짧은 Express 워크플로 실행 하나로 처리하고 [c-gm-227], KnowBe4는 장기 배치에는 MWAA가 낫다고 보고 실시간 처리에 Step Functions를 골랐다 [c-gm-226]. | [How Zillow runs 100 million daily notifications on AWS Step Functions](https://aws.amazon.com/blogs/architecture/how-zillow-runs-100-million-daily-notifications-on-aws-step-functions/) (B) | 2 · 2026-11-11 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | 지표 대시보드는 Step Functions가 있는 모든 리전에서 제공된다 [c-gm-232]. | [AWS Step Functions announces a new metrics dashboard](https://aws.amazon.com/about-aws/whats-new/2025/10/aws-step-functions-metrics-dashboard) (A) | 1 · 2025-10-30 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | 워크플로는 JSON 기반 Amazon States Language(ASL)로 정의하고, ASL 사양 문서와 검증 도구 Statelint가 따로 있다 [c-gm-205][c-gm-206]. | [Using Amazon States Language to define Step Functions workflows](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 방향 | 〔미정〕 — 로드맵 방향 · 지원 종료 계획을 다룬 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | 계정 · OU 배치 | 다른 계정의 KMS 키를 지정할 수 있다 [c-gm-215]. | [Data at rest encryption in Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/encryption-at-rest.html) (A) | 1 · 2026-10-11 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | 인터페이스 VPC 엔드포인트로 퍼블릭 인터넷을 거치지 않고 워크플로를 호출하며, Standard · Express · 동기 Express를 모두 지원한다 [c-gm-196][c-gm-197]. | [Creating Amazon VPC endpoints for Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/vpc-endpoints.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | 사례(참고)로, HTTP Invoke 인증을 EventBridge connection으로 하고 키는 Secrets Manager에 보관했다 [c-gm-230]. | [How Zillow runs 100 million daily notifications on AWS Step Functions](https://aws.amazon.com/blogs/architecture/how-zillow-runs-100-million-daily-notifications-on-aws-step-functions/) (B) | 1 · 2026-11-11 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | 에이전트에 노출할 상태 머신을 이름 접두사 · 목록 · 태그로 제한한다 [c-gm-220]. | [AWS Step Functions Tool MCP Server](https://awslabs.github.io/mcp/servers/stepfunctions-tool-mcp-server) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 태깅 · 로깅 | Step Functions는 CloudTrail과 통합돼 이벤트를 감사한다 [c-gm-211]. | [Data at rest encryption in Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/encryption-at-rest.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 분류 | 〔미정〕 — 분류 · 민감정보 식별 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 접근 | VPC 엔드포인트에 IAM 정책을 붙여 주체 · 액션 · 리소스를 제한한다 [c-gm-199]. 고객 관리형 키로 2차 암호화를 더하고 kms:ViaService 조건으로 키 사용을 특정 역할의 요청으로 묶는다 [c-gm-208][c-gm-210]. (주장 4건 중 요약 인용 3건) | [Creating Amazon VPC endpoints for Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/vpc-endpoints.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | VPC 엔드포인트는 인터넷 게이트웨이 · NAT · VPN 없이 연결한다 [c-gm-198]. | [Creating Amazon VPC endpoints for Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/vpc-endpoints.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | KMS 키를 지우면 암호화된 실행 데이터는 복호화할 수 없다 [c-gm-212]. | [Data at rest encryption in Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/encryption-at-rest.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 리니지 | 〔미정〕 — 리니지 · 카탈로그 연결 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 데이터 제공 경로 | 〔미정〕 — 에이전트가 데이터를 직접 읽는 인터페이스 근거 없음(오케스트레이터라 해당 여부 미정) | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 메타데이터 노출 | 입력을 EventBridge Schema Registry로 검증하고 그 스키마로 도구 문서를 만든다 [c-gm-217]. | [AWS Step Functions Tool MCP Server](https://awslabs.github.io/mcp/servers/stepfunctions-tool-mcp-server) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 권한 전파 | 모델은 다른 AWS 서비스에 직접 접근하지 못하고, 상태 머신이 자기 IAM 역할로 호출한다 [c-gm-218]. | [AWS Step Functions Tool MCP Server](https://awslabs.github.io/mcp/servers/stepfunctions-tool-mcp-server) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | Bedrock 통합은 Standard에서 .sync와 콜백까지 지원하지만 Bedrock AgentCore 통합은 Request Response만 지원한다 [c-gm-203][c-gm-204]. MCP 서버는 Standard · Express 모두 지원하고, 에이전트가 실행 이력도 조회한다 [c-gm-219][c-gm-222]. | [Integrating optimized services with Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/integrate-optimized.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | awslabs MCP 서버가 기존 상태 머신을 정의 수정 없이 MCP 도구로 실행한다 [c-gm-216]. AgentCore Gateway를 거쳐 기존 워크플로를 AI 에이전트 도구로도 쓴다 [c-gm-221]. | [AWS Step Functions Tool MCP Server](https://awslabs.github.io/mcp/servers/stepfunctions-tool-mcp-server) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |

---

## Apache Airflow 직접 운영

오픈소스, EKS / Kubernetes 또는 EC2에 직접 설치 · 운영. 상태: GA — Airflow 3는 2025-04-22 첫 릴리스 후 Maintenance 상태. Airflow 2는 2025-10-22부터 제한 유지보수, 2026-04-22 EOL(근거 2).

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 인프라 사용료 | EKS에 올리면 컨트롤 플레인이 표준 지원 버전에서 클러스터당 시간당 $0.10 [c-eo-025], 확장 지원 버전에서는 $0.60이다 [c-eo-026]. 워커는 Fargate면 vCPU · 메모리 초 단위 과금(최소 1분) [c-eo-028], EC2면 EC2 · EBS 요금이 별도로 붙는다 [c-eo-029]. | [Amazon EKS pricing](https://aws.amazon.com/eks/pricing/) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 사례(참고)에서 비용 항목은 RDS와 Kubernetes 호스팅이었고, Kubernetes 비용은 클러스터를 운영하는 별도 팀이 관리했다 [c-eo-061]. 인원 · 인건비 수치는 없다. | [Self-hosted vs. managed Apache Airflow](https://www.sumologic.com/blog/self-hosted-vs-managed-apache-airflow) (B) | 1 · 2022-11-07 | 상 · 중 · 하 |
| 비용 | 전환 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | 3.4.0에서 태스크 그룹을 런타임에 정한 횟수나 조건까지 반복하는 Task Loops가 추가됐다 [c-eo-005]. 사례(참고)에서는 Cosmos로 dbt 모델 1개를 task 1개로 펼치고 [c-eo-070], 클러스터 간 의존은 도메인별 main DAG가 다른 DAG를 trigger하는 방식으로 풀었다 [c-eo-071]. | [Apache Airflow 3.4.0 릴리스](https://github.com/apache/airflow/releases/tag/3.4.0) (A) | 2 · 2026-11-06 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | Kubernetes 워커의 safeToEvict 기본값이 false라 태스크 도중 축출을 막는다 [c-eo-021]. 처리량 · 지연 수치는 근거가 없다. | [Helm Chart Production Guide](https://airflow.apache.org/docs/helm-chart/stable/production-guide.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 이관 요구 | 사례(참고)에서는 기존 시스템 옆에 새 플랫폼을 짓고 도메인 단위로 옮겼으며 [c-eo-066], 옮긴 마트는 3주간 두 파이프라인을 나란히 돌려 비교한 뒤 넘겼다 [c-eo-067]. Spark · Jenkins 잡은 그대로 이어 썼다 [c-eo-073]. 다른 사례(참고)에서는 Airflow 2 이관 때 자체 오퍼레이터 · 유틸 함수가 깨졌다 [c-eo-062]. | [실행은 도메인별로, 문맥은 한 레포에](https://toss.tech/article/dw-airflow-migration) (B) | 2 · 2026-10-16 | 상 · 중 · 하 |
| 효율 | 관리할 구성요소 | 프로덕션에서는 차트 내장 Postgres 대신 외부 메타DB를 두고 [c-eo-017] PgBouncer를 함께 켜는 것이 권장된다 [c-eo-018]. Celery 브로커로 기본 Redis를 띄우되 바꿀 수 있다 [c-eo-023]. 사례(참고)에서는 DAG 400여 개가 클러스터 하나에서 돌았다 [c-eo-065]. | [Helm Chart Production Guide](https://airflow.apache.org/docs/helm-chart/stable/production-guide.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 방식 | 사례(참고)에서 Airflow를 Kubernetes에 직접 올려 운영했고 [c-eo-060], 다른 사례(참고)는 코드를 레포 하나에 두고 공통 모듈은 플랫폼팀, 도메인 디렉토리는 도메인 팀이 관리했다 [c-eo-069]. | [실행은 도메인별로, 문맥은 한 레포에](https://toss.tech/article/dw-airflow-migration) (B) | 2 · 2026-10-16 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | 메트릭은 StatsD 또는 OpenTelemetry로 내보낸다 [c-eo-055]. Prometheus로 받으려면 OTel Collector contrib 0.115.0 이상이 필요하고 [c-eo-056] native histogram을 명시적으로 켜야 한다 [c-eo-057]. 사례(참고)에서는 직접 운영을 택해 기존 모니터링 · 알림을 재사용했다 [c-eo-063]. | [Metrics Configuration](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/logging-monitoring/metrics.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | 제한 지원 버전은 보안 · 중대 버그만 고치고 EOL 버전은 수정이 없으며 [c-eo-015], EKS의 Kubernetes 버전은 처음 14개월 표준, 이후 12개월 확장 지원이다 [c-eo-027]. 3.4.0부터 메타DB 드라이버가 psycopg3로 바뀌고 [c-eo-007] asset 스케줄 기본 동작도 바뀌었다 [c-eo-008]. (주장 9건 중 요약 인용 4건) | [Supported versions](https://airflow.apache.org/docs/apache-airflow/stable/installation/supported-versions.html) (A) | 6 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | Airflow 3은 Maintenance 상태이고 EOL은 정해지지 않았다 [c-eo-013]. Airflow 2는 2.11.2를 끝으로 2026-04-22에 EOL이 됐다 [c-eo-014]. Java SDK 1.0.0이 2026-11-13에 나왔지만 [c-eo-010] 3.4의 비 Python Dag Importer와 언어 SDK는 아직 실험 기능이다 [c-eo-006]. (주장 7건 중 요약 인용 4건) | [Supported versions](https://airflow.apache.org/docs/apache-airflow/stable/installation/supported-versions.html) (A) | 6 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | Airflow 코어 3.4.0이 2026-11-06에 릴리스됐고 [c-eo-002], OpenLineage 프로바이더 최신 버전은 2.21.1이다 [c-eo-048]. 사례(참고)에서는 도메인 클러스터 5개에서 dbt 모델 983개가 돌고 있다 [c-eo-074]. | [apache-airflow-providers-openlineage](https://airflow.apache.org/docs/apache-airflow-providers-openlineage/stable/index.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | astronomer/agents는 Apache 2.0이고 오픈소스 Airflow와 호환된다 [c-eo-052]. | [astronomer/agents (astro-airflow-mcp)](https://github.com/astronomer/agents) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 방향 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | 계정 · OU 배치 | 팀 간 RBAC 격리를 주는 멀티팀 모드는 아직 실험 단계다 [c-eo-037]. 사례(참고)에서는 도메인마다 DW Airflow 클러스터를 두어 5개를 운영한다 [c-eo-068]. | [Airflow Security Model](https://airflow.apache.org/docs/apache-airflow/stable/security/security_model.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | TLS · VPC 등 네트워크 보호는 배포 관리자 책임이고 [c-eo-038], 요청 크기 제한은 프록시 계층에서 두도록 권장한다 [c-eo-041]. | [Airflow Security Model](https://airflow.apache.org/docs/apache-airflow/stable/security/security_model.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | 배포 관리자가 설치 · 보안 · 설정 전체를 책임지는 보안 모델이다 [c-eo-030]. 인증 관리자는 AwsAuthManager · FabAuthManager · KeycloakAuthManager 중에서 고르고 [c-eo-042], JWT 비밀키는 고정값으로 설정해야 한다 [c-eo-019]. 세션은 로그아웃 · 토큰 회수 때 즉시 끊기지만 역할 수정만으로는 끊기지 않는다 [c-eo-035]. (주장 5건 중 요약 인용 4건) | [Helm Chart Production Guide](https://airflow.apache.org/docs/helm-chart/stable/production-guide.html) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | DAG 코드 리뷰 같은 강한 격리 조치는 Airflow가 기본으로 강제하지 않아 배포 측이 갖춰야 한다 [c-eo-039]. OpenShift SCC를 쓸 수 있다 [c-eo-024]. | [Helm Chart Production Guide](https://airflow.apache.org/docs/helm-chart/stable/production-guide.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 태깅 · 로깅 | 태스크 원격 로그는 CloudWatch 같은 스트리밍형이나 S3 같은 블롭형 저장소로 보낸다 [c-eo-058]. | [Logging for Tasks](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/logging-monitoring/logging-tasks.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 분류 | 로그 마스킹은 Airflow가 민감값으로 아는 값에만 적용되고, 환경 변수 등 다른 경로로 노출한 값은 가려지지 않는다 [c-eo-036]. | [Airflow Security Model](https://airflow.apache.org/docs/apache-airflow/stable/security/security_model.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 접근 | 감사 로그는 기본적으로 Admin만 열람하고 [c-eo-031], Connection 설정 사용자는 비밀값을 쓸 수만 있고 볼 수 없다 [c-eo-032]. 3.3.2에서 백필 엔드포인트의 권한 판정 범위를 좁혔다 [c-eo-003]. | [Airflow Security Model](https://airflow.apache.org/docs/apache-airflow/stable/security/security_model.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | 〔미정〕 — 반출 경로 통제 · 처리 위치 근거 없음(마스킹 한계만 확인) | — | 0 | 〔미정〕 |
| 데이터 정책 | 보존 | 메타DB 오래된 레코드는 airflow db clean 크론잡으로 주기적으로 정리하도록 권장하고 [c-eo-022], 원격 로그 업로드 뒤 로컬 로그를 지우는 설정이 있다 [c-eo-059]. | [Helm Chart Production Guide](https://airflow.apache.org/docs/helm-chart/stable/production-guide.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 리니지 | OpenLineageListener가 DAG · 태스크 시작 · 완료 · 실패 때 리니지 이벤트를 만들고 [c-eo-043], HTTP · Kafka · file · 사용자 정의 방식으로 보낸다 [c-eo-045]. 프로바이더는 Airflow 2.11.0 이상에서 동작한다 [c-eo-046]. (주장 4건 중 요약 인용 3건) | [OpenLineage provider — structure](https://airflow.apache.org/docs/apache-airflow-providers-openlineage/stable/guides/structure.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 데이터 제공 경로 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 메타데이터 노출 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 권한 전파 | 태스크에 발급되는 Execution JWT는 DAG 단위 권한이 없어 다른 DAG의 Variable · Connection · XCom까지 다룰 수 있고 [c-eo-033], 태스크 토큰은 회수할 수 없다 [c-eo-034]. MCP 서버 인증은 사용자명 · 비밀번호 또는 Bearer 토큰이다 [c-eo-051]. | [Airflow Security Model](https://airflow.apache.org/docs/apache-airflow/stable/security/security_model.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | MCP 서버로 DAG 관리 · 실행 트리거 · 태스크 로그 · 상태 점검을 할 수 있다 [c-eo-050]. Common AI provider의 @task.agent 태스크로 웨어하우스를 조회하는 에이전트를 DAG 안에서 돌린다 [c-eo-076]. | [astronomer/agents (astro-airflow-mcp)](https://github.com/astronomer/agents) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | REST API는 /auth/token에서 받은 JWT를 Bearer로 붙여 호출한다 [c-eo-040]. Astronomer의 astro-airflow-mcp가 이 REST API 위에서 stdio로 돌며 직접 운영 인스턴스에 붙는다 [c-eo-049] [c-eo-053]. Apache 재단이 직접 낸 MCP 서버는 찾지 못했다 [c-eo-054]. | [API (인증)](https://airflow.apache.org/docs/apache-airflow/stable/security/api.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |

---

## dbt

ELT 변환 계층. 종류: 직접 운영(dbt Core v1 · dbt-oss v2를 자체 컴퓨트에서 실행) · 타사(dbt platform — dbt Labs가 운영하는 SaaS, 구 dbt Cloud) · 상태: GA. dbt v2.0이 2026-09-14에 출시됐고 2027-09-13까지 active 지원(https://docs.getdbt.com/docs/dbt-versions/core). v1.12는 2027-07-15까지 active. v2용 어댑터는 Snowflake · BigQuery · Redshift · Databricks가 GA, Spark · ClickHouse는 beta(https://docs.getdbt.com/docs/dbt-versions/dbt-cloud-release-notes, 2026-09 항목, 월 단위 표기).

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | dbt v2는 무료다 [c-eo-109]. dbt platform은 Developer 무료(1석) [c-eo-095], Starter 사용자당 월 $100(5석 · 월 15,000 모델 빌드) [c-eo-096], Enterprise는 별도 견적이다 [c-eo-097]. | [dbt Pricing](https://www.getdbt.com/pricing) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 인프라 사용료 | dbt State는 종량제로 DATT당 $0.094다 [c-eo-101]. | [dbt Pricing](https://www.getdbt.com/pricing) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 운영 인력 규모 근거 없음 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 전환 비용 수치 근거 없음 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | 사례(참고)에서는 S3에 파일이 오면 EventBridge가 Step Functions 워크플로를 기동해 dbt를 돌렸다 [c-eo-130]. | [How DeNA Co., Ltd. accelerated anonymized data quality tests ... Amazon Redshift Serverless and dbt](https://aws.amazon.com/blogs/big-data/how-dena-co-ltd-accelerated-anonymized-data-quality-tests-up-to-100-times-faster-using-amazon-redshift-serverless-and-dbt) (B) | 1 · 2024-12-17 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | 1.12.7에서 배치 신선도 계산이 실패하면 모든 소스를 건너뛰던 동작을 소스별 검사로 바꿨다 [c-eo-103]. 사례(참고)에서는 매월 테스트 약 1,300건 · 데이터 약 10TB를 처리했다 [c-eo-133]. | [dbt v1.12.7 릴리스](https://github.com/dbt-labs/dbt/releases/tag/v1.12.7) (A) | 2 · 2026-11-12 | 상 · 중 · 하 |
| 효과 | 이관 요구 | v2 이관은 먼저 v1.12로 올리는 것부터 시작하고 [c-eo-140], dbt-autofix와 업그레이드용 에이전트 스킬로 자동 수정하며 [c-eo-141] --use-v2-parser로 파싱 호환성을 미리 확인한다 [c-eo-142]. 1.12.7은 v2 전용 키를 무시하고 안내한다 [c-eo-104]. | [dbt v1.12.7 릴리스](https://github.com/dbt-labs/dbt/releases/tag/v1.12.7) (A) | 2 · 2026-11-12 | 상 · 중 · 하 |
| 효율 | 관리할 구성요소 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 운영 방식 | Developer · Starter 요금제는 release track이 필수다 [c-eo-089]. 사례(참고)에서는 dbt Core를 ECS Fargate에서 실행했다 [c-eo-129]. | [About dbt versions](https://docs.getdbt.com/docs/dbt-versions/core) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | 감사 로그는 Administrative API v3로 조회 · 내보내고 [c-eo-119], 사설 엔드포인트도 Admin API v3로 관리한다 [c-eo-138]. 사례(참고)에서는 dbt 실행 로그를 CloudWatch Logs로 보냈다 [c-eo-132]. | [The audit log for dbt](https://docs.getdbt.com/docs/cloud/manage-access/audit-log) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | 마이너 버전마다 출시 후 1년 지원하고 [c-eo-083], dbt platform은 release track이 자동으로 업그레이드한다 [c-eo-088]. 사례(참고)에서는 Impala용 어댑터를 포크해서 고쳐 썼다 [c-eo-075]. | [About dbt versions](https://docs.getdbt.com/docs/dbt-versions/core) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | dbt v2.0이 2026-09-14에 GA로 출시됐고 [c-eo-078] 2027-09-13까지 active 지원이다 [c-eo-080]. v2.0 어댑터는 Snowflake · BigQuery · Redshift · Databricks가 쓸 수 있고 Spark는 베타다 [c-eo-090] [c-eo-091]. v1.11은 2026-12-18에 지원이 끝난다 [c-eo-082]. 이전에는 v2.0이 알파였다. (주장 8건 중 요약 인용 5건) | [About dbt versions](https://docs.getdbt.com/docs/dbt-versions/core) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | dbt v1 최신 패치 1.12.7이 2026-11-12에 나왔다 [c-eo-102]. | [dbt v1.12.7 릴리스](https://github.com/dbt-labs/dbt/releases/tag/v1.12.7) (A) | 1 · 2026-11-12 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | dbt v1은 Apache 2.0이지만 [c-eo-106] v2 기본 배포판은 dbt Labs 독점으로 dbt Product Licensing Agreement를 따른다 [c-eo-107]. v2의 Apache 2.0 배포판으로 dbt-oss가 있고 [c-eo-108], v1 이전 버전은 계속 남아 당장 옮기지 않아도 된다 [c-eo-143]. | [dbt licensing](https://docs.getdbt.com/docs/dbt-licensing?version=2) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 방향 | dbt v2.0은 Rust로 작성된 단일 엔진으로 돈다 [c-eo-094]. v2 배포 채널은 stable · preview · nightly이고 stable이 GA다 [c-eo-087]. | [About dbt versions](https://docs.getdbt.com/docs/dbt-versions/core) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 계정 · OU 배치 | dbt 계정 하나는 리전 하나만 쓰고 [c-eo-113], Virtual Private · 단일 테넌트 배치는 Enterprise 요금제다 [c-eo-115]. | [Access, Regions, & IP addresses](https://docs.getdbt.com/docs/cloud/about-cloud/access-regions-ip-addresses) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | PrivateLink · IP 제한은 Enterprise+에서만 쓸 수 있고 [c-eo-100] [c-eo-136], dbt와 데이터 플랫폼이 같은 클라우드에 있어야 한다 [c-eo-135]. 사설 엔드포인트 설정에는 환경 변수 대신 Extended Attributes를 쓴다 [c-eo-137]. (주장 5건 중 요약 인용 4건) | [dbt Pricing](https://www.getdbt.com/pricing) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | SSO · RBAC · SCIM은 Enterprise부터 제공된다 [c-eo-098]. | [dbt Pricing](https://www.getdbt.com/pricing) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | 〔미정〕 — 가드레일(SCP) 예외 필요 여부 근거 없음 | — | 0 | 〔미정〕 |
| 커스터마이징 | 태깅 · 로깅 | SCIM 서비스의 사용자 생성 등 이벤트도 감사 로그에 남는다 [c-eo-120]. | [The audit log for dbt](https://docs.getdbt.com/docs/cloud/manage-access/audit-log) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 분류 | 〔미정〕 — 분류 · 민감정보 식별 근거 없음 | — | 0 | 〔미정〕 |
| 데이터 정책 | 접근 | 감사 로그는 Enterprise 전용이고 Account admin · Account viewer · Security admin만 본다 [c-eo-116]. 1.12.7부터 dbt deps의 git 자격 증명을 clone URL에 넣지 않는다 [c-eo-105]. 사례(참고)에서는 Redshift Serverless를 workgroup으로 나눠 IAM으로 접근을 통제했다 [c-eo-131]. | [The audit log for dbt](https://docs.getdbt.com/docs/cloud/manage-access/audit-log) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | 아시아 AWS 리전은 ap-southeast-2(시드니)와 ap-northeast-1(도쿄)뿐이고 둘 다 Enterprise 전용이며 [c-eo-111], AWS 서울(ap-northeast-2)은 목록에 없다 [c-eo-112]. dbt State는 GCP US 리전에서만 제공된다 [c-eo-114]. 사설 연결을 쓰면 트래픽이 공용 인터넷을 지나지 않는다 [c-eo-134]. (주장 5건 중 요약 인용 4건) | [Access, Regions, & IP addresses](https://docs.getdbt.com/docs/cloud/about-cloud/access-regions-ip-addresses) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | 감사 로그 이벤트는 최소 12개월 보존되고 [c-eo-117] UI는 최근 90일만 보여 준다 [c-eo-118]. dbt MCP 서버는 운영 데이터 · 잡 결과를 저장하지 않는다 [c-eo-128]. | [The audit log for dbt](https://docs.getdbt.com/docs/cloud/manage-access/audit-log) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 리니지 | 컬럼 단위 리니지는 Enterprise부터 제공된다 [c-eo-099]. | [dbt Pricing](https://www.getdbt.com/pricing) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 데이터 제공 경로 | 원격 MCP는 IP당 분당 5,000회로 제한된다 [c-eo-124]. | [About dbt MCP server](https://docs.getdbt.com/docs/dbt-ai/about-mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 메타데이터 노출 | 원격 MCP는 메트릭 조회 · 메타데이터 탐색 · 리니지 보기 같은 소비 용도에 맞춰져 있고 [c-eo-127], 도구 범위는 요금제에 포함된 API에 따라 다르다 [c-eo-125]. | [About dbt MCP server](https://docs.getdbt.com/docs/dbt-ai/about-mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 권한 전파 | MCP 클라이언트 인증은 OAuth 또는 토큰이다 [c-eo-126]. | [About dbt MCP server](https://docs.getdbt.com/docs/dbt-ai/about-mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | 자체 호스팅 MCP 서버는 dbt run · build · test 같은 명령을 호출할 수 있지만 [c-eo-122], 원격 MCP 서버는 로컬 개발과 CLI 명령을 지원하지 않는다 [c-eo-123]. | [About dbt MCP server](https://docs.getdbt.com/docs/dbt-ai/about-mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | dbt MCP 서버는 자체 호스팅과 원격 두 형태다 [c-eo-121]. | [About dbt MCP server](https://docs.getdbt.com/docs/dbt-ai/about-mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |

---

## Cloud Composer

GCP 관리형 Apache Airflow(현 명칭 Managed Service for Apache Airflow) — 타사 비교용, MWAA 대응. 상태: GA. Gen 3 빌드는 각각 12개월 지원, Gen 1은 2026-09-15 지원 종료(근거 1). 2026-04-15 공지로 개명, 같은 날 Gen 3에서 Airflow 3 GA(https://docs.cloud.google.com/composer/docs/release-notes). Gen 3 자체의 GA 날짜 〔미정〕. 문서는 Composer 1 / 2 / 3을 Gen 1 / 2 / 3으로 부른다.

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 인프라 사용료 | Gen 3는 vCPU · 메모리 · 스토리지를 합친 DCU-시간 단위로 과금하며 [c-eo-223] 표준 1 DCU-시간당 $0.06, 1년 약정 $0.054, 3년 약정 $0.048이다(us-central1) [c-eo-217]. DB 스토리지는 GiB-시간당 $0.000232877이고 [c-eo-218] 네트워크 전송과 리니지 처리는 별도 요금이다 [c-eo-220] [c-eo-193]. (주장 8건 중 요약 인용 5건) | [Data lineage with Knowledge Catalog (Gen 3)](https://docs.cloud.google.com/composer/docs/composer-3/lineage-integration) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 전환 비용(MWAA → Composer) 근거 없음 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | DAG 버전 관리, 스케줄러가 관리하는 백필, asset · 외부 이벤트 트리거, Human-in-the-Loop 일시정지와 deadline alert를 지원한다 [c-eo-210] [c-eo-211] [c-eo-212] [c-eo-213]. 사례(참고)에서는 Gen 3에서 dbt를 컨테이너로 실행했다 [c-eo-208]. | [Managed Apache Airflow: Scaling Data & AI Workloads](https://cloud.google.com/blog/products/data-analytics/managed-apache-airflow-scaling-data-and-ai-workloads) (A) | 2 · 2026-07-23 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | 표준 환경은 메타DB가 단일 존이고 [c-eo-168], 고복원성 환경은 메타DB와 실행 계층이 모두 멀티존이다 [c-eo-169]. 리니지 보고는 태스크 끝에 평균 1~2초 걸리지만 실패해도 태스크는 실패하지 않는다 [c-eo-194] [c-eo-195]. (주장 6건 중 요약 인용 4건) | [Managed Airflow (Gen 3) overview](https://docs.cloud.google.com/composer/docs/composer-3/composer-overview) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 이관 요구 | 초기 Gen 2(composer-2.5.3 이하)는 Gen 3 빌드 3.3.1-build.10 등으로 옮기는 선택지가 있다 [c-eo-161]. 사례(참고)로 Checkout.com이 다른 하이퍼스케일러에서 직접 운영하던 Airflow를 Gen 3로 옮겼다 [c-eo-205]. | [Managed Service for Apache Airflow release notes (2026-11-20)](https://docs.cloud.google.com/composer/docs/release-notes#November_20_2026) (A) | 2 · 2026-11-20 | 상 · 중 · 하 |
| 효율 | 관리할 구성요소 | 스케줄러 · 트리거러 · 워커는 환경당 GKE 클러스터 하나에서 돌고 [c-eo-166], DAG · 로그 · 플러그인은 환경 버킷이 담는다 [c-eo-170]. 사용자 DB를 메타DB로 지정할 수는 없다 [c-eo-167]. | [Managed Airflow (Gen 3) overview](https://docs.cloud.google.com/composer/docs/composer-3/composer-overview) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 방식 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 운영 체계 연결 | 로그는 Cloud Logging, 메트릭은 Cloud Monitoring으로 간다 [c-eo-171]. Deployment Automation Framework 번들로 dbt · Spark 등을 묶어 배포하고 GitHub Actions로 검증 · 배포한다 [c-eo-215] [c-eo-216]. | [Managed Airflow (Gen 3) overview](https://docs.cloud.google.com/composer/docs/composer-3/composer-overview) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | Gen 3 Airflow 빌드는 릴리스 후 12개월 지원이고 [c-eo-150] 관리형 개선 사항은 자동으로 받지만 버전 · 빌드는 사용자가 고른다 [c-eo-156]. 2026-12부터 새 빌드가 Python 3.12로 바뀌고 [c-eo-149], CVE-2026-114938 대응 버전이 출시됐다 [c-eo-159]. 이전에는 이 CVE 수정이 준비 중이었다. Terraform으로도 관리하는 attachment는 환경에서 빠질 수 있다 [c-eo-181]. (주장 10건 중 요약 인용 5건) | [Managed Service for Apache Airflow versioning overview](https://docs.cloud.google.com/composer/docs/composer-versioning-overview) (A) | 5 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 새 기술 | 오케스트레이션 파이프라인을 YAML로 정의하는 방식이 있다 [c-eo-214]. | [Managed Apache Airflow: Scaling Data & AI Workloads](https://cloud.google.com/blog/products/data-analytics/managed-apache-airflow-scaling-data-and-ai-workloads) (A) | 1 · 2026-05-05 | 상 · 중 · 하 |
| 동향 적합성 | 성숙도 | Gen 3에서 Airflow 3가 GA가 됐다(composer-3-airflow-3.1.7-build.4부터) [c-eo-145]. 반면 Gen 1 전 환경과 Gen 2의 2.0.x 버전은 2026-09-15에 수명이 끝났고 [c-eo-155] [c-eo-152], 종료일이 없던 기존 빌드는 2026-07-01까지 지원됐다 [c-eo-151]. (주장 7건 중 요약 인용 4건) | [Managed Service for Apache Airflow versioning overview](https://docs.cloud.google.com/composer/docs/composer-versioning-overview) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 종속성 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 방향 | Cloud Composer가 Managed Service for Apache Airflow로 개명됐고 [c-eo-144], 2026-09부터 Gen 2에는 Airflow 2.11 빌드만 새로 나온다 [c-eo-153]. | [Managed Service for Apache Airflow versioning overview](https://docs.cloud.google.com/composer/docs/composer-versioning-overview) (A) | 2 · 2026-09-01 | 상 · 중 · 하 |
| 커스터마이징 | 계정 · OU 배치 | 기존 attachment를 재사용하려면 환경과 같은 프로젝트에 있어야 하고 [c-eo-175], Shared VPC에서는 attachment를 서비스 프로젝트에 두고 Shared VPC 네트워크에 붙인다 [c-eo-176]. | [Connect an environment to a VPC network (Gen 3)](https://docs.cloud.google.com/composer/docs/composer-3/connect-vpc-network) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | VPC 연결은 network attachment로 하고 서브넷에 환경당 빈 IP 4개가 필요하다 [c-eo-174] [c-eo-177]. Private IP 모드에서는 구성요소가 공인 인터넷에 직접 닿지 않지만 [c-eo-182], 웹 서버는 항상 외부 접근 가능한 IP로 프로비저닝되고 접근 IP만 제한할 수 있다 [c-eo-188]. 사용자 정의 .internal DNS 영역은 지원하지 않는다 [c-eo-179]. (주장 8건 중 요약 인용 5건) | [Connect an environment to a VPC network (Gen 3)](https://docs.cloud.google.com/composer/docs/composer-3/connect-vpc-network) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | 보안은 GCP 프로젝트 단위로 관리하고 IAM 역할로 환경 작업을 통제한다 [c-eo-172]. Domain Restricted Sharing 정책으로 선택한 도메인 사용자만 접근하게 할 수 있다 [c-eo-186]. | [Managed Airflow (Gen 3) overview](https://docs.cloud.google.com/composer/docs/composer-3/composer-overview) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | 〔미정〕 — 가드레일 예외 필요 여부 근거 없음 | — | 0 | 〔미정〕 |
| 커스터마이징 | 태깅 · 로깅 | 〔미정〕 — 태깅 · 중앙 로깅 근거 없음 | — | 0 | 〔미정〕 |
| 데이터 정책 | 분류 | Model Armor 로깅을 켜면 payload 전체가 기록돼 민감정보가 로그에 남을 수 있다 [c-eo-204]. | [Use the Managed Service for Apache Airflow remote MCP server](https://docs.cloud.google.com/composer/docs/composer-2/use-composer-mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 접근 | IAM과 별도로 Airflow UI RBAC를 쓰고 [c-eo-173], CMEK와 Secret Manager 커넥션 · 변수 백엔드를 지원한다 [c-eo-185] [c-eo-187]. CVE 패치 전까지 JAVA_TOOL_OPTIONS 설정으로 익스플로잇을 막으라는 요청이 있었다 [c-eo-158]. | [Managed Airflow (Gen 3) overview](https://docs.cloud.google.com/composer/docs/composer-3/composer-overview) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | VPC Service Controls 경계로 데이터 반출 위험을 줄이고 [c-eo-183], 데이터 상주 · 위치 제한을 준수 항목으로 표기한다 [c-eo-189]. | [Managed Airflow security overview (Gen 3)](https://docs.cloud.google.com/composer/docs/composer-3/composer-security-overview) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | 〔미정〕 — 보존 · 삭제 근거 없음 | — | 0 | 〔미정〕 |
| 데이터 정책 | 리니지 | 리니지는 Knowledge Catalog 기능으로 데이터 흐름을 추적하고 [c-eo-190], Data Lineage API 활성화 등 조건을 만족하면 환경 생성 때 자동으로 켜진다 [c-eo-191]. 커스텀 Lineage Backend가 설정돼 있으면 안 된다 [c-eo-196]. | [Data lineage with Knowledge Catalog (Gen 3)](https://docs.cloud.google.com/composer/docs/composer-3/lineage-integration) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 데이터 제공 경로 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 메타데이터 노출 | 자동 리니지를 지원하지 않는 오퍼레이터는 inlets / outlets로 리니지를 직접 정의한다 [c-eo-192]. | [Data lineage with Knowledge Catalog (Gen 3)](https://docs.cloud.google.com/composer/docs/composer-3/lineage-integration) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 권한 전파 | 원격 MCP는 OAuth 2.0 + IAM으로 인증 · 인가하고 [c-eo-198], 도구 호출에는 MCP Tool User 역할이 필요하다 [c-eo-199]. IAM allow / deny 정책으로 주체 · 도구 이름 등별로 거를 수 있고 [c-eo-200], 에이전트용 별도 ID가 권장된다 [c-eo-201]. | [Use the Managed Service for Apache Airflow remote MCP server](https://docs.cloud.google.com/composer/docs/composer-2/use-composer-mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | find_last_failed_dag_runs 같은 도구로 실패한 DAG 실행을 조회하고 [c-eo-203], 읽기 전용 도구는 mcp.tool.isReadOnly 속성으로 구분한다 [c-eo-202]. | [Use the Managed Service for Apache Airflow remote MCP server](https://docs.cloud.google.com/composer/docs/composer-2/use-composer-mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | 원격 MCP 서버가 GA가 됐다 [c-eo-147]. 엔드포인트는 composer.{region}.rep.googleapis.com/mcp이고 전송은 Streamable HTTP다 [c-eo-197]. 이전에는 Preview였다. | [Use the Managed Service for Apache Airflow remote MCP server](https://docs.cloud.google.com/composer/docs/composer-2/use-composer-mcp) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |

---

## Apache Hop

오픈소스 ETL · 오케스트레이션 도구(Apache 재단). 직접 운영. 2026-12-02 추가 — 운영사 안(사례: 다른 AI 과제와의 도구 통일을 이유로 한 전환).

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | Apache-2.0 라이선스 오픈소스다 [c-man-h03]. | [Download](https://hop.apache.org/download/) (A) | 1 · 2026-11-02 | 상 · 중 · 하 |
| 비용 | 인프라 사용료 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 운영 인력 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | 워크플로에서 dbt Core 프로젝트를 run · build · test 등으로 실행하는 dbt 액션이 생겼다 [c-man-h07]. Spark 없이 Hop 엔진에서 Apache Iceberg 테이블을 읽고 쓰는 변환이 생겼다 [c-man-h09]. S3 버킷을 s3:// 파일 시스템으로 읽고 쓴다 [c-man-h20]. | [Virtual File Systems](https://hop.apache.org/manual/latest/vfs.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 이관 요구 | Kettle/PDI의 job은 Workflow로, transformation은 Pipeline으로 가져오는 공식 가져오기 기능이 있다 [c-man-h11]. Kettle/PDI 프로젝트를 명령줄 도구로 일괄 가져올 수 있다 [c-man-h12]. Hop은 PDI의 파일 · DB 저장소(EE 저장소 포함)를 버리고 Git 연동으로 바꿔, 저장소 기반 PDI 작업은 그대로 옮겨지지 않는다 [c-man-h13]. | [Import Kettle (PDI) Projects in Apache Hop](https://hop.apache.org/tech-manual/latest/hop-vs-kettle/import-kettle-projects.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 관리할 구성요소 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 운영 방식 | 같은 파이프라인을 Hop 로컬 엔진이나 Beam 위 Spark · Flink · Dataflow에서 돌릴 수 있다 [c-man-h14]. 스케줄러가 짧게 사는 컨테이너로 파이프라인 하나를 돌리고 끝내는 방식으로도 운영할 수 있다 [c-man-h16]. | [Pipeline Run Configurations](https://hop.apache.org/manual/latest/pipeline/pipeline-run-configurations/pipeline-run-configurations.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 유지보수 부담 | Hop 2.20.0은 Java 21이 필요하다 [c-man-h02]. 취약점별 바이너리 패치는 없고 고쳐진 버전으로 올려야 한다 [c-man-h17]. 알려진 취약점 CVE-2024-24683은 2.8.0에서 고쳐졌다 [c-man-h18]. | [Security Vulnerabilities](https://hop.apache.org/security) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | Apache Hop은 ASF 최상위 프로젝트(TLP)다(2022-01 발표) [c-man-h15]. 최신 릴리스는 Apache Hop 2.20.0(2026-11-02)이다 [c-man-h01]. | [Download](https://hop.apache.org/download/) (A) | 2 · 2026-11-02 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | 2.20은 기여자 30명(처음 기여 14명)이 이슈 578건을 닫은 역대 최대 릴리스다 [c-man-h04]. | [Apache Hop 2.20 is available!](https://hop.apache.org/blog/2026/11/hop-2.20.0/) (A) | 1 · 2026-11-01 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 방향 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | 계정 · OU 배치 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | 네트워크 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | ID · 권한 | AWS Secrets Manager에서 변수를 읽는 리졸버가 생겼다 [c-man-h10]. | [Apache Hop 2.20 is available!](https://hop.apache.org/blog/2026/11/hop-2.20.0/) (A) | 1 · 2026-11-01 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | 태깅 · 로깅 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 분류 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 접근 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 반출 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 보존 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 리니지 | OpenLineage 플러그인(마켓플레이스)이 실행 · 파일 · 컬럼 단위 리니지를 내보낸다 [c-man-h08]. 실행 정보를 Neo4j · Amazon Neptune 같은 그래프 DB에 남길 수 있다 [c-man-h19]. | [Execution Information Location](https://hop.apache.org/manual/latest/metadata-types/execution-information-location.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 데이터 제공 경로 | 문서를 청크로 나누고 임베딩으로 바꿔 파이프라인 값으로 흘려보내는 변환이 생겼다 [c-man-h06]. | [Apache Hop 2.20 is available!](https://hop.apache.org/blog/2026/11/hop-2.20.0/) (A) | 1 · 2026-11-01 | 상 · 중 · 하 |
| AI 인프라 적합성 | 메타데이터 노출 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 권한 전파 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 실행 연계 | 2.20에 AI Provider 메타데이터(채팅 · 임베딩 · 리랭커 모델)를 쓰는 선택형 AI 구성요소가 들어왔다 [c-man-h05]. | [Apache Hop 2.20 is available!](https://hop.apache.org/blog/2026/11/hop-2.20.0/) (A) | 1 · 2026-11-01 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |

---

## Pentaho Data Integration

ETL 도구(Hitachi Vantara). 사례의 현재 도구. 2026-12-02 추가 — 유지 · 전환 판단의 기준선.

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | 무료판(Developer/Community Edition)은 운영 환경에서 쓸 수 없는 비운영 전용이다 [c-man-p04]. 유료판은 등급별 라이선스이고 사용량 기반 가격도 있다 [c-man-p07]. Community Edition 사용자의 저가 유료판 이전을 위해 PDI Starter 팩을 내놓았다 [c-man-p03]. | [Statement of Direction](https://pentaho.com/statement-of-direction/) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 인프라 사용료 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 운영 인력 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | 무료판은 배치 적재만 되고 스트리밍 · 로그 기반 CDC는 유료판 기능이다 [c-man-p06]. | [Pentaho Developer Edition vs. Enterprise Edition Comparison Guide (2025)](https://pentaho.com/wp-content/uploads/2025/04/DE-vs-EE-Comparison-2025.pdf) (A) | 1 · 2025-04-01 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 이관 요구 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 관리할 구성요소 | 11.0에서 Karaf/OSGi를 빼고 빅데이터 기능을 플러그인으로 나눴다 [c-man-p11]. | [Release Notes 11.0](https://docs.pentaho.com/whats-new/release-notes-11.0) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 방식 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 운영 체계 연결 | 11.0에 OpenTelemetry 기반 관측(로그 · 트레이스 · 지표)이 들어왔다 [c-man-p08]. | [Release Notes 11.0](https://docs.pentaho.com/whats-new/release-notes-11.0) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | 무료판은 공식 지원이 없고 커뮤니티에 기댄다 [c-man-p05]. 10.2.0.6 이전 버전(9.3.x · 8.3.x 포함)에 원격 코드 실행 취약점 CVE-2025-11158(CVSS 9.1)이 있고, 10.2.0.4 이전 버전(9.3 · 8.3 포함)의 CDE 플러그인에 역직렬화 취약점 CVE-2025-9121(CVSS 8.8)이 있다 [c-man-p12][c-man-p13]. 11.0이 Java 21 · Tomcat 10을 지원한다 [c-man-p10]. | [Release Notes 11.0](https://docs.pentaho.com/whats-new/release-notes-11.0) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | 11.0이 장기 지원(LTS) 릴리스다 [c-man-p01]. 앞으로 모든 버전을 장기 지원 릴리스로 낸다 [c-man-p02]. | [Release Notes 11.0](https://docs.pentaho.com/whats-new/release-notes-11.0) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 종속성 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 방향 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | 계정 · OU 배치 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | 네트워크 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | ID · 권한 | 11.0 서버가 OIDC / OAuth 2.0을 기본 지원한다 [c-man-p09]. | [Release Notes 11.0](https://docs.pentaho.com/whats-new/release-notes-11.0) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | 태깅 · 로깅 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 분류 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 접근 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 반출 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 보존 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 데이터 정책 | 리니지 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 데이터 제공 경로 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 메타데이터 노출 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 권한 전파 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 실행 연계 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 연계 방식 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
