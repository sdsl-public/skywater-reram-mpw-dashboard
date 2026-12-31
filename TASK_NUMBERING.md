# 업무 번호 관리 — SkyWater ReRAM MPW

## 번호 형식과 원본 연결

대시보드의 업무 번호는 `PP-NNN` 형식입니다. `PP`는 연구 단계의 두 자리 번호(01~05, 미분류는 00), `NNN`은 그 단계 안의 세 자리 번호(001~999)입니다.

**주요 업무는 `010, 020, 030…`처럼 10단위로 배정합니다.** 중간에 업무를 추가할 때는 `010`과 `020` 사이의 `015`처럼 미사용 번호를 배정합니다. 10의 배수만 허용하는 것은 아니므로 중간 번호도 기존 검증·정렬 기능을 그대로 사용할 수 있습니다.

GitHub의 원래 Issue 번호와 URL은 변경하지 않습니다. 예를 들어 `01-010`은 [Issue #2](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/2)에 연결됩니다. 기존 댓글, 담당자, 일정, 상태, 진행률 및 관련 Issue 링크를 보존합니다.

타임라인, 업무 목록, 칸반, 최근 업무 업데이트와 상세 팝업에는 프로젝트 업무 번호를 표시합니다. 번호로 검색할 수 있으며 기본 업무 정렬은 연구 단계와 업무 번호 순입니다. 칸반은 상태별 열 안에서 이 순서를 사용합니다. 최근 업데이트는 기존처럼 최근 수정 시각 순으로 표시합니다. 번호 변경은 세로 배치 순서에 영향을 주지만, 타임라인 막대의 가로 위치·길이는 시작일·종료일로 결정됩니다.

## 현재 번호표와 일정 — 2026-12-31 반영

화면에는 `02-010`을 `2-1`처럼 줄여 표시합니다. `015` 같은 중간 번호는 전체 번호로 표시합니다. **아래 표가 최신이며, 이후 절의 번호와 일정은 이력 조회용입니다.**

| 업무 번호 | 업무명 | 시작일 | 종료일 | 원본 GitHub Issue |
|---|---|---|---|---|
| 01-010 | ReRAM 칩 관련 자료 수집 | 2026-10-16 | 2026-12-24 | [#2](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/2) |
| 02-010 | EDA Setup | 2026-12-01 | 2026-12-11 | [#3](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/3) |
| 02-020 | PDK Setup | 2026-12-14 | 2026-12-29 | [#8](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/8) |
| 02-030 | AI 환경 구축 | 2026-12-30 | 2027-01-03 | [#18](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/18) |
| 03-010 | RTL·회로 설계, 통합 | 2026-12-23 | 2027-01-10 | [#19](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/19) |
| 03-020 | 레이아웃·검증 | 2027-01-11 | 2027-01-31 | [#20](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/20) |
| 04-010 | Fullchip RTL Design | 2027-02-01 | 2027-04-15 | [#4](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/4) |
| 04-020 | Peripheral Circuit Design | 2027-02-01 | 2027-04-30 | [#5](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/5) |
| 04-030 | Fullchip Integration | 2027-02-15 | 2027-05-31 | [#7](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/7) |
| 05-010 | Fullchip Floorplan & I/O Planning | 2027-06-01 | 2027-06-15 | [#12](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/12) |
| 05-020 | ReRAM Array Layout | 2027-06-01 | 2027-07-15 | [#13](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/13) |
| 05-030 | Peripheral Circuit Layout | 2027-06-01 | 2027-07-31 | [#14](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/14) |
| 05-040 | Digital Implementation & Fullchip Assembly | 2027-06-16 | 2027-08-15 | [#15](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/15) |
| 05-050 | Physical Verification | 2027-06-16 | 2027-08-31 | [#16](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/16) |
| 05-060 | Post-Layout Verification & Sign-off | 2027-07-16 | 2027-08-31 | [#17](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/17) |

사용자 요청으로 03단계에 My Chip을 추가하고 기존 03·04단계를 04·05단계로 옮겼습니다. 이전 `03-010`, `03-020`, `03-040`은 `04-010`, `04-020`, `04-030`이 되었고, 이전 `04-010`~`04-060`은 `05-010`~`05-060`이 되었습니다. `02-030`은 AI 환경 구축에 다시 배정했습니다.

현황판에서 제외한 업무(Issue는 보존하고 `dashboard` 라벨만 제거): 01-020 (#1), 이전 02-030 (#9), 02-040 (#10), 02-050 (#11), 이전 03-030 (#6).

## 이전 번호표 — 2026-10-29

2026-10-29의 10단위 번호 전환과 04단계 업무 추가를 반영한 기준입니다.

| 업무 번호 | 업무명 | 원본 GitHub Issue |
|---|---|---|
| 01-010 | ReRAM 칩 관련 자료 수집 | [#2](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/2) |
| 01-020 | ReRAM 칩 스펙 설정 | [#1](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/1) |
| 02-010 | EDA Environment Setup | [#3](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/3) |
| 02-020 | PDK Setup & Validation | [#8](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/8) |
| 02-030 | Device & ReRAM Model Validation | [#9](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/9) |
| 02-040 | RTL Verification & Synthesis Setup | [#10](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/10) |
| 02-050 | Layout & Verification Flow Setup | [#11](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/11) |
| 03-010 | Fullchip RTL Design | [#4](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/4) |
| 03-020 | Peripheral Circuit Design | [#5](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/5) |
| 03-030 | ReRAM Array Design | [#6](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/6) |
| 03-040 | Fullchip Integration | [#7](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/7) |
| 04-010 | Fullchip Floorplan & I/O Planning | [#12](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/12) |
| 04-020 | ReRAM Array Layout | [#13](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/13) |
| 04-030 | Peripheral Circuit Layout | [#14](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/14) |
| 04-040 | Digital Implementation & Fullchip Assembly | [#15](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/15) |
| 04-050 | Physical Verification | [#16](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/16) |
| 04-060 | Post-Layout Verification & Sign-off | [#17](https://github.com/sdsl-public/skywater-reram-mpw-dashboard/issues/17) |

기존 `EDA 설치` Issue #3을 EDA Environment Setup으로 확장하고, 나머지 02단계 네 업무를 추가한 구성은 유지합니다. 10단위 번호 전환 당시에는 업무를 새로 생성하거나 삭제하지 않았으며, 일정·담당자·상태·진행률·체크리스트는 변경하지 않았습니다. 제목, 본문의 업무 번호 및 업무 번호를 사용한 참조 문구만 갱신했습니다.

## 02단계 일정 — 2026-10-30 반영

사용자 요청에 따라 **02 · PDK·설계 환경의 전체 기간을 2026-11-01~2026-12-20**으로 설정하고, 기존 다섯 Task에 아래 권장 일정을 반영했습니다. 02-010의 기존 날짜는 유지하고 나머지 네 업무의 미정 날짜를 입력했습니다. 업무 번호·원본 Issue·담당자·상태·진행률·체크리스트는 유지하며 공개 요약에 중간 목표와 인계 조건을 추가했습니다.

| 업무 번호 | 업무명 | 시작일 | 종료일 |
|---|---|---|---|
| 02-010 | EDA Environment Setup | 2026-11-01 | 2026-11-14 |
| 02-020 | PDK Setup & Validation | 2026-11-01 | 2026-11-20 |
| 02-030 | Device & ReRAM Model Validation | 2026-11-15 | 2026-12-10 |
| 02-040 | RTL Verification & Synthesis Setup | 2026-11-15 | 2026-12-10 |
| 02-050 | Layout & Verification Flow Setup | 2026-11-21 | 2026-12-20 |

PDK 확보·승인 버전·사용 조건 확인은 EDA 설치와 병행합니다. 11월 14일까지 확보된 기본 모델·라이브러리를 후속 업무에 우선 제공하고, 준비된 자료부터 모델·RTL 검증을 시작합니다. 필수 자료가 미확보된 경우에는 준비 완료로 간주하지 않고 착수 위험을 기록합니다.

**2026-11-30을 03단계 착수 준비 점검일**로 둡니다. MOSFET·인버터·ReRAM 읽기/SET/RESET 기준 예제와 기본 RTL 기능 검증·파형 확인·1차 표준셀 합성을 재현하여, 2026-12-01에 시작하는 03단계에 인계하는 것이 목표입니다. 기본 레이아웃 편집·DRC·LVS 실행 경로와 주요 공정 제약도 11월 말까지 확인합니다. 이 점검은 중간 준비 기준이며 02단계 전체 완료를 뜻하지 않습니다.

12월 1~10일에는 모델의 수렴·초기화·지원 범위와 RTL 제약·오류 조건·회귀 검증·재현성을 보완하고 문서화를 마칩니다. 레이아웃 검증 흐름은 12월 15일까지 PEX·추출 후 시뮬레이션·디지털 배치배선·GDS 출력 및 ReRAM 규칙의 적용 범위를 점검하고, **12월 16~20일을 오류 수정·재실행·공통 환경 재현 확인·문서 인계 기간**으로 사용합니다.

02단계와 03단계는 12월 1~20일에 일부 병행합니다. 03단계 시작일 2026-12-01과 종료일 2027-03-31, 04단계 2027-04-01~2027-06-30은 변경하지 않았습니다. 기본 모델·RTL 환경이 11월 말까지 준비되어야 한다는 조건과 필요한 병렬 투입 인력을 점검하며, 미준비 상태를 임시 동작 모델만으로 검증 완료 처리하지 않습니다. 이번 변경은 02단계 일정과 공개 요약 및 본 문서에 한정하며, 다른 단계 업무·화면 스타일·다른 대시보드·접근 권한 설정은 변경하지 않았습니다.

## 03·04단계 일정 — 2026-10-29 반영

사용자가 승인한 권장 일정을 Issue의 시작일·종료일에 반영했습니다. **03단계는 2026-12-01~2027-03-31**, **04단계는 2027-04-01~2027-06-30**입니다. 단계 막대의 기간은 각 단계 업무의 시작일·종료일을 집계하여 표시됩니다.

| 업무 번호 | 시작일 | 종료일 |
|---|---|---|
| 03-010 | 2026-12-01 | 2027-02-15 |
| 03-020 | 2026-12-01 | 2027-02-28 |
| 03-030 | 2026-12-01 | 2027-02-15 |
| 03-040 | 2026-12-15 | 2027-03-31 |
| 04-010 | 2027-04-01 | 2027-04-15 |
| 04-020 | 2027-04-01 | 2027-05-15 |
| 04-030 | 2027-04-01 | 2027-05-31 |
| 04-040 | 2027-04-16 | 2027-06-15 |
| 04-050 | 2027-04-16 | 2027-06-30 |
| 04-060 | 2027-05-16 | 2027-06-30 |

03단계 기존 네 업무의 번호·Issue·담당자·상태·진행률·체크리스트는 유지했습니다. 통합은 12월부터 시작하며, 2027-03-16~03-31은 오류 수정·회귀 검증·레이아웃 착수용 설계 확정에 사용합니다. 블록별 설계 완료 이후에도 통합 과정의 수정은 각 담당자가 지원합니다.

04단계 여섯 업무는 대기 / 진행률 0% / 담당자 미정으로 신규 등록하고 공개 요약·산출물·체크리스트 및 `dashboard` 라벨을 추가했습니다. 04단계 검증은 블록이 준비될 때부터 병행하며, 전체 칩 구현 목표는 2027-06-15, 최종 검증·내부 승인 목표는 2027-06-30입니다.

일정은 소규모 연구용 시험칩, 분야별 병렬 작업, 11월 말 핵심 사양·기본 모델 실행 환경 확보를 전제로 한 내부 설계 목표입니다. 실제 MPW 접수일·제작·입고일을 의미하지 않으며, 05·06단계 일정은 공급사 일정과 별도로 조율합니다. 2026-10-29의 03·04단계 일정 반영 당시에는 01·02단계 기존 일정과 다른 대시보드를 변경하지 않았으며, 02단계의 최신 일정은 위 2026-10-30 반영 내용을 따릅니다. 이후 일정 변경 시 원본은 각 Issue이며 이 표도 함께 갱신합니다.

## 새 업무 등록

1. 해당 단계의 열린·종료된 업무, 미승인 업무 및 아래 변경 이력을 모두 확인합니다. 과거에 사용한 번호는 재사용하지 않습니다. 번호는 자동 발급되지 않습니다.
2. **끝에 추가:** 마지막 사용 번호보다 큰 다음 10단위 번호를 선택합니다. 예: `02-050` 다음은 `02-060`, `02-055`가 마지막이면 `02-060`.
3. **중간에 추가:** 양옆 업무 번호 사이의 미사용 번호를 선택합니다. 예: `01-010`과 `01-020` 사이에는 `01-015`, 그 사이에 다시 추가할 때는 `01-012` 등. 예시 번호도 실제 사용 여부를 먼저 확인합니다.
4. 업무 등록 양식의 **연구 단계**와 **업무 번호**를 입력합니다. 예: 단계 `02`, 업무 번호 `02-060`.
5. 제목은 `[TASK] 02-060 업무명` 형식을 권장합니다. 제목과 업무 번호 필드를 모두 사용하면 두 값이 같아야 합니다.
6. 관리자가 공개 내용을 확인한 뒤 `dashboard` 라벨을 붙이면 대시보드에 게시됩니다.

2026-12-31 기준으로 끝에 추가할 다음 번호는 **`01-030`, `02-060`, `03-030`, `04-040`, `05-070`**입니다.

중간에 미사용 정수 번호가 남지 않거나 999를 넘게 되면 임의로 중복 번호나 네 자리 번호를 만들지 않습니다. 관리자와 별도 표시 순서 도입 또는 번호 체계 조정을 먼저 검토합니다.

## 유지 규칙

- 완료·취소·정렬·일정 변경으로 기존 번호를 자동 재배정하지 않습니다. 종료된 업무 번호와 변경 전 번호도 다시 사용하지 않습니다.
- 번호는 화면의 행 위치나 GitHub Issue 생성 순서에서 매번 계산하지 않고, Issue 제목 또는 본문의 `### 업무 번호`에 저장된 값을 사용합니다.
- 기존 업무는 제목에 번호가 있으면 인식합니다. 새 양식에서는 업무 번호 필드가 필수입니다.
- 중복 번호, 잘못된 형식, 단계와 다른 번호, 제목·본문 번호 불일치는 데이터 추출 검사에서 오류로 처리합니다. 문제를 고치기 전에는 새 배포를 중단하고 기존 공개 페이지를 유지합니다.
- 관리상 번호 변경이 필요한 경우에는 제목·본문 번호와 관련 참조 문구를 함께 수정하고, 변경 전후 대응표를 남깁니다. 업무 단계를 옮길 때는 연구 단계도 함께 갱신합니다.
- 번호가 앞선다고 반드시 먼저 완료해야 하는 것은 아닙니다. 실제 일정과 선행 관계는 업무 내용·날짜에서 관리하며 병렬 진행이 가능합니다.
- 번호가 없는 과거 자료는 호환성을 위해 GitHub Issue 번호로 표시됩니다. 현재 등록된 17개 업무는 모두 프로젝트 업무 번호가 지정되어 있습니다.
- 현재 번호 중복 검사는 `dashboard` 라벨이 붙은 공개 대상 Issue를 기준으로 합니다. 미승인·삭제된 업무나 변경 전 번호의 재사용 방지는 자동 검사가 아니므로 관리자 검토 시 변경 이력까지 확인해야 합니다.

## 번호 변경 이력 — 2026-10-29

사용자 요청에 따라 기존 업무 순서를 유지하면서 11개 Task 번호를 10단위로 전환했습니다. 아래 **이전 번호는 이력 조회용이며 신규 업무에 재사용하지 않습니다.** GitHub Issue 번호와 URL은 그대로입니다.

| 이전 번호 | 새 번호 | 원본 Issue |
|---|---|---|
| 01-001 | 01-010 | #2 |
| 01-002 | 01-020 | #1 |
| 02-001 | 02-010 | #3 |
| 02-002 | 02-020 | #8 |
| 02-003 | 02-030 | #9 |
| 02-004 | 02-040 | #10 |
| 02-005 | 02-050 | #11 |
| 03-001 | 03-010 | #4 |
| 03-002 | 03-020 | #5 |
| 03-003 | 03-030 | #6 |
| 03-004 | 03-040 | #7 |

## 검증

`tests/test_task_codes.py`는 코드 형식·단계 일치, 제목/본문 일치, 중복, 정렬, 기존 번호의 안정성 및 원본 Issue 링크 유지를 검사합니다. 기존 일정·진행률·공개 범위 검증도 유지됩니다. `010, 015, 020` 같은 간격 번호는 기존 세 자리 코드 검증·정렬을 사용하며, 번호 전환과 이번 일정 반영에서 데이터 추출·화면 렌더링 코드는 변경하지 않았습니다.

이 번호 체계와 일정 반영은 SkyWater ReRAM MPW 저장소에만 적용했습니다. 다른 프로젝트와 템플릿은 변경하지 않았습니다.
