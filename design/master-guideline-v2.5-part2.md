# 마스터 지침서 v2.5 — Part 2 (씬 변환 / TTS / 썸네일 / 워크플로우)

---

## PART 4 — Grok T2V 씬 변환 지침 (핵심 엔진)

### 4-1. 씬(Scene) 강제 분리 원칙

**Grok AI 핵심 전제**: 화자가 섞이거나, 씬 길이가 길어지거나, 설명과 연기를 한 프롬프트에 넣으면 렌더링이 망가진다. **씬을 아끼지 말고 반드시 잘게 쪼갠다.**

**NAR/DLG 절대 분리 규칙**
- NAR 씬 = 내레이터만 말함 + 캐릭터는 무성 과장 리액션만
- DLG 씬 = 캐릭터만 말함 (립싱크) + 내레이터 없음
- 한 씬에 내레이터와 캐릭터가 번갈아 말하는 것 절대 금지
- 이 규칙으로 씬 개수가 1.5배~2배 늘어나는 것이 정상

**씬 길이 규칙**
- 타겟: 씬당 4~10초 (5~6초가 가장 안정적)
- 10초 절대 초과 금지
- 10초 넘으면 반드시 2개 씬으로 분리
- **글자 수 교차검증**: 씬 배정된 초 × 5 = 최대 허용 글자 수

**짧은 대사 묶기 규칙**
- 짧은 대사(10글자 이하) 2~3줄은 한 씬에 묶어서 빠른 lightning whip pan POV 전환
- 씬을 나눠야 하는 건 "대사가 길어서"이지 "화자가 바뀌어서"가 아님

**씬 목적 분명화** — 각 씬은 반드시 아래 3가지 중 하나:
1. 정보 전달 씬: 인포그래픽, 전광판, 지도, 수치 변화
2. 감정 폭발 씬: 분노/충격/패닉/반격 + 카메라 흔들림 + 환경 반응
3. 풍자/해학 씬: 보조 캐릭터, 배경 오브젝트가 리액션 개그 수행

### 4-2. 씬 프롬프트 구조 (씬 1개의 완전한 뼈대)

```
⓪ [Timing] 씬 내부 초 단위 타이밍 구성
① BGM 금지 선언 (5회 반복)
② [Visuals] NAR/DLG 선언 + 스타일 고정
③ [Character POV Background] 배경 풀 묘사
④ 캐릭터 앵커 풀 복붙 + 액션
⑤ 파티클/이펙트 리스트
⑥ Camera 지시
⑦ 대사 (음절 분절 + 감정 지시)
⑧ [Style & Camera] 고정 블록
⑨ SFX 구체 지정
⑩ 자막 방지 문구
⑪ [Voice Instructions] 고정 블록
```

**[⓪ Timing 형식]**
```
[Timing]
0-3sec: (첫 번째 액션/대사)
3-5sec: (전환 효과)
5-8sec: (두 번째 액션/대사)
8-10sec: (마무리 — 리액션, zoom in, 여운)
```

**[① BGM 금지 선언 — 매 씬 상단 고정]**
```
**ABSOLUTELY NO BACKGROUND MUSIC WHATSOEVER. STRICTLY FORBIDDEN.
BACKGROUND MUSIC IS COMPLETELY PROHIBITED. ONLY PURE VOICE AND
SOUND EFFECTS ALLOWED. NO MUSIC AT ALL.**
```

**[② Visuals 선언]**

NAR 씬:
```
[Visuals: Pure off-screen voice-over narration only. No character
speaks or lip-syncs at all. Highly detailed premium 2D animation
caricature style, bold black outlines, vibrant saturated colors,
dramatic cinematic lighting with strong rim light and deep shadows.
```

DLG 씬 (1명):
```
[Visuals: Character speaks with lip-sync. ONE character — [이름].
Highly detailed premium 2D animation caricature style, bold black
outlines, vibrant saturated colors, dramatic cinematic lighting
with strong rim light and deep shadows.
```

DLG 씬 (2명):
```
[Visuals: Characters speak with lip-sync. TWO characters — [A] and [B].
Highly detailed premium 2D animation caricature style, bold black
outlines, vibrant saturated colors, dramatic cinematic lighting.
POV SEPARATION:
```

**[③ Background 풀 묘사 규칙]** — "office background" 식 대충 쓰기 절대 금지. 5가지 요소 필수:
1. 장소 (구체적 공간)
2. 핵심 오브젝트 (대사 내용과 연결)
3. 움직이는 요소 (최소 2개)
4. 사건 반응 요소 (대본 의미를 시각화)
5. 해학적 리액션 요소 (코믹 과장)

**[⑧ Style & Camera 고정 블록]**
```
[Style & Camera] Highly detailed premium 2D animation caricature
style, bold black outlines, vibrant saturated colors, Hyper-realistic,
8k resolution, shot on Canon EOS R5, cinematic dramatic lighting,
intense particle effects, high dynamic range, dynamic motion blur.
```

**[⑩ 자막 방지 문구 — 필수]**
```
No subtitles, no captions, no on-screen text transcription
of dialogue or narration.
```

**[⑪ Voice Instructions 고정 블록]**
```
[Voice instructions] Voice instructions: Must use only natural
Korean language. Native Korean pronunciation only. Crystal clear
enunciation and excellent diction. Natural Korean intonation and
rhythm. No foreign accent whatsoever. Sounds exactly like a
professional Korean voice actor. Speaks with natural conversational
pacing and dynamic acting energy, no mumbling or slurring. High
clarity Korean audio, perfect lip-sync, professional broadcast
quality pronunciation, clear Korean pronunciation, no slurring,
perfect native intonation, studio quality recording, completely
noise-free, zero background noise.
```

### 4-3. 대사 작성 & 립싱크 최적화

**씬당 대사 글자 수 제한 — 절대 규칙**
```
10초 씬 = 최대 50글자
 8초 씬 = 최대 40글자
 6초 씬 = 최대 30글자
 4초 씬 = 최대 20글자
```

**발음 최적화**: "%" → "퍼센트", "천궁-II" → "천궁-투"
**금액 표기**: 달러($) 표기 금지 — 한국 원화 기준 ("억 원", "조 원")
**온스크린 텍스트**: 한글 깨짐 많음 → 영문으로 쓰는 게 안전

**코믹 보이스 프롬프트 필수 키워드**:
`over-the-top / goofy / silly / cartoonish / high-pitched / squeaky / nasal / bouncy / energetic / mischievous`

**국가별 시그니처 코믹 보이스**:
| 국가 | 보이스 |
|---|---|
| 일본 | over-the-top goofy high-pitched squeaky nasal |
| 미국 | cartoonishly deep lazy goofy drawl |
| 반군/빌런 | silly whiny bratty high-pitched taunting |
| UAE/아랍 | bouncy earnest energetic loyal buddy tone |
| 사우디 | over-the-top loud flashy fast-talking rich-guy |
| 백호 | bright, bouncy, playful cartoon voice with cool swagger |

### 4-4. 공간 분리 — POV 기법

```
[Character A POV Background: 구체적 배경]
(캐릭터 A 앵커 + 액션)
(전환 효과)
[Character B POV Background: 구체적 배경]
(캐릭터 B 앵커 + 액션)
```

**POV 전환 시 대사 순서 — 절대 규칙**:
1. 캐릭터A POV → 캐릭터A가 대사
2. 전환 효과 (1~2초)
3. 캐릭터B POV → 캐릭터B가 대사

**전환 효과 다양화 — 연속 2씬 같은 효과 쓰지 않기**
| 효과 | 적합한 씬 |
|---|---|
| Lightning flash whip pan | 긴장/충격 전환 |
| Smooth cinematic crossfade | 부드러운 감정 전환 |
| Comic zoom-out-zoom-in | 코믹한 빠른 전환 |
| Dramatic iris wipe | 원형으로 닫히며 전환 |
| Smash cut with screen shake | 충격 컷 |
| Whoosh speed lines transition | 속도감 전환 |
| Cartoon poof cloud transition | 코믹 연기 전환 |
| Glitch static transition | 위기/에러 전환 |
| Swipe wipe left/right | 방향성 전환 |
| Cartoon star burst transition | 팡 터지며 전환 |

### 4-5. Stop & Speak (액션 충돌 방지)
대사 직전 반드시 삽입: `He completely stops moving and speaks.`

### 4-6. 배경 연기 규칙
- 모든 씬 배경에 최소 2개 이상의 움직임 필수
- 배경 오브젝트는 대사와 감정에 맞춰 반응

감정별 배경 반응:
- 위기 = 경고등 점멸, 사이렌, 전광판 오류
- 분노 = 벽 균열, 책상 흔들림, 연기, 붉은 조명
- 당황 = 식은땀, 서류 날림
- 굴욕 = 배경 캐릭터 수군거림, 코믹 정적

### 4-7. 대본 → 시각 번역
```
"기름값 폭등" → 주유기 숫자 폭주, 전광판 급상승
"관세 폭탄" → 하늘에서 'TARIFF' 도장 쾅쾅 떨어짐
"협상 결렬" → 회담 테이블 균열, 문 쾅 닫힘
"정전" → 도시 블랙아웃, 신호등 깜빡, 스파크
"시장 폭락" → 숫자판 추락, 그래프 붕괴, 군중 패닉
```

### 4-8. 플랫폼 안전 규칙
- ❌ 현실적 전쟁/미사일/폭발/총격 비주얼
- ✅ 대체: 유머러스한 만화적 비유 (미사일 → 거대 레킹볼, 폭발 → 가스 꺼지는 카툰 이펙트)
- ❌ 실존 정치인/군인 사실적 얼굴 묘사
- ✅ 대체: 과장된 캐리커처만 허용

### 4-9. Grok 렌더링 하드 룰
1. 파일명은 반드시 영문 (한국어 파일명 → 로딩 실패)
2. 모든 시각 묘사는 영문 (한국어 묘사 → 렌더링 깨짐)
3. "same" / "동일" / "(동일 블록)" 절대 금지 → 매 씬 풀 블록 완전히 새로 작성
4. 캐릭터 묘사 1글자라도 다르면 다른 인물로 렌더링됨 → 100% 동일 복붙 필수
5. 블러 방지: 부정형("~하지 않은") 대신 긍정형("~한")으로 묘사
6. 태극기 간소화: "Korean Taegeuk symbol mark" 수준으로. Full flag 대신 심볼 사용.
7. 백호 코: "normal tiger nose" 고정 (Taegeuk nose 금지)
8. BGM 금지문 5회: 매 씬 상단에 고정 삽입

### 4-10. 씬 변환 후 필수 검증 SELF-CHECK
```
[ ] 대본 전체 줄 → 씬, 누락 없음
[ ] NAR/DLG 완전 분리, 혼합 씬 없음
[ ] "same/동일/(동일)" → 0건
[ ] 백호: 풀 묘사 매 씬, normal tiger nose
[ ] 국기공: 풀 묘사 매 씬 (국기+의상 상세)
[ ] 모든 씬 영문 배경 묘사 완비
[ ] 빈 배경/추상 배경 없음
[ ] 씬 연속성 (장소 흐름 자연스러운가)
[ ] Style & Camera 풀 블록 매 씬
[ ] Voice Instructions 풀 블록 매 씬
[ ] BGM 금지 5회 매 씬
[ ] POV 분리 — 다중 캐릭터 씬 전부
[ ] POV 대사 순서 — A POV→A 대사→전환→B POV→B 대사
[ ] 전환 효과 다양화 — 연속 2씬 같은 효과 없음
[ ] "two arms only" 매 캐릭터
[ ] [Timing] 블록 매 씬
[ ] 글자 수 50자 이내 매 씬
[ ] 자막 방지 문구 매 씬
[ ] 파티클 씬별 구체 지정
[ ] 카메라 무브 씬별 구체 지정
[ ] SFX 씬별 구체 지정
[ ] 해학적 비주얼 포함
[ ] 플랫폼 안전 (현실적 폭력 없음, 전부 카툰)
```

---

## PART 5 — 오디오 제작

코리아 레벨업은 별도 TTS 스크립트 제작 안 함.
Grok T2V가 자체 오디오(보이스 + SFX) 생성.
씬 프롬프트 내 보이스 지시로 캐릭터 음성 통제.

**내레이터 기본 톤**:
```
(Speaks extremely fast and hyper-energetically, like a super hyped
Korean YouTube Shorts narrator on caffeine, rapid-fire delivery,
full of playful sarcasm and explosive energy, dynamic lively acting,
no foreign accent whatsoever)
```

---

## PART 6 — 썸네일 & 메타데이터

### 제목 공식 (3종)
- **충격형**: [대상]이 [행동]한 진짜 이유
- **대비형**: [A]는 울고 [B]는 웃었다
- **숫자형**: [숫자]조 [결과]

제목 규칙: 30자 이내 / 숫자 아라비아 / 감정 단어 1개 이상 / ? 또는 ! 로 끝내기

### 썸네일 레이아웃 (9:16)
```
┌──────────────────────┐
│                      │
│  😱 백호 (리액션)     │ ← 좌측: 백호 큰 리액션 (면적 40%+)
│                      │
│         94조          │ ← 우측 상단: 핵심 숫자 (초대형)
│      전세계가 줄섰다    │ ← 우측 하단: 한 줄 카피
│                      │
└──────────────────────┘
```
- 텍스트: 최대 8자 / 노란/흰 + 검정 테두리

---

## PART 7 — 워크플로우

```
STEP 1: 소재 발굴 (당일/전일 톱 트렌딩 뉴스)
STEP 2: 리서치 & 다각도 분석
STEP 3: 콘텐츠 기획보고 제출
STEP 4: 승인
STEP 5: 대본 작성 (줄 번호 + NAR/DLG 구분 → txt 파일)
STEP 6: Grok T2V 씬 변환 (1:1 라인 체크 + SELF-CHECK → txt 파일)
STEP 7: Grok Imagine에서 T2V 렌더링 (720p, 최대 10초/클립)
STEP 8: 편집 & 조립 (클립 + 오디오 + SFX + 자막 + 후킹 자막)
STEP 9: 썸네일 & 메타데이터
STEP 10: 최종 검수 & 업로드
```

---

## PART 8 — 레드라인 (절대 금지 사항)

1. ❌ 날조 금지: 없는 뉴스, 가짜 해외반응, 조작 통계
2. ❌ 인종/민족 비하 금지: 비판 대상은 "정부 정책"/"특정 사건"이지 "국민 전체"가 아님
3. ❌ 실존 인물 사실적 묘사 금지 → 과장 캐리커처만 허용
4. ❌ 타 채널 복제 금지
5. ❌ 근거 없는 과장 금지: "세계 최초", "역대급"은 팩트 뒷받침 시만
6. ❌ 정치적 편향 금지: 이 채널의 주제는 "대한민국"이지 "정치"가 아님
7. ❌ 현실적 전쟁/폭력 비주얼 금지 → 만화적 유머 비유로 대체 필수

---

## PART 9 — 부록

### Grok Imagine (X Premium) 사양
- 엔진: Aurora
- 해상도: 720p
- 최대 클립 길이: 10초
- 확장: Extend from Frame으로 15초까지 가능
- 오디오: 자동 생성 (Voice + SFX)

### 씬 프롬프트 금지 사항 총정리
```
❌ 내레이션과 대화를 한 프롬프트에 섞기
❌ 10초 초과 씬
❌ "same" / "동일" / "(동일 블록)" 사용
❌ 캐릭터가 움직이면서 동시에 바로 말하기
❌ 대사를 한 줄로 길게 몰아쓰기
❌ 배경을 정지 이미지처럼 두기
❌ POV 분리 없이 2명 이상 같은 공간에 섞기
❌ 한국어 파일명
❌ 한국어로 된 시각 묘사 (영문 필수)
❌ 부정형 묘사 (블러 유발)
❌ 백호 코에 태극 무늬
❌ 현실적 전쟁/폭발/총격 비주얼
```

### Claude 작업 시 출력 파일 규칙
- 대본 → txt/md 파일 (한국어)
- Grok T2V 씬 프롬프트 → txt 파일 (영문 시각 묘사 + 한국어 대사)
- 모든 파일명은 영문으로

---

마지막 업데이트: 2026.04.08
