# pstack 선택적 연계

## 적용 순서

1. 사용자의 요청, 현재 역할, 승인 범위와 프로젝트 제약을 확인한다. 단순 조회나 기존 증거로 답할 수 있는 질문은 직접 처리한다.
2. 아래 조건으로 필요한 항목만 고른다. 목적이 같은 스킬을 중복 실행하지 않는다. 명시적 요청을 우선하되 요청 자체가 다른 역할의 권한을 주지는 않는다.
3. 현재 환경의 스킬 목록에서 pstack 이름공간을 우선 확인한다. 원칙 문서가 목록에 없으면 확인된 pstack 설치 위치에서 해당 문서를 찾는다. 버전·사용자 경로·실행기를 고정하거나 동명의 다른 출처를 임의로 대체하지 않는다.
4. 선택한 스킬의 SKILL.md와 필수 참조를 읽는다. 위임 전 [위임 원칙](delegation.md)을 확인한다. 필수 단계가 현재 권한·도구·Gate와 충돌하면 전체 실행을 생략하고 호환되는 판단 기준만 참고한다. 부분 참조와 실제 실행을 구분한다.
5. pstack이 없으면 설치를 요구하지 않고 기본 절차를 계속한다. 명시적으로 요청한 기능이 불가능하면 제약과 가능한 대안을 알린다. 독립 검토나 다중 모델 실행을 했다고 간주하지 않는다.

## AUTO

조건이 맞는 원칙을 읽고 판단에 적용한다. 추가 변경이나 별도 산출물은 자동으로 승인되지 않는다.

| 조건 | 원칙 |
|---|---|
| 동일한 전제를 둔 수정이 두 번 이상 같은 검증에 실패 | `principle-attack-the-premise` |
| 장애 원인 조사·결함 수정 | `principle-fix-root-causes` |
| 새 구현 결과 확인. 승인 반영만 할 때는 기존 증거와 대상 대조로 확인하며 유효한 테스트를 반복하지 않는다 | `principle-prove-it-works` |
| 테스트 작성·적정성 검토 | `principle-test-behavior-not-implementation` |
| API·입력·외부 시스템 경계 변경 | `principle-boundary-discipline` |
| 복잡한 코드 경로 검토 | `principle-minimize-reader-load` |
| 계층·절차 추가 검토 | `principle-subtract-before-you-add` |
| 같은 오류나 수동 확인 반복 | `principle-encode-lessons-in-structure` |
| 사용자 대상 설명 작성 | `unslop` |

## SELECTIVE

기존 근거로 해결되지 않는 질문과 실행 비용을 검토해 선택한다.

- 구조·책임 추적은 `how`, 설계 배경·이력은 `why`를 고려한다.
- 공통 코드·다수 호출자의 영향은 `blast-radius`, 새로운 모듈·인터페이스 설계는 `architect`를 고려한다.
- 명시적 테스트 요청이나 저비용으로 재현 가능한 회귀에는 `tdd`, 승인된 변경의 코드 정리에는 `deslop`을 고려한다.
- 기술 문서는 `technical-writing`, 복잡한 상태 전이는 `statechart`를 고려한다.

## EXPLICIT

다음 스킬은 사용자가 명시적으로 요청할 때만 실행한다. 다른 스킬이 간접 호출하는 경우에도 같은 조건을 적용한다.

- 전체 모드 전환은 `poteto-mode`
- 추가 검토는 `interrogate`, `thermo-nuclear-review`, `thermo-nuclear-code-quality-review`
- 경쟁 구현·대규모 병렬 실행은 `arena`, `swarm`
- 지침·자동화 변경은 `reflect`, `correct`, `no-prose`, `automate-me`

## 명시적 검토 요청

추가 검토를 요청받으면 기술 검토 결과와 요청 방식의 수행 여부를 따로 보고한다. 실행하지 못한 방식과 이유를 명시한다. 단일 검토를 다중 모델 검토로 대체했다고 보지 않는다. 승인 가능 여부는 [Reviewer 판정 기준](../../reviewer/SKILL.md)에 따른다.

## 역할과 결과

- Planner는 설계 근거를 Plan에 통합한다. 구현·빌드·테스트 실행·커밋은 하지 않는다.
- Implementer는 승인된 Task만 변경하고 검증 결과를 기존 Review Pack에 통합한다.
- Reviewer는 읽기 전용 검토와 Review 작성 범위를 지킨다. 코드 변경, 빌드·테스트·DB 실행을 하지 않는다. 추가 검토 의견도 기존 차단 기준으로 직접 판정한다.
- 기존 [검증 기준](verification.md)을 적용한다. 추가 검증은 미입증 사실을 밝히고 요청한다. 중복 계획서·보고서·승인 단계를 만들지 않는다.
- 중요한 판단에 영향을 준 근거와 미실행 한계만 설명한다. 스킬 목록을 매번 나열하지 않는다.
