# 계획 기반 개발

프로젝트가 별도로 지정하지 않으면 루트 `Plan.md`가 유일한 실행 계획이다. 역할은 사용자 또는 승인된 조정자가 지정한다. 아래 스킬 경로는 설치된 skills 디렉터리 기준이다. 파일 상한, 커밋 의무·형식은 프로젝트 규칙을 따른다. 별도 상한은 가정하지 않는다.

## 역할과 라우팅

| 역할 | 스킬 | 책임과 수정 경계 |
|---|---|---|
| Planner | `planner/SKILL.md` | 최초 계획·Replan. Plan 본문과 요청된 분석 문서만 작성, 구현 금지 |
| Implementer | `implementer/SKILL.md` | 승인 Task·범위 내 지적 구현. Plan은 Ledger 블록만 수정 |
| Reviewer | `reviewer/SKILL.md` | 별도 세션에서 독립 리뷰. Review 파일만 작성, 코드·Plan·Ledger 수정 금지 |

- 사용자가 j-mode에 계획 기반 작업을 요청하면 [조정 절차](orchestration.md)에 따라 메인 에이전트가 필요한 역할을 지정할 수 있다. 직접 호출된 역할은 다음 역할을 호출하지 않는다.
- 지정된 역할의 스킬을 읽고 수행한다. 역할이 불명확하면 실행 전에 확인하며, 도구 이름이나 이 파일만으로 현재 역할을 추정하지 않는다. 명시적 지정 없이 역할을 전환하지 않는다.
- 최초 계획·Replan → 사용자 계획 승인 → Implementer → 지정 Gate에서 Reviewer 순서다. 매 Task마다 Planner를 호출하지 않는다.
- 범위 내 리뷰 수정은 Implementer, 계획 변경은 Planner에게 인계한다.
- 스킬은 권한 격리 장치가 아니다. 실제 도구 권한은 별도로 제한한다. Reviewer는 `handoff.md`의 Review 파일만 작성하며, 쓰기가 불가능한 세션이면 같은 내용을 출력하고 사용자/실행 래퍼가 같은 경로에 저장한다. 검증하지 않은 설정을 쓰기 차단 장치라고 보고하지 않는다.

## 구현 단위

Implementer는 Phase 순서대로 핵심 변경 하나씩 수행한다. 착수 전 대상, 이유, 영향·위험, 전제와 검증 방법을 제시한다. 기존 승인 범위에서 추가 승인을 요구하지 않는다. 계획에 지정된 보조 자료를 먼저 확인한다. 커밋 시 해당 Task 파일만 포함한다.

## Replan과 리뷰 Gate

- 다음 사유로 승인된 Plan을 그대로 수행할 수 없거나 필수 DoD 충족에 계획 변경이 필요하면 추가 코드 변경을 즉시 중단한다.
  - 실제 코드·스키마·설정·버전과 핵심 전제 불일치, 선행 기능 부재, Baseline상 구현 불가능·과도한 비용
  - 승인 범위·Task 상한·핵심 설계·필수 검증 기준 변경 필요
  - 변경으로 발생한 중대한 위험을 승인 범위 안에서 해소할 수 없음
- 승인 범위에서 해결할 수 있는 구현 누락·증적 오류·검증 실행 오류는 수정 후 재검증한다. 선택적 검증이나 개선 제안만으로 Replan하지 않는다.
- Implementer는 `BLOCKED_REPLAN`과 실제 커밋 또는 `no changes`를 기록하고 Planner에게 인계한다. Plan 본문은 Planner가 변경하고 사용자 승인 후 재개한다.
- Replan Report 필수: **Where I stopped / What blocked me / Which Plan assumption is wrong / Options (1~3, 장단점·위험) / Recommendation**.
- Phase 종료 또는 Plan의 더 이른 Gate에서 대상 Task가 모두 `NEED_REVIEW` 또는 `DONE`이고 미승인 구현이 있으면 Review Pack을 제출하고 멈춘다. 판정 대기 중인 제출은 반복하지 않는다. `FIX` 후에는 증적만 보완했더라도 새 Review Pack으로 재리뷰를 요청한다.
- 수동 인계 시 제출 안내: `✅ 모든 Task 구현 완료. Review Pack을 생성했습니다. → 사용자: Reviewer 세션에서 `$reviewer {ISSUE}`로 리뷰를 요청해 주세요. → Review Pack 위치: reviews/{ISSUE}-ReviewPack-{YYYYMMDD-HHmm}.md`
- 리뷰 승인은 변경된 구현에 자동 승계하지 않는다. 다음 Task·Phase는 Plan의 의존성·Gate와 필요한 사용자 지시를 충족해야 착수한다. 충족한 승인을 다시 요청하거나 별도 종료 승인을 추가하지 않는다.

## Task Ledger

- Planner는 Plan 상단에 아래 블록을 유지한다. Implementer는 착수·완료·리뷰대기·막힘 이벤트마다 **블록 내부만** 갱신하고 실제 근거 커밋(또는 `no changes`)과 Notes를 남긴다.
- 상태 enum: `TODO / IN_PROGRESS / NEED_REVIEW / DONE / WAITING / BLOCKED_REPLAN`.
- 착수 `TODO → IN_PROGRESS`, 구현·커밋 완료 `IN_PROGRESS → NEED_REVIEW`, 리뷰 지적 반영 대기 `NEED_REVIEW → WAITING`, Replan `* → BLOCKED_REPLAN`.
- Implementer는 해당 구현의 완료 조건과 Reviewer `PASS` 보고서·대상 커밋을 확인하면 해당 Task를 `DONE`으로 기록한다. 구현 커밋과 후속 Ledger/증적 커밋을 구분하며 자기 커밋 hash를 예측하지 않는다. Reviewer는 Ledger를 직접 수정하지 않는다.
- `DONE`은 해당 Task의 기술적 완료만 뜻한다. 후속 착수·배포·운영 반영 승인은 별개다. 후속 착수 조건이 남으면 완료된 행은 유지하고 미착수 Task의 `TODO` 행 Notes에 남은 조건을 기록한다.

Ledger 양식은 [Plan 템플릿](../templates/Plan.md)을 사용한다. 모든 역할은 Git 사용 여부와 커밋 권한을 먼저 확인한다. Git이나 커밋을 사용할 수 없으면 아래 문서와 역할 지침의 Git 명령·커밋 단계를 생략하고 변경 전후 파일 목록과 해시, 실제 차이로 검토 대상을 고정한다.
