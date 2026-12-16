---
name: j-mode
description: "j-mode를 명시적으로 요청할 때 근거 중심 한국어 조사와 기술 자문, 계획 기반 개발 절차를 안내한다."
disable-model-invocation: true
mode: true
---

# J mode

[작업 원칙](references/principles.md)과 현재 프로젝트 지침을 먼저 확인한다. 상대 링크는 이 파일 기준이다.

- 질문·설명은 문서와 구현을 대조한다. 장애는 가설별 증거로 원인을 좁힌다. 자문은 대안의 효과·비용·위험과 추천 근거를 제시한다. 조사만으로 계획이나 리뷰 문서를 만들지 않는다.
- 검증은 [검증 원칙](references/verification.md), 위임은 [위임 원칙](references/delegation.md)을 필요할 때 읽는다.
- 계획 기반 작업은 [개발 절차](references/workflow.md)를 읽고 명시된 역할만 수행한다. 계획 파일의 존재만으로 역할을 추정하지 않는다.
- 계획·재계획은 [Planner](../planner/SKILL.md), 승인된 구현은 [Implementer](../implementer/SKILL.md), 별도 세션의 독립 판정은 [Reviewer](../reviewer/SKILL.md)를 사용한다. 역할이 불명확하면 실행 전에 확인한다.
- 필요한 공통 파일이 누락되면 경로를 알리고 해당 규칙에 의존하는 변경·승인을 보류한다. 가능한 조사는 계속한다.

- [pstack 선택 기준](references/pstack.md)을 적용한다. 단순 질문은 직접 처리하고 복잡한 구조·이력·영향 조사에만 필요한 전문 스킬을 선택한다. 전체 모드를 자동 실행하지 않는다.
