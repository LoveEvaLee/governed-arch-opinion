# 참조 — AI플랫폼

> 이 파일은 `facts/AI플랫폼.json`(사실표)에서 자동으로 만든다. 직접 고치지 않는다 — 고칠 것은 원장(비공개)과 사실표다. 설계: `docs/근거원장_설계.md`.

사실표 갱신: 2026-12-02 · 출처 186개 · 현재 주장 550건 · 이력(대체됨) 19건 · 충돌 0건

**읽는 법.** 칸 = 선택지 × 평가 축의 보는 항목(`rubric/평가축.md`). 요약의 [c-…]는 주장 id이고, 주장 · 원문 인용 · 출처는 사실표에서 찾는다. 판정(상 · 중 · 하)은 없다 — ③④⑤가 이 칸으로 판정한다. 「판정 상한」은 칸의 가장 좋은 근거 등급으로 코드가 계산한 값이다(`rubric/평가축.md` 「근거 등급과 판정의 상한」). 〔미정〕 칸은 공개 자료에서 근거를 찾지 못한 칸이다.

## 선택지 요약

| 선택지 | 채운 칸 | 〔미정〕 칸 | 충돌 | 출처 수 | 최근 변경 |
|---|---|---|---|---|---|
| Amazon Bedrock AgentCore | 28 / 32 | 4 | 0 | 72 | 2026-12-02 |
| Amazon Bedrock | 24 / 32 | 8 | 0 | 44 | 2026-12-02 |
| LangGraph | 21 / 32 | 11 | 0 | 17 | 2026-12-02 |
| LiteLLM 직접 운영 | 21 / 32 | 11 | 0 | 25 | 2026-12-02 |
| Vertex AI Agent Engine | 22 / 32 | 10 | 0 | 10 | 2026-12-02 |
| vLLM 직접 운영 | 20 / 32 | 12 | 0 | 18 | 2026-12-02 |

---

## Amazon Bedrock AgentCore

AWS 관리형 에이전트 실행 기반. 상태: GA — 2025-10-13 What's New(근거 1). 하위 기능마다 상태가 다르다 — Runtime V2는 2026-11-12부터 서울 포함 19개 리전에서 신규 런타임의 기본값이 됐지만 2026-09-18 · 2026-11-12 공지 모두 GA · 프리뷰 표기가 없어 〔미정〕(근거 10), Runtime Instances는 2026-11-16 서울에 추가(근거 2), 외부 도구 커넥터 콘솔은 퍼블릭 프리뷰(근거 5), AgentCore Insights는 요금 페이지에 퍼블릭 프리뷰로 표기.

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | AgentCore는 사용량 기반 과금이며 선불 약정이나 최소 요금이 없다 [c-ac-022]. | [Amazon Bedrock AgentCore Pricing](https://aws.amazon.com/bedrock/agentcore/pricing/) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 라이선스 · 구독 | Gateway API 호출은 1,000건당 $0.005, Identity 토큰·API 키 요청은 1,000건당 $0.010, Policy는 권한 요청당 $0.000025다 [c-ac-029][c-ac-033][c-ac-035]. Runtime Instances는 EC2 요금에 12% 관리 수수료가 붙고, Web Search는 2026-11-17부터 월 5,000건 무료 후 1,000건당 $7.00이다 [c-ac-028][c-ac-041][c-ac-036]. (주장 12건 중 요약 인용 6건) | [Amazon Bedrock AgentCore Pricing](https://aws.amazon.com/bedrock/agentcore/pricing/) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 인프라 사용료 | Runtime microVM v1은 vCPU-시간당 $0.0895·GB-시간당 $0.00945, v2는 vCPU-시간당 $0.1276·GB-시간당 $0.0169이고 v2에는 할인 약정 베이스라인이 있다 [c-ac-023][c-ac-024][c-ac-025][c-ac-026][c-ac-027]. 새 Runtime은 최대치가 아닌 실제 메모리 사용량으로 과금한다 [c-ac-096]. Memory 장기 저장은 레코드 1,000건당 월 $0.75, 단기는 수집 GB당 $1.00·조회 GB당 $0.20이다 [c-ac-034][c-ac-039]. (주장 10건 중 요약 인용 8건) | [Amazon Bedrock AgentCore Pricing](https://aws.amazon.com/bedrock/agentcore/pricing/) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 운영 인력 비용을 밝힌 공개 자료를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 전환 비용을 밝힌 공개 자료를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | Runtime은 빠른 콜드스타트의 실시간 상호작용, 비동기 장기 실행, 세션 격리를 제공한다 [c-ac-046]. Gateway는 Salesforce·Slack·Jira 등 1-클릭 연동을 주고, 2026-10-29부터 Step Functions 워크플로를 MCP 도구로 쓸 수 있다 [c-ac-058][c-ac-060]. Evaluations는 빌트인 평가기 15개와 커스텀 평가기를 지원한다 [c-ac-151]. (주장 7건 중 요약 인용 4건) | [What is Amazon Bedrock AgentCore?](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) (A) | 7 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | Runtime 실행 창은 최대 8시간이고 Runtime Instances 세션은 최대 14일이다 [c-ac-006][c-ac-016]. 차세대 런타임 세션은 최대 8 vCPU·메모리 32GB·이미지 10GB이며, AWS 수치로 2GB 이미지의 P75 시작이 2초 미만이다(이전 세대 29.7초) [c-ac-101][c-ac-102]. Gateway 추론 엔드포인트는 기본 모델이 제한되거나 접근 불가일 때 대체 모델로 자동 전환한다 [c-ac-166]. | [AgentCore runtime instances are now available in six more AWS Regions](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-aws-regions/) (A) | 4 · 2026-11-16 | 상 · 중 · 하 |
| 효과 | 이관 요구 | Memory는 LangGraph·LangChain·Strands·LlamaIndex와 연동되고, Gateway는 Bedrock InvokeModel API를 지원해 기존 Bedrock SDK 연동을 그대로 받는다 [c-ac-047][c-ac-167]. 기존 프로젝트는 agentcore migrate 명령으로 옮긴다 [c-ac-158]. 사례(참고)로 아이지에이웍스가 기존 LangGraph 워크플로를 유지한 채 Runtime으로 옮겼다 [c-ac-165]. (주장 5건 중 요약 인용 4건) | [What is Amazon Bedrock AgentCore?](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) (A) | 5 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 관리할 구성요소 | AgentCore 서비스는 따로 또는 함께 쓰는 모듈형이다 [c-ac-043]. 커넥터는 AWS 관리 카탈로그(GitHub·Atlassian·Stripe 등)나 공개 MCP 엔드포인트에서 고른다 [c-ac-063]. | [What is Amazon Bedrock AgentCore?](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 방식 | microVM 격리 위에서 세션 생성·회수·확장을 서비스가 맡는 관리형 운영이다 [c-ac-152]. | [AI 에이전트 샌드박스 격리 4부: AgentCore Runtime 관리형 샌드박스의 동작과 선택 기준](https://aws.amazon.com/ko/blogs/tech/aws-ai-agent-sandbox-eks-isolation-part-4/) (A) | 1 · 2026-11-03 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | Observability는 CloudWatch 대시보드 기반이고 OTEL 호환으로 외부 관측 도구와 연동된다 [c-ac-008]. Okta 판정을 포함한 허용·거부를 CloudWatch에서 한곳에 보며, 세션·트레이스·스팬별 추정 비용 가시성은 프리뷰다 [c-ac-146][c-ac-112]. | [AgentCore, 에이전트·플릿 단위 비용 가시성과 저가형 평가 추가](https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/) (A) | 3 · 2026-12-01 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | Runtime Instances는 프로비저닝·패치·확장·수명주기 관리를 AgentCore가 맡는다 [c-ac-015]. 기존 런타임은 직접 옮기기 전까지 현행 버전(V1)에 남는다 [c-ac-103]. Evaluations 위의 평가 프레임워크로 첫 커밋부터 프로덕션까지 품질 회귀를 잡는 방법이 공개돼 있다 [c-ac-174]. | [AgentCore runtime instances are now available in six more AWS Regions](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-aws-regions/) (A) | 3 · 2026-11-16 | 상 · 중 · 하 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | AgentCore는 2025-10-13 GA됐고 Web Search API·Web Answer·플릿뷰도 GA다 [c-ac-001][c-ac-140][c-ac-150][c-ac-105]. 반면 Runtime V2 공지에는 GA 표기가 없고 harness 외부 도구 연결 콘솔은 2026-11-29 프리뷰다 [c-ac-098][c-ac-062]. 사례(참고)로 Bayer Crop Science가 22개, KTern.AI가 20개 이상 에이전트를 프로덕션 운영한다 [c-ac-168][c-ac-094]. (주장 22건 중 요약 인용 8건) | [AWS Agent Registry, 플릿뷰로 전사 에이전트 거버넌스 추가](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-agent-registry-fleet-view-governance/) (A) | 21 · 2026-12-01 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | AgentCore CLI 1.0(@aws/agentcore 1.0.0)이 GA됐다 [c-ac-157]. 참고 자료(사례 출처)에 따르면 기존 Python 기반 Starter Toolkit은 레거시로 전환됐다 [c-ac-122]. | [AgentCore CLI 1.0 GA](https://aws.amazon.com/about-aws/whats-new/2026/10/amazon-bedrock-agentcore-cli-version-1-0-available/) (A) | 2 · 2026-11-22 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | Runtime은 CrewAI·LangGraph·Google ADK·OpenAI Agents SDK·Strands 등 오픈소스 프레임워크와 동작한다 [c-ac-044]. harness는 Apache 2.0 오픈소스 Strands harness 기반으로 바뀐다 [c-ac-125]. 참조 아키텍처는 계층 경계 계약으로 나머지 스택을 다시 설계하지 않고 기술을 바꾸게 한다 [c-ac-144]. | [What is Amazon Bedrock AgentCore?](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 방향 | 2026-11-12부터 새로 만드는 런타임은 차세대 런타임이 기본값이다 [c-ac-099]. | [The next generation AgentCore runtime is now the default](https://aws.amazon.com/about-aws/whats-new/2026/11/new-agentcore-runtime-default/) (A) | 1 · 2026-11-12 | 상 · 중 · 하 |
| 커스터마이징 | 계정 · OU 배치 | Agent Registry 플릿뷰가 AWS 조직 전체의 에이전트를 위험 신호·원클릭 격리와 함께 한 화면에 보여준다 [c-ac-104]. Registry 자동 갱신은 멀티·단일 계정을 모두 지원하고, Organizations·IAM Identity Center로 경계를 두는 멀티 계정 에이전트 플랫폼 아키텍처가 공개돼 있다 [c-ac-138][c-ac-162]. | [AWS Agent Registry, 플릿뷰로 전사 에이전트 거버넌스 추가](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-agent-registry-fleet-view-governance/) (A) | 3 · 2026-12-01 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | GA부터 모든 AgentCore 서비스가 VPC·PrivateLink를 지원하고 서울 AZ apne2-az1~3에서 VPC 연결이 된다 [c-ac-003][c-ac-077]. VPC 연결 시 고객 VPC에 ENI를 만들고, 인터넷 경로 없는 VPC에 런타임을 둘 수 있다 [c-ac-075][c-ac-110]. TLS 1.2 이상이 필수이고 프라이빗 CA에는 VPC Lattice가 필요하다 [c-ac-087][c-ac-073]. (주장 11건 중 요약 인용 6건) | [Configure AgentCore Runtime and tools for VPC](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-vpc.html) (A) | 9 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | Identity는 Cognito·Okta·Entra ID·Auth0 등 기존 IdP와 호환되고, 에이전트마다 고유 ARN의 워크로드 아이덴티티가 부여된다 [c-ac-048][c-ac-065]. Gateway가 인바운드·아웃바운드 인증을 함께 관리하며 2026-11-13부터 OAuth 2.0 인가 서버 디스커버리 URL을 받는다 [c-ac-059][c-ac-071]. AWS IAM의 검증 가능한 에이전트 아이덴티티는 프리뷰다 [c-ac-117]. (주장 10건 중 요약 인용 5건) | [What is Amazon Bedrock AgentCore?](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) (A) | 8 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | Policy의 타사 가드레일 연동(Lakera Guard·Netskope·Rubrik·SentinelOne·Zscaler)이 GA됐고, 집행이 에이전트 코드 밖에서 일어나 에이전트가 우회하지 못한다 [c-ac-114][c-ac-115][c-ac-116]. 문제 에이전트는 원클릭·API로 격리한다 [c-ac-106]. Runtime의 Strands Box는 파일 경로·명령·HTTP 요청·MCP 도구 호출을 정책으로 검사한다 [c-ac-108]. (주장 8건 중 요약 인용 5건) | [AWS Agent Registry, 플릿뷰로 전사 에이전트 거버넌스 추가](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-agent-registry-fleet-view-governance/) (A) | 6 · 2026-12-01 | 상 · 중 · 하 |
| 커스터마이징 | 태깅 · 로깅 | GA부터 모든 AgentCore 서비스가 CloudFormation과 리소스 태깅을 지원한다 [c-ac-004]. Strands Box는 모든 허용·거부 판정을 CloudWatch Logs에 남긴다 [c-ac-111]. | [AgentCore 런타임, Strands Box 오픈소스 샌드박스·정책 엔진 지원](https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-runtime-strands-box/) (A) | 2 · 2026-12-01 | 상 · 중 · 하 |
| 데이터 정책 | 분류 | Agent Registry 레코드에 데이터 분류·팀 소유·검토 상태 같은 커스텀 메타데이터를 붙이고 관리자 스키마로 검증한다 [c-ac-175][c-ac-133]. Gateway에 Skyflow 인터셉터를 붙이면 도구에 닿기 전 데이터를 비식별화하고 결과를 읽기 전 복원한다 [c-ac-127]. | [Skyflow + AgentCore Gateway로 에이전트 도구 호출의 민감정보 비식별화](https://aws.amazon.com/blogs/machine-learning/protect-agent-tool-calls-with-skyflow-and-amazon-bedrock-agentcore-gateway/) (A) | 3 · 2026-11-19 | 상 · 중 · 하 |
| 데이터 정책 | 접근 | 토큰 보관소 자격증명과 Gateway 데이터는 고객 관리형 또는 서비스 관리형 KMS 키로 암호화된다 [c-ac-066][c-ac-085]. VPC 엔드포인트 정책은 IAM 주체로만 호출자를 제한하며, OAuth 요청을 통과시키려면 Principal을 *로 둬야 한다 [c-ac-080][c-ac-081]. 에이전트 아이덴티티는 IAM 정책에서 참조하고 CloudTrail로 감사한다 [c-ac-118]. (주장 11건 중 요약 인용 5건) | [Features of AgentCore Identity](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/key-features-and-benefits.html) (A) | 9 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | 서울은 Runtime microVM·Memory·Gateway·Identity·Policy·Evaluations 등을 지원하나 Agent Registry·Web Search Tool·payments는 지원하지 않는다(2026-10-11 매트릭스) [c-ac-010][c-ac-011][c-ac-012][c-ac-013]. Memory·Policy·Evaluations의 교차 리전 추론에서 입력·출력이 원 리전 밖으로 갈 수 있고, 서울발 Evaluations는 전 세계 상용 리전으로 라우팅되며 로그에 추론 리전이 남지 않는다 [c-ac-088][c-ac-089][c-ac-090]. (주장 21건 중 요약 인용 7건) | [Configure AgentCore Runtime and tools for VPC](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-vpc.html) (A) | 13 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | Memory 단기 이벤트 보존 기간 상한이 1년에서 10년으로 늘었다 [c-ac-130]. 보존 기간은 메모리 리소스에 설정하며 기존 이벤트는 원래 보존 기간을 유지한다 [c-ac-131]. | [AgentCore Memory, 단기 메모리 보존기간 최대 10년으로 확장](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-bedrock-agentcore-memory-10-year-retention) (A) | 1 · 2026-11-17 | 상 · 중 · 하 |
| 데이터 정책 | 리니지 | 〔미정〕 — Registry는 에이전트·도구 카탈로그일 뿐 데이터 리니지·데이터 카탈로그 연결 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 데이터 제공 경로 | Gateway 도구 입력 형식은 OpenAPI·Smithy·Lambda다 [c-ac-056]. | [Amazon Bedrock AgentCore Gateway](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 메타데이터 노출 | Agent Registry는 에이전트·MCP 서버·도구·스킬의 중앙 카탈로그이고 커스텀 메타데이터 스키마가 생겼다 [c-ac-049][c-ac-132]. Gateway는 연결된 모든 MCP 대상의 도구를 하나의 tools/list로 내주고 시맨틱 도구 검색을 지원한다 [c-ac-052][c-ac-053]. MCP 서버 도구가 바뀌면 Registry 레코드도 갱신해야 한다 [c-ac-139]. (주장 7건 중 요약 인용 5건) | [What is Amazon Bedrock AgentCore?](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) (A) | 6 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 권한 전파 | OAuth 2.0 client credentials와 authorization code 흐름, 사용자 대신 동작하는 impersonation을 지원한다 [c-ac-067][c-ac-068]. 허용된 요청에는 Gateway가 Identity의 도구 자격증명을 붙여 에이전트가 자격증명을 들고 있지 않는다 [c-ac-109]. AgentCore Policy가 Okta 위임 scope를 묶는 Cedar 정책으로 도구별 권한을 평가한다 [c-ac-145]. (주장 7건 중 요약 인용 4건) | [Supported targets for Amazon Bedrock AgentCore gateways](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-supported-targets.html) (A) | 5 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | Gateway 대상은 MCP·HTTP·추론 세 범주다 [c-ac-054]. Step Functions 대상에서는 에이전트가 실행 시점과 입력만 정하고 단계는 정의된 순서로 실행된다 [c-ac-061]. 사례(참고)로 KTern.AI가 Gateway의 MCP 계층으로 SAP API·고객 ERP에 연결한다 [c-ac-093]. (주장 4건 중 요약 인용 3건) | [Supported targets for Amazon Bedrock AgentCore gateways](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-supported-targets.html) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | Runtime은 MCP·A2A를 지원하고 Gateway는 기존 MCP 서버 연결을 지원한다 [c-ac-045][c-ac-007]. Gateway의 MCP 대상은 집계 모드로 하나의 MCP 서버처럼 동작하고, 패스스루 대상으로 A2A를 포함한 다른 에이전트·HTTP 서비스를 받는다 [c-ac-051][c-ac-057]. 사례(참고)로 한국일보는 외부 MCP 서버를 포함한 타깃 9개를 하나의 MCP 엔드포인트로 통합했다 [c-ac-129]. (주장 7건 중 요약 인용 5건) | [What is Amazon Bedrock AgentCore?](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) (A) | 6 · 2026-12-02 | 상 · 중 · 하 |

---

## Amazon Bedrock

모델 접근 + Knowledge Bases + Guardrails — AWS 관리형 모델 접근 · RAG · 안전 장치 층(AgentCore는 별도 선택지). 상태: Bedrock Managed Knowledge Base는 2026-06-17 GA(https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-bedrock-managed-knowledge-base/ — 버지니아 · 오리건 · GovCloud(US-West) · 시드니 · 도쿄 · 더블린 · 프랑크푸르트 · 런던, 서울 없음). 지원 종료 예고 1건 — 2026-09-30부터 customer-managed KB에 Confluence · SharePoint · Salesforce · Web Crawler 커넥터 신규 생성 불가(근거 7). 모델 접근 · Guardrails 본체의 GA 명시 페이지는 열지 않음 〔미정〕.

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 인프라 사용료 | 온디맨드 Flex 티어는 Standard보다 50% 싸고 Priority 티어는 75% 비싸며 [c-br-003][c-br-004], Global 교차 리전 추론은 약 10% 저렴하다 [c-br-017]. Managed KB는 인덱스 저장 GB당 월 $5, 표준 검색 1,000회당 $1이고 관리형 파서 · 임베딩 · 리랭커는 추가 요금이 없다 [c-br-011][c-br-012][c-br-014]. Guardrails 콘텐츠 필터는 1,000 텍스트 유닛당 $0.15, 민감정보 필터는 $0.10이다 [c-br-007][c-br-008]. (주장 21건 중 요약 인용 8건) | [Amazon Bedrock Pricing](https://aws.amazon.com/bedrock/pricing/) (A) | 8 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | Managed KB 네이티브 커넥터는 7개인데 Customer-managed KB는 S3 · Custom뿐이다 [c-br-040][c-br-041]. Managed KB는 에이전틱 검색으로 CSV · XLSX · XLS 표를 조회 · 계산하고 [c-br-094], 사용자 정의 임베딩은 float32 · 1024차원 모델이어야 한다 [c-br-045]. 모든 Claude 모델이 구조화 출력(JSON 응답)을 지원한다 [c-br-114]. (주장 10건 중 요약 인용 5건) | [Build a managed knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html) (A) | 7 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | 추론 프로파일(교차 리전 추론)은 Provisioned Throughput을 지원하지 않는다 [c-br-023]. 런타임 지연 · 가용성 SLA 수치는 공개 자료에서 찾지 못했다. | [Route model inference requests across AWS Regions with cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 이관 요구 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 관리할 구성요소 | Customer-managed KB를 고르면 벡터 DB를 고객이 프로비저닝하고 유지한다 [c-br-046]. | [Build a managed knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 방식 | Managed KB는 수집 · 저장 · 인덱싱 · 검색 인프라를 Bedrock이 맡는다 [c-br-038]. BMA는 실행 루프를 BMA 안에서 돌리고 명령 · 도구는 고객 계정의 실행 환경에서 실행한다 [c-br-101]. | [Build a managed knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | AWS Billing의 AI Cost Dashboard가 계정 · 리전 · 서비스 · 모델 · IAM 주체별 AI 지출을 무료로 보여 준다 [c-br-079]. GuardDuty가 CloudTrail을 분석해 가드레일 제거 같은 의심 활동을 탐지하고 [c-br-065], 스트리밍 호출이 끝나면 토큰 수를 담은 이벤트가 따로 기록된다 [c-br-064]. (주장 4건 중 요약 인용 3건) | [Monitor Amazon Bedrock API calls using CloudTrail](https://docs.aws.amazon.com/bedrock/latest/userguide/logging-using-cloudtrail.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | 〔미정〕 — 업그레이드 · 패치 부담(모델 버전 수명 주기 · 지원 종료 정책) 근거 없음 | — | 0 | 〔미정〕 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | Managed KB는 2026-06-17 GA됐고 [c-br-001], Claude Managed Agents와 Bedrock Gateway는 아직 프리뷰다 [c-br-077][c-br-081]. 2026-09-30부터 customer-managed KB에 Confluence · SharePoint 같은 커넥터를 새로 만들 수 없다 [c-br-054]. 사례(참고)로 GS에너지 · CJ올리브네트웍스 · Airbnb가 Bedrock 앞에 LLM 게이트웨이를 두고 운영한다 [c-br-092][c-br-105][c-br-090]. (주장 19건 중 요약 인용 7건) | [Claude Managed Agents, Bedrock에서 프리뷰 제공 — Anthropic이 운영하는 관리형 에이전트](https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/) (A) | 17 · 2026-12-01 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | OpenAI Codex가 지원되는 OpenAI 모델로 Bedrock을 추론 백엔드로 쓸 수 있다 [c-br-099]. | [Amazon Bedrock에서 OpenAI Codex 도입 — 거버넌스·비용 결정 가이드](https://aws.amazon.com/blogs/machine-learning/openai-codex-on-amazon-bedrock/) (A) | 1 · 2026-11-11 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | Customer-managed KB는 OpenSearch · S3 Vectors · Aurora PostgreSQL · Neptune Analytics 외에 Pinecone · Redis Enterprise Cloud · MongoDB Atlas 같은 타사 벡터 저장소도 쓸 수 있다 [c-br-047]. | [Prerequisites for using a vector store you created for a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup.html) (A) | 1 · 2026-10-11 | 상 · 중 · 하 |
| 동향 적합성 | 방향 | AWS는 해당 커넥터가 필요한 앱에 Managed KB를 권장한다 [c-br-055]. | [Connect a data source to your knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/data-source-connectors.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 계정 · OU 배치 | Aurora 클러스터를 벡터 저장소로 쓰면 KB와 같은 AWS 계정에 있어야 한다 [c-br-050]. | [Prerequisites for using a vector store you created for a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | OpenSearch Serverless 컬렉션과 MongoDB Atlas는 PrivateLink로 비공개 접근을 구성할 수 있다 [c-br-048][c-br-052]. 반면 OpenSearch Managed 도메인은 VPC 뒤에 두면 KB에서 쓸 수 없어 공개 접근이 필요하다 [c-br-049]. | [Prerequisites for using a vector store you created for a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | Bedrock Gateway는 Okta · Microsoft Entra ID 같은 IdP나 IAM에 연결해 사용자 · 그룹별 모델 접근을 통제한다 [c-br-082]. 타사 벡터 저장소 자격 증명은 Secrets Manager 비밀로 전달한다 [c-br-051]. | [Prerequisites for using a vector store you created for a knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | SCP 조건 키로 설정 가능한 데이터 보존 모드를 조직 전체에서 제한할 수 있고 [c-br-029], 교차 리전 추론을 쓰면 SCP가 목적지 리전을 허용해야 한다 [c-br-022]. 비용은 Bedrock Gateway 금액 한도 [c-br-083]와 Budgets 액션의 Deny IAM 정책 [c-br-098]으로 막지만, AI 예산의 신규 지출 차단은 출시 시점에 Bedrock 계정 단위만 된다 [c-br-080]. (주장 8건 중 요약 인용 5건) | [Route model inference requests across AWS Regions with cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) (A) | 8 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 태깅 · 로깅 | InvokeModel · Converse 호출은 관리 이벤트로 기본 기록되고 [c-br-059], IAM 주체 귀속 정보가 자동 기록돼 CUR 2.0 · Cost Explorer로 주체별 비용을 본다 [c-br-097]. 가드레일 리소스에도 태그를 붙일 수 있다 [c-br-037]. | [Remove PII from conversations by using sensitive information filters](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-sensitive-filters.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 분류 | 민감정보 필터는 ML 탐지에 내장 PII 유형과 사용자 정의 정규식을 더해 막거나 가리지만 [c-br-031], 내장 유형에 한국 고유 식별자가 없고 정규식은 lookaround를 지원하지 않는다 [c-br-036][c-br-035]. 도구 호출 인자 · 결과 · 정의 안의 PII는 검사하지 않으며 [c-br-032], 모델 호출 로그 input 필드와 trace의 match 필드에는 원래 PII가 남는다 [c-br-033][c-br-034]. (주장 7건 중 요약 인용 6건) | [Remove PII from conversations by using sensitive information filters](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-sensitive-filters.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 접근 | Managed KB는 IAM Identity Center · SAML 연동 ID로 ACL 인식 검색을 지원한다 [c-br-044]. KB 검색과 ApplyGuardrail은 데이터 이벤트라 따로 켜야 CloudTrail에 남고 [c-br-060][c-br-061], 교차 리전 요청은 원본 리전 CloudTrail의 inferenceRegion 필드에 실제 처리 리전이 기록된다 [c-br-021]. (주장 5건 중 요약 인용 4건) | [Route model inference requests across AWS Regions with cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | Geographic 교차 리전 추론은 지리 경계 안에서만 처리하지만 Global은 전 세계 지원 상용 리전 어디로든 보내며, 계정에서 켜지 않은 리전으로도 요청이 갈 수 있다 [c-br-015][c-br-016][c-br-019]. Managed KB 출시 리전에 서울은 없다 [c-br-002]. 어느 보존 모드에서도 내용을 모델 제공자와 공유하지 않는다 [c-br-026]. (주장 10건 중 요약 인용 5건) | [Route model inference requests across AWS Regions with cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) (A) | 7 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | 보존 모드는 none(ZDR) · default · aws_review · provider_data_share(레거시)이고 리전마다 계정 또는 프로젝트 단위로 API · SDK로만 설정한다 [c-br-025][c-br-024][c-br-030]. aws_review 모델은 AWS 경계 안에 최대 30일 보존되고 [c-br-027], CRIS를 쓰면 보존 데이터는 처리된 목적지 리전에 저장된다 [c-br-028]. (주장 6건 중 요약 인용 5건) | [Data retention](https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 리니지 | OpenSearch Service와 Bedrock으로 멀티에이전트 파이프라인에 임베딩 · 출처(provenance) · PII 탐지를 심어 공격 경로를 추적하는 방법이 공개됐다 [c-br-116]. 리니지 · 카탈로그 연결 방식의 근거는 아직 없다. | [Amazon OpenSearch Service로 멀티에이전트 파이프라인의 보안 위협 추적](https://aws.amazon.com/blogs/big-data/trace-security-threats-in-multi-agent-pipelines-with-amazon-opensearch-service/) (A) | 1 · 2026-10-19 | 상 · 중 · 하 |
| AI 인프라 적합성 | 데이터 제공 경로 | 에이전틱 검색은 Managed KB만 지원한다 [c-br-042]. Managed KB는 AgentCore Memory를 검색 원천으로 함께 쓸 수 있고 [c-br-093], Aurora ML로 SQL에서 Bedrock 모델을 불러 데이터 이동 없이 임베딩을 만든다 [c-br-091]. | [Build a managed knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 메타데이터 노출 | 〔미정〕 — 메타데이터 · 스키마 노출 방식 근거 없음 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 권한 전파 | 도구 호출에는 모델을 호출한 앱과 같은 IAM 역할 · 정책이 쓰이고 [c-br-068], AgentCore Gateway 연동은 IAM 인증 게이트웨이만 지원한다 [c-br-069]. | [Server-side tool use](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use-server-side.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | Bedrock이 MCP를 구현한 Lambda를 호출해 도구를 찾고 실행하며 [c-br-067], require_approval 값은 never만 허용된다 [c-br-070]. | [Server-side tool use](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use-server-side.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | Responses API의 서버 측 도구는 원격 MCP 서버 기능으로 Bedrock이 MCP 클라이언트 역할을 하며 [c-br-066], Responses API를 지원하는 모델에서 쓸 수 있다 [c-br-072]. 이전에는 일부 GPT OSS 모델에서만 지원됐다. AgentCore Gateway 연동은 Managed KB만 지원한다 [c-br-043]. | [Build a managed knowledge base](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |

---

## LangGraph

오픈소스 프레임워크 + LangChain사 관리형(LangSmith Deployment). 종류: 직접 운영(OSS 프레임워크 · Standalone Agent Server) · 타사 관리형(LangSmith Deployment Cloud, Hybrid · Self-Hosted는 Enterprise). 상태: OSS GA — langgraph 1.0.0 2025-10-17, 분류자 "5 - Production/Stable"(https://pypi.org/project/langgraph/#history). LangSmith Deployment는 GA 표기를 찾지 못해 〔미정〕. MCP 클라이언트 `langchain.mcp`는 베타(근거 6). 이름 변경: 요금 · 문서는 "LangGraph Platform" 대신 "LangSmith Deployment", 서버 런타임은 "Agent Server".

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 구축 · 이관 비용 근거 없음 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | OSS 코어는 MIT라 라이선스료가 없다 [c-lg-07]. 관리형은 Developer 석당 월 $0(1석) [c-lg-17], Plus 석당 월 $39 [c-lg-18]이고, 셀프호스팅은 Enterprise 플랜과 라이선스 키가 있어야 한다 [c-lg-25]. | [Pricing](https://www.langchain.com/pricing) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 인프라 사용료 | 추가 배포는 LSU 종량제(LSU당 $1.00)다 [c-lg-19]. 런타임 컴퓨트는 vCPU-시간당 0.0675 LSU [c-lg-20], DB 컴퓨트는 vCPU-시간당 0.177 LSU다 [c-lg-21]. | [Pricing](https://www.langchain.com/pricing) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 운영 인원 규모 공개 자료 없음 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 전환 비용 근거 없음 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | 오래된 재개 응답을 거부하는 엄격 재개 모드와 interrupt별 고유 id가 1.2.20에 들어왔고 [c-lg-11], langgraph-sdk 0.4.9에 스레드 우선순위 설정이 생겼다 [c-lg-13]. | [langgraph 1.2.20 릴리스](https://github.com/langchain-ai/langgraph/releases/tag/1.2.20) (A) | 2 · 2026-11-05 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | 체크포인터가 대화 연속성 · human-in-the-loop · time travel · 장애 내성을 받친다 [c-lg-30]. 처리량 · 지연 수치와 가용성 SLA는 공개 자료에 없다. | [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 이관 요구 | 〔미정〕 — 다른 프레임워크에서 옮기는 공식 경로 없음 | — | 0 | 〔미정〕 |
| 효율 | 관리할 구성요소 | 가장 가벼운 Standalone도 Agent Server 컨테이너(API + 큐 워커)와 고객이 운영하는 PostgreSQL · Redis가 필요하다 [c-lg-26]. | [Self-hosted deployment overview](https://docs.langchain.com/langsmith/deploy-to-self-hosted-overview) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 방식 | 셀프호스팅은 전체 · Hybrid · Standalone 세 토폴로지 중 고른다 [c-lg-24]. langgraph-cli 0.4.37부터 deploy 기본값은 serverless다 [c-lg-14]. | [Self-hosted deployment overview](https://docs.langchain.com/langsmith/deploy-to-self-hosted-overview) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | Agent Server 메트릭을 Prometheus · Datadog으로 내보낸다 [c-lg-28]. | [Self-hosted deployment overview](https://docs.langchain.com/langsmith/deploy-to-self-hosted-overview) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | 셀프호스팅이면 업그레이드 · 확장 · 백업을 고객이 맡는다 [c-lg-27]. 1.2.21처럼 의존성 보안 수정이 릴리스로 나오므로 직접 운영 시 따라가야 한다 [c-lg-12]. | [Self-hosted deployment overview](https://docs.langchain.com/langsmith/deploy-to-self-hosted-overview) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | OSS langgraph 1.0.0이 2025-10-17 정식 출시(GA)됐다 [c-lg-01]. 관리형 LangSmith Deployment의 GA 표기는 찾지 못했다. | [langgraph 릴리스 이력](https://pypi.org/project/langgraph/#history) (A) | 1 · 2025-10-17 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | 코어 최신 릴리스는 1.2.21(2026-11-12)이고 [c-lg-10], GitHub 스타 45.7k · 포크 7.9k다 [c-lg-04][c-lg-05]. | [langchain-ai/langgraph 저장소](https://github.com/langchain-ai/langgraph) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | 코어는 MIT 공개 코드다 [c-lg-06]. MCP 클라이언트는 옛 langchain-mcp-adapters에서 옮기는 이관 문서가 있다 [c-lg-35]. | [MCP](https://docs.langchain.com/oss/python/langchain/mcp) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 방향 | 〔미정〕 — 지원 종료 계획 · 로드맵 공식 근거 없음 | — | 0 | 〔미정〕 |
| 커스터마이징 | 계정 · OU 배치 | 모든 조직 · 워크스페이스 역할과 커스텀 역할은 Enterprise에서만 쓴다 [c-lg-41]. | [Role-based access control](https://docs.langchain.com/langsmith/rbac) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | Hybrid는 에이전트 워크로드와 고객 데이터를 고객 VPC 안에 둔다 [c-lg-29]. langgraph-cli 0.4.44부터 API 키만으로 BYOC 데이터 플레인에 배포한다 [c-lg-15]. | [Self-hosted deployment overview](https://docs.langchain.com/langsmith/deploy-to-self-hosted-overview) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | LangSmith 배포의 기본 인증은 x-api-key 헤더의 API 키다 [c-lg-37]. 커스텀 SSO · ABAC · RBAC는 Enterprise 플랜에 있고 [c-lg-23], SCIM 그룹 · SSO Groups Sync로 역할을 자동 부여한다 [c-lg-39]. | [Pricing](https://www.langchain.com/pricing) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 커스터마이징 | 태깅 · 로깅 | 〔미정〕 — 태깅 · 중앙 로깅 전송 방식 근거 없음 | — | 0 | 〔미정〕 |
| 데이터 정책 | 분류 | 트레이스 입력 · 출력을 환경 변수로 통째로 숨기거나 [c-lg-46] SDK anonymizer로 API 키 · 토큰 · 자격 증명 같은 비밀값을 가린다 [c-lg-47]. 앱 쪽에서 하는 마스킹이고 서버 측 자동 분류는 아니다. | [Mask inputs and outputs](https://docs.langchain.com/langsmith/mask-inputs-outputs) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 접근 | 셀프호스팅은 기본 인증이 없어 직접 구현해야 하고 [c-lg-38], 감사 로그 열람은 Enterprise 기능이다 [c-lg-40]. | [Authentication & access control](https://docs.langchain.com/langsmith/auth) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | Cloud · Hybrid의 데이터는 LangChain 클라우드(US 또는 EU)에, Self-Hosted는 고객 VPC에 둔다 [c-lg-22]. | [Pricing](https://www.langchain.com/pricing) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | 트레이스 기본 보존은 14일, SaaS 확장 보존 상한은 180일이다(2026-10-11 확인값) [c-lg-42][c-lg-43]. 보존 정책은 조직 · 워크스페이스 두 수준에서 정하고 [c-lg-45], 삭제 API는 요청당 트레이스 1000건까지다 [c-lg-44]. checkpoint-postgres 3.2.0에는 체크포인트 prune이 추가됐다 [c-lg-16]. | [Data purging for compliance](https://docs.langchain.com/langsmith/data-purging-compliance) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 리니지 | 〔미정〕 — 리니지 · 카탈로그 연결 근거 없음 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 데이터 제공 경로 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 메타데이터 노출 | 〔미정〕 — 메타데이터 · 스키마 노출 근거 없음 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 권한 전파 | 인증은 @auth.authenticate, 리소스 · 액션 단위 인가는 @auth.on 핸들러로 직접 구현한다 [c-lg-36]. | [Authentication & access control](https://docs.langchain.com/langsmith/auth) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | /mcp는 세션을 쓰지 않고 요청마다 독립적으로 처리한다 [c-lg-33]. | [MCP endpoint in Agent Server](https://docs.langchain.com/langsmith/server-mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | Agent Server는 /mcp(Streamable HTTP)로 에이전트를 MCP 도구로 노출하고 [c-lg-31] MCP 2024-11-05부터 2026-07-28 개정판까지 지원한다 [c-lg-32]. 클라이언트 langchain.mcp는 langchain[mcp]>=1.4.0의 베타다 [c-lg-34]. | [MCP endpoint in Agent Server](https://docs.langchain.com/langsmith/server-mcp) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |

---

## LiteLLM 직접 운영

오픈소스 LLM 게이트웨이 · 프록시(여러 모델 제공사를 하나의 API로, 라우팅 · 키 관리 · 예산 · 로깅). 종류: 직접 운영 — MIT 코어를 자체 호스팅, Enterprise 기능은 같은 이미지에 라이선스 키로 켬(근거 1). 상태: 〔미정〕 — 안정판을 정기 릴리스(v1.107.0-rc.4 공지 2026-11-14 기준 현행 안정판 1.109.1)하고, 따로 LTS 라인(1.108.x, `lts` 이미지 태그가 최신 LTS 패치를 가리킴, 최신 1.108.19 2026-11-26)을 운영(근거 10). "GA" 표기 · 지원 종료 예고 · LTS 지원 기간은 공식 근거에서 찾지 못함.

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | 오픈소스 자체 호스팅판에 가상 키, 예산 · 레이트 리밋, 지출 추적, 가드레일, MCP 게이트웨이가 들어 있다 [c-g3-003]. SSO · SCIM, 감사 로그, 멀티 리전 등은 Enterprise 라이선스 키를 넣어야 열리고 [c-g3-004], enterprise/ 디렉터리 코드는 별도 라이선스를 따른다 [c-g3-002]. Enterprise 가격은 비공개 견적이며 30일 무료 체험이 있다 [c-g3-005][c-g3-006]. | [LICENSE](https://raw.githubusercontent.com/BerriAI/litellm/main/LICENSE) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 인프라 사용료 | 게이트웨이가 모델 제공사 호출 전에 예산을 판정해 초과 요청에는 토큰 · 비용이 생기지 않는다 [c-g3-048]. 키에 한도가 없으면 소유자의 tpm · rpm 한도와 예산이 적용되고 [c-g3-017], 지출은 키 · 사용자 단위로 조회한다 [c-g3-018]. 사례(참고)로 F&F는 예산 초과 차단 · 사용량 집계에 이 네이티브 기능을 그대로 쓴다 [c-g3-094]. | [Virtual Keys](https://docs.litellm.ai/docs/proxy/virtual_keys) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 운영 인력 규모 근거 없음 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 전환 비용 근거 없음 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 비기능 요구 | Redis가 없으면 레이트 리밋 · 예산이 프로세스별로 따로 계산된다 [c-g3-015]. 처리량 · 지연 · 가용성의 공식 SLA는 공개 자료에 없다. | [Deploy LiteLLM](https://docs.litellm.ai/docs/proxy/deploy) (A) | 1 · 2026-10-11 | 상 · 중 · 하 |
| 효과 | 이관 요구 | 〔미정〕 — 기존 SDK · 직접 호출 코드를 게이트웨이로 옮기는 공식 절차 없음 | — | 0 | 〔미정〕 |
| 효율 | 관리할 구성요소 | 프로덕션 구성은 무상태 프록시 2개 이상, 필수 PostgreSQL, 인스턴스 2개 이상이면 필수인 Redis, 마이그레이션 잡이다 [c-g3-013]. v1.109.0부터 Lens는 별도 Helm 차트로 배포한다 [c-g3-080]. | [v1.109.0 릴리스](https://github.com/BerriAI/litellm/releases/tag/v1.109.0) (A) | 2 · 2026-11-11 | 상 · 중 · 하 |
| 효율 | 운영 방식 | Kubernetes에는 Helm, AWS · GCP에는 Terraform으로 배포하는 공식 가이드가 있고 [c-g3-014], Enterprise와 오픈소스는 같은 이미지 · 같은 버전 번호를 쓴다 [c-g3-010]. 사례(참고)로 F&F는 LiteLLM proxy를 Amazon EKS에 올려 모든 LLM 호출의 단일 관문으로 쓴다 [c-g3-093]. | [Enterprise](https://docs.litellm.ai/docs/enterprise) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | 프록시 입출력 로그를 Langfuse, OpenTelemetry, S3 등 저장소, SQS 등으로 보낸다 [c-g3-021]. AWS 샘플 구성은 로그를 CloudWatch 로그 그룹(30일 보존), 지표를 Container Insights로 모은다 [c-g3-041]. 사례(참고)로 F&F는 모든 구성 요소를 Terraform과 GitOps(Argo CD)로 관리한다 [c-g3-095]. | [Logging](https://docs.litellm.ai/docs/proxy/logging) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | v1.109.0은 폴백 대상 · 캐시 백엔드 · rpm 상한 설정 변경을 요구했고 [c-g3-076][c-g3-077][c-g3-078], 1.108.15(LTS)부터는 배포마다 키를 지정하지 않으면 401을 받는다 [c-g3-016]. 서명 키가 commit e82a3c6의 새 cosign 키로 바뀌어 이전 키를 고정한 검증 스크립트 · CI · admission policy를 갱신해야 한다 [c-g3-060][c-g3-061]. (주장 15건 중 요약 인용 6건) | [1.108.19 (LTS) 릴리스](https://github.com/BerriAI/litellm/releases/tag/v1.108.19) (A) | 9 · 2026-11-26 | 상 · 중 · 하 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | 최근 안정판 마이너 4개 라인 지원 정책은 LTS 시범 기간 동안 중단돼 있고, 대신 lts 이미지 태그가 최신 LTS를 가리키는 LTS 라인을 따로 운영한다 [c-g3-011][c-g3-012][c-g3-081]. 2026-03-24 PyPI 배포본 1.82.7 · 1.82.8이 침해됐고 [c-g3-049], 2026년 9월 한 달 보안 수정은 52건이었다 [c-g3-057]. 사례(참고)로 F&F가 Amazon Bedrock 위 LiteLLM 게이트웨이를 직접 운영한다 [c-g3-092]. (주장 12건 중 요약 인용 6건) | [Enterprise](https://docs.litellm.ai/docs/enterprise) (A) | 9 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | GitHub 스타 64.3k · 포크 13.7k · 커밋 58,275건이다 [c-g3-067][c-g3-068][c-g3-069]. 정기 안정판은 매주 마이너 버전을 올리며 v1.112.0(2026-12-01)이 Latest이고, LTS는 1.108.22(2026-12-02)가 최신이다 [c-g3-071][c-g3-084][c-g3-083]. (주장 7건 중 요약 인용 6건) | [BerriAI/litellm 저장소](https://github.com/BerriAI/litellm) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | enterprise/ 디렉터리 밖의 코드는 MIT 라이선스다 [c-g3-001]. | [LICENSE](https://raw.githubusercontent.com/BerriAI/litellm/main/LICENSE) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 방향 | 2026-12-01까지 chat completions · messages · responses를 순수 Rust 서버로 옮기는 것이 목표였고 공지 시점 진척은 5%였다 [c-g3-059]. 로드맵의 가장 큰 축은 LiteLLM Agent Platform(템플릿 · 스킬 · 프로젝트)이다 [c-g3-073]. | [September Townhall Updates](https://docs.litellm.ai/blog/september-townhall-updates) (A) | 2 · 2026-09-24 | 상 · 중 · 하 |
| 커스터마이징 | 계정 · OU 배치 | aws_role_name에 STS AssumeRole 대상 역할 ARN을 지정해 다른 역할 · 계정의 Bedrock을 호출한다 [c-g3-026]. | [AWS Bedrock (Providers)](https://docs.litellm.ai/docs/providers/bedrock) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | AWS 샘플은 LiteLLM(Switchyard 플러그인 포함)을 ECS Fargate 프라이빗 서브넷에 배포한다 [c-g3-037]. | [Route coding agent requests to the right model on Amazon Bedrock with NVIDIA NeMo Switchyard](https://aws.amazon.com/blogs/machine-learning/route-coding-agent-requests-to-the-right-model-on-amazon-bedrock-with-nvidia-nemo-switchyard/) (A) | 1 · 2026-11-13 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | Admin UI SSO는 5명까지 무료이고 넘으면 Enterprise 라이선스가 필요하다 [c-g3-007]. IdP 토큰 기반 JWT 인증과 가상 키 로테이션도 Enterprise 기능이다 [c-g3-008][c-g3-020]. AWS 밖 워크로드는 IAM Roles Anywhere로 Bedrock 자격증명을 얻는다 [c-g3-027]. (주장 6건 중 요약 인용 4건) | [Enterprise](https://docs.litellm.ai/docs/enterprise) (A) | 5 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | 요청에 Bedrock Guardrails 설정(guardrailConfig)을 실어 보낸다 [c-g3-028]. 마스터 키가 없거나 기본값이면 기동을 거부하고 [c-g3-058], AWS 샘플의 ALB는 허용한 세 경로 외에는 404로 막는다 [c-g3-039]. | [AWS Bedrock (Providers)](https://docs.litellm.ai/docs/providers/bedrock) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 태깅 · 로깅 | 〔미정〕 — 태깅 근거 없음 | — | 0 | 〔미정〕 |
| 데이터 정책 | 분류 | 〔미정〕 — 민감정보 식별은 Presidio PII 마스킹이 OSS에 있다는 언급까지만(상세 미확인) | — | 0 | 〔미정〕 |
| 데이터 정책 | 접근 | 가상 키를 /key/block으로 차단하고 [c-g3-019], MCP 서버 접근 권한을 키 · 팀 · 조직 단위로 관리한다 [c-g3-033]. 키 · 팀 · 모델 변경 감사 로그는 Enterprise 기능이다 [c-g3-009]. 인증 없는 요청이 조작된 Bearer 헤더로 DB 쿼리 경로에 닿는 SQL 인젝션 취약점이 있었다 [c-g3-056]. (주장 8건 중 요약 인용 4건) | [Enterprise](https://docs.litellm.ai/docs/enterprise) (A) | 7 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | Bedrock 호출은 VPC 안 Bedrock Runtime 인터페이스 엔드포인트를 거쳐 AWS 네트워크 안에 머문다 [c-g3-038]. 다만 global. 교차 리전 추론 프로필 모델 ID를 그대로 부를 수 있고 [c-g3-029], 이 프로필은 전 세계 상용 리전에서 처리될 수 있다 [c-g3-042]. (주장 4건 중 요약 인용 3건) | [AWS Bedrock (Providers)](https://docs.litellm.ai/docs/providers/bedrock) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | turn_off_message_logging을 켜면 프롬프트 · 응답은 로깅 제공자로 보내지 않고 지출 같은 메타데이터만 남긴다 [c-g3-022]. 요청별 no-log=True로 로깅을 끌 수 있고 [c-g3-023], 이 파라미터는 global_disable_no_log_param으로 전역 차단한다 [c-g3-024]. | [Logging](https://docs.litellm.ai/docs/proxy/logging) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 리니지 | 〔미정〕 — 리니지 · 카탈로그 연결 근거 없음 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 데이터 제공 경로 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 메타데이터 노출 | 〔미정〕 — 데이터 스키마 노출 근거 없음(MCP 도구 목록 노출까지만) | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 권한 전파 | x-litellm-end-user-id 헤더로 최종 사용자별 MCP 접근 권한 · 예산을 적용하고 [c-g3-035], 검증한 사용자 · 팀을 헤더로 에이전트에 넘긴다 [c-g3-046]. MCP 서버에는 사용자별 OAuth(PKCE) 자격증명을, AWS 호스팅 MCP 서버 요청에는 SigV4 서명을 붙인다 [c-g3-047][c-g3-036]. | [MCP Overview](https://docs.litellm.ai/docs/mcp) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | LLM 없이 REST(/mcp-rest/tools/list · call)로 도구를 호출할 수 있다 [c-g3-032]. | [MCP Overview](https://docs.litellm.ai/docs/mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | MCP 게이트웨이는 Streamable HTTP · SSE · stdio 전송을 지원하고 [c-g3-030], stdio MCP 서버는 LITELLM_ENABLE_MCP_STDIO=true로 켜기 전에는 꺼져 있다 [c-g3-031]. | [MCP Overview](https://docs.litellm.ai/docs/mcp) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |

---

## Vertex AI Agent Engine

현 명칭 **Agent Runtime on Gemini Enterprise Agent Platform**(2026-04-22 개명). GCP 관리형 에이전트 런타임 — 타사 비교용, Bedrock AgentCore 대응. 상태: GA — Vertex AI Agent Engine 시절 2025-03-04 GA(근거 3). 새 문서에는 Runtime의 GA를 다시 밝힌 문구가 없고, 하위 기능마다 단계가 다름(예: 리비전 · 트래픽 분할은 프리뷰, 근거 2).

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 인프라 사용료 | 에이전트 컴퓨팅은 vCPU-시간당 $0.085, 메모리는 GiB-시간당 $0.009이고 초 단위로 반올림한다 [c-g3-213][c-g3-214][c-g3-216]. 턴 사이 유휴 시간은 과금하지 않으며 [c-g3-217], 스토리지는 GiB-월 $0.30이다 [c-g3-219]. 2026-09-01부터 Sessions · Memory Bank 읽기는 300만 건당, 쓰기는 100만 건당 vCPU-시간 1개($0.085)로 계량한다 [c-g3-222][c-g3-223]. (주장 12건 중 요약 인용 7건) | [Gemini Enterprise Agent Platform pricing](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 운영 인력 근거 없음 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 전환 비용 근거 없음 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효과 | 비기능 요구 | Agent Runtime은 최대 7일 장기 실행과 1초 미만 콜드 스타트를 지원한다 [c-g3-157][c-g3-158]. Memory Bank · Sessions · Runtime · Code Execution은 멀티리전 엔드포인트를 지원하고 [c-g3-200], Sessions · Memory Bank 멀티리전 · global 엔드포인트는 이전 프리뷰를 거쳐 2026-06-17 GA가 됐다 [c-g3-167]. 가용성 SLA 수치는 없다. | [Supported locations for agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 이관 요구 | 직접 만든 커스텀 컨테이너나 Artifact Registry의 컨테이너 이미지를 그대로 Agent Runtime에 배포할 수 있다 [c-g3-160][c-g3-184]. | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 관리할 구성요소 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 효율 | 운영 방식 | Agent Runtime은 완전 관리형 에이전트 런타임이고 [c-g3-182], 프로비저닝이 1분 미만으로 줄었다 [c-g3-159]. | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | Cloud Trace · Cloud Logging을 기본 지원하고 [c-g3-187], Agent Observability가 2026-06-18 GA가 됐다 [c-g3-169]. 새로 배포하는 ADK 에이전트는 OpenTelemetry 트레이싱이 기본으로 켜지며 [c-g3-170], Agent Gateway의 Cloud Trace 연동은 아직 프리뷰다 [c-g3-174]. | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | 운영 배포 에이전트는 agent.py에서 McpToolset을 동기 방식으로 정의해야 한다 [c-g3-210]. 런타임 버전 · SDK 교체 주기 근거는 없다. | [MCP tools](https://adk.dev/tools-custom/mcp-tools/) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 새 기술 | Agents CLI 템플릿은 Terraform으로 인프라를 프로비저닝한다 [c-g3-188]. | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 성숙도 | Vertex AI Agent Engine은 2025-03-04 GA와 함께 과금이 시작됐고 [c-g3-178], Sessions · Memory Bank는 2025-12-16 GA가 됐다 [c-g3-180]. 에이전트 리비전 · 트래픽 분할은 아직 공개 프리뷰이고 [c-g3-165], Vertex AI 문서는 갱신을 멈추고 Agent Platform 문서로 옮겨 갔다 [c-g3-181]. 사례(참고)로 Comcast · Color Health가 Agent Runtime으로 에이전트를 운영한다 [c-g3-225][c-g3-226]. (주장 8건 중 요약 인용 6건) | [Vertex AI release notes (Generative AI)](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | 〔미정〕 — 오픈소스 저장소의 릴리스 · 기여자 수치 근거 없음 | — | 0 | 〔미정〕 |
| 동향 적합성 | 종속성 | LangChain · LangGraph · AG2 · LlamaIndex는 관리형 템플릿으로 SDK 통합된다 [c-g3-183]. | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 방향 | 2026-04-22 Vertex AI가 Gemini Enterprise Agent Platform으로 개명돼 현재 명칭은 Agent Runtime on Gemini Enterprise Agent Platform이다 [c-g3-156][c-g3-154]. 앞으로 모든 Vertex AI 서비스와 로드맵은 Agent Platform으로만 제공되고 [c-g3-224], CNCF 호환 Kubernetes 에이전트까지 통제하는 Agent Gateway 크로스클라우드가 제한 프리뷰다 [c-g3-177]. (주장 5건 중 요약 인용 4건) | [Gemini Enterprise Agent Platform name changes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/vertex-ai-name-changes) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 계정 · OU 배치 | 서울(asia-northeast3)에서 Runtime 등 에이전트 인프라 기능을 쓸 수 있다 [c-g3-197]. 관리 프로젝트의 Agent Registry가 멤버 프로젝트 전체의 에이전트를 런타임 ID와 함께 자동 발견해 프로젝트 경계를 넘어 중앙 관리한다 [c-g3-176]. | [Supported locations for agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 네트워크 | Private Service Connect 인터페이스로 에이전트를 고객 VPC에 연결하고 인터넷 접근을 관리한다 [c-g3-194]. 서울 리전은 Agent Gateway를 지원하지 않는다 [c-g3-198]. | [Scale your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | 에이전트 접근은 에이전트 ID · 서비스 계정 · API 키 · OAuth 클라이언트로 관리한다 [c-g3-193]. | [Scale your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | Agent Runtime은 VPC Service Controls와 인증 · IAM 설정을 지원하고 [c-g3-190][c-g3-186], Agent Gateway의 Model Armor는 2026-06-24 GA가 됐다 [c-g3-172]. | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 태깅 · 로깅 | 〔미정〕 — 태깅 · 라벨 근거 없음 | — | 0 | 〔미정〕 |
| 데이터 정책 | 분류 | Model Armor가 프롬프트 · 도구 응답을 실시간 검사해 프롬프트 인젝션 · 민감정보 유출 · 유해 콘텐츠를 막는다 [c-g3-205]. Agent Engine은 HIPAA 워크로드를 지원한다 [c-g3-179]. | [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 접근 | Access Transparency · Access Approval을 지원하고 [c-g3-191] Sessions 접근은 IAM Conditions로 통제한다 [c-g3-195]. CMEK는 단일 리전 엔드포인트에서만 되고 멀티리전 · global 엔드포인트에서는 쓸 수 없다 [c-g3-192][c-g3-201][c-g3-168]. McpToolset에는 tool_filter로 필요한 도구만 노출하라고 권고한다 [c-g3-209]. | [Scale your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | 지원 위치에서는 소스 코드 · 세션 기록 · 메모리 · 메타데이터의 저장 데이터 상주를 보장한다 [c-g3-199]. 다만 Memory Bank의 메모리 생성(ML 처리)은 사용하는 모델 엔드포인트의 리전 또는 멀티리전에서 일어난다 [c-g3-196]. 명시적인 IAM 정책이 없으면 연결이 기본 차단되고, Agent Gateway가 VPC Service Controls 경계 규칙을 적용한다 [c-g3-204][c-g3-173]. | [Scale your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | 〔미정〕 — Sessions · Memory Bank TTL · 삭제 API 근거 없음 | — | 0 | 〔미정〕 |
| 데이터 정책 | 리니지 | 〔미정〕 — 리니지 · 카탈로그(Dataplex 등) 연결 근거 없음 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 데이터 제공 경로 | MCP는 'MCP Toolbox for Databases와 함께 배포' 예제로만 언급된다 [c-g3-189]. | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 메타데이터 노출 | Agent Registry(에이전트 · MCP 서버 카탈로그)가 2026-06-18 GA가 됐고 [c-g3-171], Agent Gateway 인스턴스 하나가 등록 리소스를 최대 5,000개 관리한다 [c-g3-206]. | [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 권한 전파 | Agent Identity가 GA이며 에이전트 자신 또는 최종 사용자 대신 인증한다 [c-g3-162]. | [Gemini Enterprise Agent Platform release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes) (A) | 1 · 2026-04-22 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | Agent-to-Anywhere 모드로 에이전트의 외부 호출을 통제한다 [c-g3-207]. 세션 복원 시 활성 MCP 연결은 자동으로 다시 맺어지지 않는다 [c-g3-211]. | [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | Agent Gateway가 이전 비공개 프리뷰를 거쳐 2026-06-18 GA가 됐고 MCP · A2A · REST · gRPC를 중계하며 MCP 요청을 도구 이름 · 메서드 단위로 제한한다 [c-g3-164][c-g3-203][c-g3-202]. ADK는 McpToolset으로 MCP 클라이언트가 되고 to_mcp_server로 도구를 MCP 서버로 노출하며 [c-g3-208][c-g3-212], Agent Platform 원격 MCP 서버는 GA다 [c-g3-161]. A2A 멀티에이전트는 프리뷰다 [c-g3-185]. | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |

---

## vLLM 직접 운영

오픈소스 LLM 서빙 엔진을 EKS / Kubernetes 위에 직접 올려 모델을 자체 호스팅 — 데이터가 모델 제공사로 나가지 않는 구조의 대조군. 상태: 〔미정〕 — 오픈소스라 "GA" 표기 없음. 릴리스 라인은 0.x, 최신 v0.34.0(2026-11-16, GitHub 릴리스 'Latest' 표시 — 근거 2).

| 축 | 보는 항목 | 현재 사실 (요약) | 대표 근거 | 출처 수 · 최근 사실 | 판정 상한 |
|---|---|---|---|---|---|
| 비용 | 초기 비용 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 라이선스 · 구독 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 비용 | 인프라 사용료 | EKS 클러스터는 표준 지원 시간당 $0.10, 연장 지원은 시간당 $0.60이다 [c-g3-143][c-g3-144]. Auto Mode 관리비는 EC2 요금과 별도이고(예: c6a.2xlarge $0.03672/h) [c-g3-146], 지표는 EKS OpenTelemetry 수집 GB당 $0.08로 과금된다 [c-g3-142]. GPU 인스턴스 단가 근거는 없다. | [Amazon EKS pricing](https://aws.amazon.com/eks/pricing/) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 비용 | 운영 인력 | 〔미정〕 — 운영 인력 규모 근거 없음 | — | 0 | 〔미정〕 |
| 비용 | 전환 비용 | 〔미정〕 — 전환 비용 근거 없음 | — | 0 | 〔미정〕 |
| 효과 | 기능 요구 | Completions의 suffix 파라미터는 DeepSeek V4 같은 FIM 렌더링 모델에서만 지원한다 [c-g3-127]. | [Online Serving (OpenAI-Compatible Server)](https://docs.vllm.ai/en/latest/serving/online_serving/) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효과 | 비기능 요구 | ElastiCache for Valkey 분산 KV 캐시를 LMCache 커넥터로 붙일 수 있다 [c-g3-150]. 분리형 추론에서는 NixlPushConnector로 push 방식 KV 전송을 하고 [c-g3-152], v0.21.0 이상 NixlConnector에서 양방향 KV 전송을 켠다 [c-g3-153]. 공식 처리량 · 지연 수치는 없다. | [Amazon ElastiCache now supports distributed KV caching for self-hosted LLM inference](https://aws.amazon.com/about-aws/whats-new/2026/11/announcing-distributed-kv-caching-for-self-hosted-llms-with-amazon-elasticache/) (A) | 3 · 2026-11-18 | 상 · 중 · 하 |
| 효과 | 이관 요구 | OpenAI 호환 API(Completions · Chat Completions · Responses 등)를 제공한다 [c-g3-125]. | [Online Serving (OpenAI-Compatible Server)](https://docs.vllm.ai/en/latest/serving/online_serving/) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 관리할 구성요소 | S3의 가중치를 Run:ai Model Streamer로 GPU 메모리에 바로 스트리밍하고 [c-g3-134], v0.33.0부터 AWS EFA 라이브러리를 넣은 -efa 이미지가 있다 [c-g3-106]. 분산 KV 캐시를 쓰면 GPU와 같은 AZ의 cache.i8ge.48xlarge 노드를 EFA RDMA로 붙이며 [c-g3-151], Prometheus · Grafana를 직접 운영하지 않고도 대시보드를 쓸 수 있다 [c-g3-140]. | [Load & Serve Models on Amazon EKS (vLLM)](https://docs.aws.amazon.com/eks/latest/userguide/ml-realtime-inference-llm-inference-vllm.html) (A) | 4 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 방식 | EKS Auto Mode와 자체 관리 Karpenter 모두에서 동작하고 [c-g3-135], AWS EKS 가이드는 SOCI를 지원하는 AWS DLC vLLM 0.21.0 이미지를 쓴다 [c-g3-133]. | [Load & Serve Models on Amazon EKS (vLLM)](https://docs.aws.amazon.com/eks/latest/userguide/ml-realtime-inference-llm-inference-vllm.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 운영 체계 연결 | ServiceMonitor로 Prometheus가 vLLM 지표를 수집한다 [c-g3-136]. CloudWatch EKS Container Insights는 모델 서버별 큐 대기 요청 · TTFT · KV 캐시 사용량을 보여주며 애드온 · Helm 차트 8.0.0 이상이 필요하다 [c-g3-139][c-g3-141]. | [Load & Serve Models on Amazon EKS (vLLM)](https://docs.aws.amazon.com/eks/latest/userguide/ml-realtime-inference-llm-inference-vllm.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 효율 | 유지보수 부담 | v0.34.0은 Model Runner V1을 없애고 기본 --block-size를 16에서 64로 바꿨으며 huggingface_hub 2.0.0 이상을 요구한다 [c-g3-108][c-g3-109][c-g3-111]. v0.33.0부터 휠 · 이미지는 CUDA 13.0 전용이고 [c-g3-105], 최근 보안 공지는 2026-11-02(GHSA-qrj2-j723-m6w8, Moderate)다 [c-g3-118]. (주장 9건 중 요약 인용 5건) | [v0.34.0 릴리스](https://github.com/vllm-project/vllm/releases/tag/v0.34.0) (A) | 4 · 2026-11-16 | 상 · 중 · 하 |
| 효율 | 새 기술 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| 동향 적합성 | 성숙도 | Critical · High 취약점은 비공개 보안 포크에서 고친 뒤 사전 통보 그룹과 조율해 공개한다 [c-g3-116]. 기반 EKS의 Kubernetes 버전은 출시 후 14개월 표준 지원, 이후 12개월 연장 지원이다 [c-g3-145]. 사례(참고)로 vLLM Conference 2026에서 Red Hat · MiniMax · Inferact가 프로덕션 서빙 세션을 발표했다 [c-g3-147][c-g3-148][c-g3-149]. | [Security (Advisories, Security policy)](https://github.com/vllm-project/vllm/security) (A) | 3 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 커뮤니티 · 생태계 | GitHub 스타 98.0k · 포크 25.6k이고 기여자가 2000명을 넘는다 [c-g3-112][c-g3-113][c-g3-115]. 최신 v0.34.0(2026-11-16)은 커밋 1,061 · 기여자 412로 나왔다 [c-g3-107]. | [vllm-project/vllm 저장소](https://github.com/vllm-project/vllm) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 종속성 | Apache-2.0 라이선스이고 [c-g3-114], UC Berkeley가 기여한 프로젝트로 PyTorch Foundation의 중립 거버넌스 아래 있다 [c-g3-096][c-g3-097]. | [vllm-project/vllm 저장소](https://github.com/vllm-project/vllm) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 동향 적합성 | 방향 | Harmony 외 모델의 MCP 지원 요청 이슈가 비활성으로 2026-06-26 'not planned' 자동 종료됐다 [c-g3-132]. | [Issue #30115 [Feature]: MCP Support for Non Harmony Models](https://github.com/vllm-project/vllm/issues/30115) (A) | 1 · 2026-06-26 | 상 · 중 · 하 |
| 커스터마이징 | 계정 · OU 배치 | 〔미정〕 — 랜딩존 안 계정 배치 근거 없음 | — | 0 | 〔미정〕 |
| 커스터마이징 | 네트워크 | 허용 엔드포인트만 통과시키는 리버스 프록시 뒤에 두라고 권고한다 [c-g3-120]. 멀티노드 배포의 노드 간 통신은 기본 비보안이라 격리 네트워크에 둬야 하고 [c-g3-121], 인터넷 ALB는 소스 IP 제한을 최소 장치로 보고 내부 스킴 · TLS · 인증을 권고한다 [c-g3-137]. | [Security](https://docs.vllm.ai/en/latest/usage/security.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | ID · 권한 | --api-key는 /v1 · /v2 · /inference · /cohere 경로만 보호한다 [c-g3-119]. | [Security](https://docs.vllm.ai/en/latest/usage/security.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 커스터마이징 | 가드레일 | v0.32.0에서 기본 CORS 허용 출처가 *에서 없음으로 바뀌었다 [c-g3-102]. | [v0.32.0 릴리스](https://github.com/vllm-project/vllm/releases/tag/v0.32.0) (A) | 1 · 2026-10-18 | 상 · 중 · 하 |
| 커스터마이징 | 태깅 · 로깅 | 〔미정〕 — 태깅 · 중앙 로깅 근거 없음 | — | 0 | 〔미정〕 |
| 데이터 정책 | 분류 | 〔미정〕 — 분류 · 민감정보 식별 근거 없음 | — | 0 | 〔미정〕 |
| 데이터 정책 | 접근 | 같은 서버 프로세스를 쓰는 테넌트 사이는 격리하지 않으며 [c-g3-122], 프리픽스 캐시는 cache_salt가 같은 요청끼리만 공유한다 [c-g3-123]. v0.31.0부터 요청별 mm_processor_kwargs · media_io_kwargs는 --trust-request-mm-kwargs 없이는 거부된다 [c-g3-099]. | [Security](https://docs.vllm.ai/en/latest/usage/security.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 반출 | --allowed-media-domains로 미디어 URL 도메인을 제한해 SSRF를 막는다 [c-g3-124]. | [Security](https://docs.vllm.ai/en/latest/usage/security.html) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| 데이터 정책 | 보존 | 〔미정〕 — 보존 · 삭제 근거 없음(프롬프트 · 응답 로깅 기본 동작 미확인) | — | 0 | 〔미정〕 |
| 데이터 정책 | 리니지 | 〔미정〕 — 리니지 · 카탈로그 연결 근거 없음 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 데이터 제공 경로 | 〔미정〕 — 공개 자료에서 근거를 찾지 못함 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 메타데이터 노출 | 〔미정〕 — 메타데이터 · 스키마 노출 근거 없음 | — | 0 | 〔미정〕 |
| AI 인프라 적합성 | 권한 전파 | Chat Completions의 user 파라미터는 무시되며 엔진이 사용자를 구분하지 않는다 [c-g3-128]. | [Online Serving (OpenAI-Compatible Server)](https://docs.vllm.ai/en/latest/serving/online_serving/) (A) | 1 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 실행 연계 | --tool-server로 붙인 MCP SSE 서버의 도구를 시스템 프롬프트에 주입하고 [c-g3-130], 도구 호출은 --enable-auto-tool-choice · --tool-call-parser로 켠다 [c-g3-138]. | [GPT OSS — vLLM Recipes](https://docs.vllm.ai/projects/recipes/en/stable/OpenAI/GPT-OSS.html) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
| AI 인프라 적합성 | 연계 방식 | Responses API(/v1/responses, 조회 · 취소 포함)를 지원한다 [c-g3-126]. gpt-oss 레시피에서는 vLLM 자체가 여러 서비스의 MCP 클라이언트로 동작하지만 [c-g3-129], 내장 도구 · MCP는 Responses API에서만 되고 Chat Completion API에서는 지원하지 않는다 [c-g3-131]. 공식 MCP 서버 · 게이트웨이는 없다. | [Online Serving (OpenAI-Compatible Server)](https://docs.vllm.ai/en/latest/serving/online_serving/) (A) | 2 · 2026-12-02 | 상 · 중 · 하 |
