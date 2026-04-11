# 코리아 레벨업 (KOREA LEVEL UP) — 통합 마스터 제작 지침서 v2.5

```
문서 버전: v2.5
최종 수정: 2026.04.08
채널명: 코리아 레벨업 (KOREA LEVEL UP)
핸들: @KoreaLevelUp
제작 도구: Grok AI T2V (Imagine/Aurora) + Claude
```

본 지침서는 채널 운영 가이드(v1.0)와 Grok T2V 씬 제작 지침(V2.0/통합 마스터),
실전 제작 메모리를 하나로 통합한 최종 운영 문서다.
소재 발굴부터 대본, 씬 변환, TTS, 썸네일, 업로드까지 전 과정을 커버한다.

---

## PART 1 — 채널 정체성 & 브랜딩

### 1-1. 핵심 포지셔닝

대한민국의 글로벌 위상 상승을 팩트 기반으로 전달하는 오리지널 콘텐츠 채널.
기존 국뽕 채널의 감정 드라이브 + 검증된 정보 + 오리지널 제작의 결합.
모든 콘텐츠는 당일 또는 전일 톱 트렌딩 뉴스 1건을 단일 주제로 다룬다.
**주제 혼합 금지** — 하나의 이슈에 집중해야 시청 완주율이 올라간다.

### 1-2. 채널 마스코트: 백호(白虎)

**[정체성]**
- 이름: 백호 (Baekho)
- 종: 흰 호랑이
- 역할: 모든 영상의 진행자/내레이터/대한민국 대변인
- 성격: 자신감 있고 쿨한 대변인. 때로 분노, 때로 통쾌, 때로 당당한 웃음.

**[고정 외형 — Grok T2V 씬 프롬프트용 (영문) — 토씨 하나 바꾸지 말 것]**
```
Baekho (cute chibi white tiger mascot with silver-gray forehead stripes,
wearing sleek black aviator sunglasses with lens flare, normal tiger nose,
wearing modernized dark navy Korean hanbok jacket with golden geometric
embroidery, anatomically correct two arms only)
```

⚠️ **절대 규칙:**
- 코는 반드시 "normal tiger nose" — 태극 무늬 코 사용 금지 (Grok 렌더링 오류 원인)
- "anatomically correct, two arms only" 필수 — 팔 중복 방지
- 단순 제스처만 지시 (복잡한 손동작 → 팔 복제 아티팩트 발생)
- "same" / "동일" / "(동일 블록)" 표현 절대 금지 — 매 씬 풀 블록 복붙

**[감정 표현 세트 — 8종]**
| # | 감정 | 묘사 |
|---|---|---|
| 1 | angry (분노) | 이빨 드러내며 으르렁, 선글라스 위로 올림 |
| 2 | shocked (당황) | 입 벌리고, 선글라스 삐뚤어짐 |
| 3 | confident (자신감) | 팔짱, 씩 웃음, 선글라스 반짝 |
| 4 | moved (감동) | 눈물 한 방울, 미소 |
| 5 | smug (비웃음) | 한쪽 눈썹 올림, 코웃음 |
| 6 | celebrating (환호) | 양손 번쩍, 환한 웃음 |
| 7 | cool_ignore (쿨한 무시) | 고개 돌림, "누구세요?" 포즈 |
| 8 | thumbs_up (엄지척) | 엄지 올림, 큰 미소 |

### 1-3. 상대국 캐릭터 시스템

**[국기공(Flag-ball) 기본형 — Grok T2V용 영문]**
```
[국가] Flag-ball ([국기 상세 묘사], big [감정] cartoon eyes,
[전통의상/소품], anatomically correct two arms only)
```

**국가별 고정 소품:**
- USA: Stars and Stripes flag texture, eagle cap, aviator sunglasses
- UAE: UAE flag texture (red vertical stripe left, green white black horizontal), white Keffiyeh headdress, white thobe collar
- Saudi: Saudi flag texture (green with white Arabic script and sword), red-and-white checkered Shemagh, white thobe
- Japan: Hinomaru flag texture, samurai helmet 또는 단정한 안경+정장
- Indonesia: Indonesian flag texture, songkok hat
- China: Chinese flag texture, panda ears headband
- Germany: German flag texture (black red gold horizontal), monocle, Pickelhaube
- Poland: Polish flag texture, military beret
- India: Indian flag texture, turban
- Iran: Iranian flag texture, military beret with medals, thick beard

**[강대국 지도자 캐릭터 — 캐리커처 전용]**
실존 인물 사실적 얼굴 묘사 절대 금지. 반드시 과장된 만화적 캐리커처로만 표현.

핵심 규칙:
1. 이름 직접 명시 필수 ("caricature of Donald Trump" 식)
2. 얼굴 = 캐리커처, 양복 = 해당 국가 국기 패턴
3. 짧은 대사는 한 씬에 묶어서 빠른 lightning whip pan POV 전환

**[주요 캐릭터 앵커]**

트럼프:
```
USA President Trump caricature (exaggerated cartoonish caricature of Donald Trump,
orange-tanned skin, signature golden combover hair, pursed pouty lips, oversized
bright red extra-long silk necktie, suit covered entirely in American Stars and
Stripes flag pattern, short stubby fingers, anatomically correct two arms only)
```

마크롱:
```
France President Macron caricature (exaggerated cartoonish caricature of Emmanuel Macron,
sharp jawline, prominent cheekbones, neatly swept-back dark brown hair with gray temples,
thin diplomatic smile, suit covered entirely in French tricolor flag pattern with blue white
red vertical stripes, red Legion of Honor ribbon on chest, anatomically correct two arms only)
```

### 1-4. 타겟 시청자
- 핵심층: 30~50대 한국인 남성
- 확장층: 20대 후반 남성, 해외 거주 한인
- 시청 환경: 모바일 세로형(9:16) 중심, 출퇴근 시간대 소비

### 1-5. 콘텐츠 섹션
| 섹션 | 색 | 주제 |
|---|---|---|
| K-방산 | 🔴 레드 | 무기 수출, 방위산업, 군사 기술 |
| K-반도체 | 🔵 블루 | 반도체 전쟁, 기술 패권, 수출 |
| K-문화 | 🟡 골드 | 한류, K-팝, K-드라마, 한식 |
| K-기업 | ⚪ 화이트 | 삼성, 현대, LG 등 글로벌 성과 |
| K-스포츠 | 🟢 그린 | 한국 선수 해외 활약, 국제대회 |

---

## PART 2 — 스토리 설계 공식

### 2-1. 4박자 공식 (모든 영상의 뼈대)

```
갈등/굴욕 → 반전 → 줄세우기 → 사이다
```

단계별 비중은 조절 가능하지만 **순서는 고정**.

| 단계 | 비중 | 내용 | 백호 표정 |
|---|---|---|---|
| 1. 갈등/굴욕 | 0~20% | 적대국이 한국을 무시, 무리한 요구 | angry / shocked |
| 2. 반전 | 20~50% | 예상치 못한 우방국 등장, 압도적 숫자 | shocked → confident |
| 3. 줄세우기 | 50~80% | 연쇄 러브콜, 처음 무시하던 국가 태도 전환 | confident, smug |
| 4. 사이다/마무리 | 80~100% | 갈등국 사과/후회 → 쿨한 무시 | cool_ignore → thumbs_up |

**훅(Hook)은 반드시 씬 1에서 작동해야 한다. 씬 1이 지루하면 나머지는 의미 없다.**

### 2-2. 변형 공식 (4박자 매너리즘 방지)
- **역전극**: 한국이 초반 약자 → 기술력으로 역전
- **비교극**: A국 vs B국 vs 한국 삼자 비교 → 한국 압승
- **타임라인**: 과거 무시 → 현재 반전 → 미래 전망
- **해외반응**: 외국 전문가/미디어 실제 반응 인용 → 팩트 강화
- **의리극**: 한국이 먼저 도움 → 위기 시 우방이 보답

### 2-3. 훅(Hook) 설계 원칙
| 유형 | 예시 |
|---|---|
| 충격 숫자 훅 | "100조?!" "절반 가격?!" |
| 갈등 대사 훅 | "야, 한국! 돈 없어 배째!" |
| 질문 훅 | "50도에서 되는 전차가 있다고?" |
| 반전 훅 | 결론을 먼저 보여주고 "어떻게 이렇게 됐냐면—" |

---

## PART 3 — 대본 작성 규칙

### 3-1. 기본 원칙
- 분량: 1분 쇼츠 기준 25~35문장 (대사+내레이션 합산)
- 대사 길이: 한 문장 최대 15음절. 짧을수록 좋다.
- 대화 비율: 내레이션 최소화. CTA 1줄 외 전부 대화로 진행.
- 화자 표기: 친구 호칭 — "국아", "유이", "아랍아", "일본아" 식
- 백호 역할: 한국 측 대변인. 쿨하고 여유로운 톤. 절대 흥분 안 함.
- **하나의 이슈만 다룬다: 주제 혼합 금지**

### 3-2. 어투/톤

**기본 톤**: 친구한테 이야기하는 반말 구어체
**감정 강도**: 뉴스 앵커가 아니라 술자리에서 흥분해서 말하는 느낌

밈/슬랭 적극 활용: "현타", "배째", "오열각", "실화냐", "잣됐네"
감탄사 자연스럽게: "엥?", "헐", "하...", "뭐지? 꿈인가?"
초단문 대사 적극 활용: "아니." "넌 빠져." "알겠어..."

**대사 자체가 코미디여야 한다** — 비주얼이 아니라 대사만 읽어도 웃겨야 한다.

**점층법 에스컬레이션**: "1조?" "아니." "10조?" "아니." "100조." "뭐?!"
**태도 급변 코미디**: 거만 → 상황 바뀌면 180도 비굴

**국가별 코믹 말투:**
| 국가 | 톤 |
|---|---|
| 미국 | 건성 + 무책임 ("그건 너네가 알아서 해야지") |
| 일본 | "~데스" 말버릇, 잘난 척→쩔쩔 |
| 인니 | 거만→비굴 급변 |
| UAE/아랍 | 착하고 의리 ("우린 깐부잖아") |
| 사우디 | 돈 자랑 급한 부자 ("계좌번호 알려줘. 입금부터 할게") |
| 영국 | 점잖은 체하다 급해지는 갭 |

### 3-3. 팩트 앵커 (Fact Anchor)
- 모든 대본에 최소 1회, 최대 2회 삽입
- 위치: 반전 구간 직후 또는 사이다 구간 직전
- 형식: "실제로 [출처]에 따르면, [팩트]입니다."
- 영상 설명란에 출처 URL 필수 기재

### 3-4. 대본 템플릿
```
[영상 제목]
[섹션]
[소재 출처]

[장면 1 - 갈등/훅]
갈등국: "대사"
한국(백호): "대사"
(백호 표정: angry)

[장면 2 - 반전]
우방국: "대사"
(백호 표정: shocked → confident)

[장면 3 - 줄세우기]
국가A: "대사"
(백호 표정: smug, 팔짱)

[장면 4 - 사이다]
갈등국: "대사" (사과/후회)
한국(백호): "대사" (쿨한 무시)
(백호 표정: cool_ignore)

[CTA]
"대한민국이 자랑스럽다면 좋아요 눌러주세요."
(백호 표정: thumbs_up)

[팩트 앵커] + [출처] URL
```

### 3-5. 대본 → 씬 변환 전 필수 확인
- [ ] 대본의 모든 대사 줄 번호를 매겼는가?
- [ ] 각 줄이 NAR/DLG인지 구분했는가?
- [ ] 4박자 구조를 따르는가?
- [ ] 팩트 앵커가 1회 이상 포함되어 있는가?
- [ ] 15음절 제한을 지켰는가?
- [ ] 훅이 첫 3초에 위치하는가?
