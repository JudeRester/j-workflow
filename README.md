# j-workflow

Python 3.10 이상과 표준 라이브러리만 사용한다. ZIP을 풀거나 저장소를 받은 뒤 이 문서가 있는 디렉터리에서 실행한다.

## 설치

기존 프로젝트 디렉터리를 지정한다. 아래 예시의 경로를 바꾼다.

```powershell
$project = 'D:\workspace\my-project'
python -X utf8 scripts/install.py --project $project --dry-run
python -X utf8 scripts/install.py --project $project
python -X utf8 scripts/install.py --project $project --check
```

기본 대상은 프로젝트의 .agents/skills다. Kiro에도 설치하려면 설치·업데이트·검사 명령에 모두 `--kiro`를 추가한다. 네 스킬과 공통 문서·템플릿 14개 및 버전과 SHA-256을 담은 .j-workflow.json을 각 대상에 기록한다. 기존 AGENTS.md, Plan.md, 다른 스킬은 수정하지 않는다. 프로젝트별 실행 제한은 [예시](examples/AGENTS.md)를 참고해 직접 관리한다.

## 0.3.0 역할 조정

`$j-mode 기능을 구현해줘`는 계획을 먼저 제출한다. 승인 후 `$j-mode 승인한 범위를 진행해줘`로 구현·독립 검토·수정·완료 기록을 조정한다. `$j-mode 현재 상태를 알려줘`는 조회만 한다. [조정 규칙](skills/j-mode/references/orchestration.md)을 따른다.

실행기가 독립 에이전트 호출을 지원하고 허용해야 한다. 미지원 시 아래 역할을 각각 수동 호출한다. 설치기는 문서를 배포하며 백그라운드 서비스를 실행하지 않는다. 역할 직접 호출은 한 역할에서 멈춘다.

## 호출

| 호출 | 동작 |
|---|---|
| `$j-mode 이 오류의 원인을 조사해줘` | 저장소 문서와 근거를 대조하고 설명 |
| `$planner 이 요구사항의 계획을 작성해줘` | Plan 작성 후 사용자 승인 대기 |
| `$implementer` | 승인된 계획과 최신 판정을 확인하고 구현·검증 |
| `$reviewer ISSUE` | 별도 세션에서 제출 대상과 근거를 검토하고 판정 |

역할 스킬은 j-mode 호출 없이도 공통 문서를 상대 경로로 읽는다. 도구가 스킬을 자동 발견하지 못하면 설치 경로의 해당 SKILL.md를 직접 지정한다. 역할 경계는 지침이며 OS 권한을 제한하지 않는다. 기본 인계 경로는 Plan.md와 reviews/다. 업무 하네스나 Tester는 필요 없다.

## 업데이트 및 충돌

```powershell
python -X utf8 scripts/install.py --project $project --update --dry-run
python -X utf8 scripts/install.py --project $project --update
python -X utf8 scripts/install.py --project $project --check
```

- 새 버전의 설치기로 실행한다. 변경하지 않은 관리 파일만 갱신하며 누락 파일은 복구한다. 동일한 파일은 다시 쓰지 않는다.
- CONFLICT가 하나라도 있으면 쓰기 전에 멈춘다. 설치 이력이 없는 동명 파일이나 직접 수정한 파일은 먼저 백업하고 차이를 검토한다. 필요한 로컬 정책을 프로젝트 지침에 보존한 뒤 충돌 파일을 설치 경로 밖으로 옮기고 재실행한다.
- 파일별로 교체하므로 실행 도중 쓰기 오류가 발생하면 권한을 확인하고 재실행한 뒤 --check로 확인한다. 이전 버전에서 제거된 파일은 자동 삭제하지 않는다.
- --check는 원본과 대상의 일치 여부를 검사한다. 일치하면 종료 코드 0, 누락·차이·오류가 있으면 0 이외의 값을 반환한다. --dry-run은 충돌 없는 변경 예정 상태에서도 0을 반환한다.

## 개발 검증

```powershell
python -X utf8 -B -m unittest discover -s tests -v
```

임시 프로젝트에서 설치, 누락, 충돌, 재설치, 업데이트와 복제본을 확인한다. 실제 에이전트의 역할별 판정은 별도 세션에서 확인한다.

## 0.2.1 승인 처리

- 승인 반영만 요청하면 구현과 기존 증거가 유효한지 대조한 뒤 Ledger를 갱신한다. 같은 테스트를 반복하지 않는다.
- 필수 검토를 실행할 수 없으면 PASS를 보류한다. 다른 차단 사유가 없으면 정식 Review를 새로 만들지 않고 같은 Pack으로 재개한다. 선택적 검토 미실행은 기술 판정과 별도로 알린다.

## pstack 연계

네 진입점은 [선택 기준](skills/j-mode/references/pstack.md)을 공유한다. pstack은 선택 사항이며 설치기에 포함되지 않는다.

- AUTO는 조건에 맞는 판단 원칙을 적용한다.
- SELECTIVE는 복잡한 조사·설계 등에서 필요한 스킬을 선택한다.
- EXPLICIT는 사용자 요청이 있어야 한다. 예를 들어 `$reviewer $interrogate`로 추가 검토를 요청할 수 있다. 역할과 도구 제약이 허용하는 범위에서만 실행한다.

기존 설치본은 위 업데이트 명령으로 갱신한다. 설치 검사는 파일과 상대 경로를 확인한다. 실제 스킬 선택은 실행 환경별로 [행동 시나리오](tests/scenarios.md)를 확인한다.
