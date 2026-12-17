## Review Pack

- 필수: Scope(Task), 실제 변경 파일 전체와 Plan 대비 차이, diff 요약, base/구현 커밋 hash·메시지, 검증 Evidence(최소 1개), 미커밋 변경 포함 여부.
- 빌드·테스트 결과와 남은 위험을 기록한다. 미실행이면 사유·대체 검증·실행 담당자를 반드시 명시한다. DB SELECT를 포함한 실행 결과도 Evidence에 기록한다.
- 프로젝트가 지정한 패키저는 실제 파일과 인자를 확인해 사용한다. 없으면 필수 항목을 수동 작성한다.

## 세션 인계

- 역할 간 인계는 저장소 파일로 한다. 이전 세션 답변의 붙여넣기를 인계 수단으로 전제하지 않는다. 붙여넣은 내용이 있으면 아래 파일과 대조하고, 다르면 파일·git을 우선해 차이를 보고한다.

| 방향 | 인계 파일 |
|---|---|
| Implementer → Reviewer | `reviews/{ISSUE}-ReviewPack-{YYYYMMDD-HHmm}.md` |
| Reviewer → Implementer/Planner | `reviews/{ISSUE}-Review-{YYYYMMDD-HHmm}.md` |
| Planner → Implementer | `Plan.md`의 Change Log와 인계 절 |

- Review Pack과 Review는 첫머리에 `## Handoff` 블록을 둔다. 프로젝트 경로 설정과 workflow.md의 대상 식별 기준을 적용한다.

[제출 양식](../templates/ReviewPack.md)과 [판정 양식](../templates/Review.md)을 사용한다.

- 진입 시 입력은 파일명 시각 기준 최신 파일로 정한다. Implementer는 최신 Review Pack보다 나중의 Review, Reviewer는 최신 Review보다 나중의 Review Pack, Planner는 `Verdict: REPLAN`인 최신 Review 또는 `BLOCKED_REPLAN` Ledger 행을 읽는다. 해당 파일이 없으면 Plan·Ledger 기준으로 진행하고, Issue가 다르거나 어느 파일이 대상인지 모호하면 사용자에게 확인한다.
- 범위·담당·승인 같은 사용자 결정은 Planner가 Plan Change Log에 날짜와 함께 기록한다. Plan 본문 변경이 없는 착수 승인은 Implementer가 Ledger Notes에 기록한다.
- Implementer는 Reviewer 판정을 반영할 때 Ledger Notes에 해당 Review 파일 경로를 남긴다.
- 증적은 `reviews/evidence/{ISSUE}/` 등 저장소 안에 둔다. `~/.codex/` 같은 도구 전용 경로는 인계 근거로 쓰지 않는다.

## 조정자 인계

조정자는 완료 메시지와 실제 파일의 Issue·Task·Target·Responds to·승인 조건을 대조한다. 인계 파일이 필요한 단계는 파일 없이 진행하지 않는다. 자동 호출도 같은 파일과 양식을 사용한다. 필수 검토 보류는 새 판정으로 기록하지 않는다.
