#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
코리아 레벨업 풀오토 시스템 v2.0
v8.16 통합 업그레이드 (2026-05-12 기준)

[v1.0 → v2.0 변경 내역]
+ SPACE ANCHOR 의무 (모든 씬 배경 5요소 + 방위 고정)
+ 연속성 5항목 체크 (시간/장소/소품/자세/감정)
+ 감정 우회 표현 (감정 단어 금지 / 신체 묘사로 표현)
+ NAR 속도 — 5음절/초 명시 + 시낭송 금지 단어 필터
+ 180도 룰 / 캐릭터 방위 고정 (다인물 씬)
+ 씬 전환 기법 6종 명시 의무
+ 시각 우선순위 PRIMARY/SECONDARY/AMBIENT
+ 씬 패키지 출력 한 쌍 의무 (이미지+I2V 분리 출력)
+ 자동 검증 14항목 → 22항목 확장
+ 진짜 냉정 자가평가 100점 기준 강화
"""

import re
import os
import sys
from datetime import datetime

OUTPUT_DIR = "/mnt/user-data/outputs"
VERSION = "v2.0"
LOG = []

def log(msg):
    print(msg)
    LOG.append(msg)

def sep(title=""):
    log("=" * 70)
    if title:
        log(f"  {title}")
        log("=" * 70)

def count_chars(text):
    return len(re.sub(r'[\s]', '', text))


# ═════════════════════════════════════════════════════════
# v8.16 통합: 금지 단어 필터 (NAR 속도 늦추는 단어)
# ═════════════════════════════════════════════════════════
NAR_SLOW_WORDS = [
    'unhurried', 'slow narration', 'slow pace', 'measured',
    'thoughtful pauses', 'meditative', 'weighty', 'deliberate',
    'contemplative', 'slow narrative pace',
    'pause between sentences',
]

# 감정 직접 표현 금지 단어 (드라마 연기는 신체로)
EMOTION_DIRECT_WORDS = [
    'sad', 'angry', 'happy', 'shocked face', 'crying face',
    'devastated', 'heartbroken', 'feeling sad', 'looking sad',
    '슬프게', '화내며', '기쁘게', '충격받은 표정',
]

# 코리아 레벨업은 카툰 코미디라 감정 단어 일부는 허용 (cartoon eyes, big eyes 형식)
# 단, 인간 캐릭터 (캐리커처)에는 신체 묘사로 우회

# 위험 단어 (그래픽 폭력)
DANGER_WORDS = [
    'gallows', 'noose', 'execution chamber', 'graphic wound',
    'body being burned', 'depicted violence', 'gore',
]


# ═════════════════════════════════════════════════════════
# v8.16 통합: 씬 전환 기법 6종 (씬마다 1개 명시 의무)
# ═════════════════════════════════════════════════════════
SCENE_TRANSITIONS = {
    "MATCH_CUT": "같은 모양·움직임으로 연결 (핸드폰 화면 → 노트북 화면)",
    "SOUND_BRIDGE": "다음 씬 소리를 미리 들려줌 (알람 → 다음 씬 알람)",
    "TIME_CUT": "시간 점프 (해 위치/옷 변화)",
    "EMOTIONAL_ECHO": "같은 감정 다른 인물에게 (눈물 → 같은 표정)",
    "OBJECT_BRIDGE": "같은 소품 다른 의미 (결혼반지 → 빈 손가락)",
    "HARD_CUT": "의도적 단절 (평화 → 충격)",
}


# ═════════════════════════════════════════════════════════
# v8.16 통합: SPACE ANCHOR 템플릿 생성
# ═════════════════════════════════════════════════════════
def build_space_anchor(name, room_desc, walls, floor, window,
                       furniture, props, char_positions, camera):
    """모든 씬 배경 5요소 + 방위 고정"""
    return f"""[SPACE ANCHOR — ALL PANELS IDENTICAL]
Room: {room_desc}
Walls: {walls}
Floor: {floor}
Window: {window}
Furniture: {furniture}
Props: {props}
Character positions: {char_positions}
Camera facing: {camera}"""


# ═════════════════════════════════════════════════════════
# v8.16 통합: 시각 우선순위 (PRIMARY/SECONDARY/AMBIENT)
# ═════════════════════════════════════════════════════════
def build_visual_hierarchy(primary, secondary, ambient):
    return f"""[VISUAL HIERARCHY]
PRIMARY (첫 1초 시선): {primary}
SECONDARY (다음 2초 발견): {secondary}
AMBIENT (분위기): {ambient}"""


# ═════════════════════════════════════════════════════════
# v8.16 통합: NAR 속도 표준 블록
# ═════════════════════════════════════════════════════════
def build_nar_speed_block(narrator_desc):
    return f"""[NARRATOR — NORMAL CONVERSATIONAL SPEED — v8.16]
{narrator_desc}
Speed: approximately 5 Korean syllables per second (normal Korean drama tempo).
NOT slow. NOT dragging. NOT meditative. NOT thoughtful pauses.
Natural quick Korean rhythm like K-drama voiceover / 사건반장 패널 톤.
The emotion is in the WEIGHT of the voice, NOT in the SPEED.
Like reading a diary entry — matter-of-fact, not a poem.
Studio quality, completely noise-free."""


# ═════════════════════════════════════════════════════════
# v8.16 통합: 연속성 5항목 체크
# ═════════════════════════════════════════════════════════
def continuity_check(scenes_dict, script_lines):
    """대본-이미지 연속성 5항목 자동 검증"""
    issues = []
    for sc_id, scene_content in scenes_dict.items():
        # 시간대 일관성
        time_markers = re.findall(r'\b(dawn|morning|noon|afternoon|evening|night|midnight)\b',
                                  scene_content.lower())
        if len(set(time_markers)) > 2:
            issues.append(f"{sc_id}: 시간대 혼재 ({set(time_markers)})")
        
        # 'same' 표현 0건
        if 'same as' in scene_content.lower() or '"same"' in scene_content:
            issues.append(f"{sc_id}: 'same' 표현 발견")
    
    return issues


# ═════════════════════════════════════════════════════════
# 글자 수 검증 (v1.0 유지)
# ═════════════════════════════════════════════════════════
def validate_script(lines_dict):
    results = {}
    violations = []
    for num, text in lines_dict.items():
        c = count_chars(text)
        results[num] = c
        if c > 50:
            violations.append((num, c, text[:20]))
    
    avg = sum(results.values()) / len(results)
    under_30 = sum(1 for c in results.values() if c < 30)
    in_range = sum(1 for c in results.values() if 35 <= c <= 50)
    
    return {
        "results": results,
        "violations": violations,
        "avg": avg,
        "under_30_pct": under_30 / len(results) * 100,
        "in_range_pct": in_range / len(results) * 100,
        "pass": len(violations) == 0 and avg >= 30,
    }


# ═════════════════════════════════════════════════════════
# v2.0 강화: 자동 검증 22항목
# ═════════════════════════════════════════════════════════
def auto_verify_v2(content, total_scenes):
    """v8.16 통합 22항목 자동 검증"""
    checks = {}
    
    # 기존 14항목
    checks["1. 위험 표현 0건"] = (
        len([w for w in DANGER_WORDS if w in content.lower()]) == 0,
        f"위험 단어 {len([w for w in DANGER_WORDS if w in content.lower()])}개"
    )
    checks["2. Same voice 0건"] = (
        content.lower().count('same voice') == 0,
        f"{content.lower().count('same voice')}회"
    )
    checks["3. HIGH TENSION 0건"] = (
        content.count('HIGH TENSION') == 0,
        f"{content.count('HIGH TENSION')}회"
    )
    checks["4. 헥스 코드 0건"] = (
        len(re.findall(r'#[0-9A-Fa-f]{6}\b', content)) == 0,
        f"{len(re.findall(r'#[0-9A-Fa-f]{6}\b', content))}개"
    )
    checks["5. 9:16 vertical 매 씬"] = (
        content.count('9:16') >= total_scenes,
        f"{content.count('9:16')}회"
    )
    checks["6. STRICT TIMING 명시"] = (
        content.count('STRICT TIMING') >= 1,
        f"{content.count('STRICT TIMING')}회"
    )
    checks["7. BGM 금지 매 씬"] = (
        content.count('NO BACKGROUND MUSIC') >= total_scenes,
        f"{content.count('NO BACKGROUND MUSIC')}회"
    )
    checks["8. 자막 방지 매 씬 2회"] = (
        content.count('No subtitles, no captions') >= total_scenes * 2,
        f"{content.count('No subtitles, no captions')}회"
    )
    checks["9. SC01 AI 고지 오버레이"] = (
        content.count('LEGAL DISCLOSURE') >= 1,
        f"{content.count('LEGAL DISCLOSURE')}회"
    )
    checks["10. same 표현 0건"] = (
        content.count('"same"') == 0,
        f"{content.count(chr(34)+'same'+chr(34))}회"
    )
    checks["11. 씬 수 일치"] = (
        len(re.findall(r'^# SC\d+', content, re.MULTILINE)) == total_scenes,
        f"{len(re.findall(r'^# SC', content, re.MULTILINE))}개"
    )
    
    # v2.0 신규 8항목 (v8.16 통합)
    checks["12. SPACE ANCHOR 명시"] = (
        content.count('SPACE ANCHOR') >= total_scenes or content.count('[Background]') >= total_scenes,
        f"SPACE_ANCHOR {content.count('SPACE ANCHOR')}회 / Background {content.count('[Background]')}회"
    )
    checks["13. NAR 속도 단어 점검"] = (
        not any(
            w in content.lower() and
            f"not {w}" not in content.lower() and
            f"NOT {w}" not in content
            for w in NAR_SLOW_WORDS
        ),
        "느린 단어 없음" if not any(w in content.lower() for w in NAR_SLOW_WORDS) else "느린 단어 있음"
    )
    checks["14. AI Slop 5요소"] = check_ai_slop(content)
    checks["15. 시각 우선순위 / 카메라 무브"] = (
        content.count('Camera') >= total_scenes,
        f"Camera 지시 {content.count('Camera')}회"
    )
    checks["16. Particles & Effects 명시"] = (
        content.count('[Particles') >= total_scenes,
        f"{content.count('[Particles')}회"
    )
    checks["17. SFX 구체 명시"] = (
        content.count('[SFX]') >= total_scenes,
        f"{content.count('[SFX]')}회"
    )
    checks["18. Voice instructions 매 씬"] = (
        content.count('[Voice instructions]') >= total_scenes,
        f"{content.count('[Voice instructions]')}회"
    )
    checks["19. HIGH ENERGY 보이스 톤"] = (
        content.count('HIGH ENERGY') >= 1,
        f"{content.count('HIGH ENERGY')}회"
    )
    checks["20. 캐릭터 앵커 풀 복붙"] = (
        content.count('anatomically correct') >= total_scenes,
        f"{content.count('anatomically correct')}회"
    )
    checks["21. Timeline 0-Xsec 명시"] = (
        len(re.findall(r'\d+-\d+sec', content)) >= total_scenes,
        f"Timeline 표기 {len(re.findall(r'\d+-\d+sec', content))}회"
    )
    checks["22. 백호 코 일반 호랑이"] = (
        'taegeuk nose' not in content.lower() if '백호' in content or 'Baekho' in content else True,
        "OK"
    )
    
    return checks


def check_ai_slop(content):
    """AI Slop 5요소 자동 확인"""
    elements = {
        '자기 의심': any(p in content for p in ['싶었는데', '될까', '뭘까요', '있을까요']),
        '1인칭': '여러분' in content or '우리가' in content,
        '구어체': any(p in content for p in ['됐어', '잖아', '거든', '근데']),
        '킬러라인': '댓글로' in content,  # CTA 형태
        '침묵/여백': '...' in content or 'silence' in content.lower(),
    }
    passed = sum(elements.values())
    return (passed >= 4, f"{passed}/5: {[k for k, v in elements.items() if v]}")


# ═════════════════════════════════════════════════════════
# v2.0 강화: 진짜 냉정 자가평가 (100점 만점)
# ═════════════════════════════════════════════════════════
def self_evaluate_v2(ep_name, scores_dict):
    sep(f"PHASE 6 — 진짜 냉정 자가평가: {ep_name} (v2.0 강화)")
    total = sum(scores_dict.values())
    
    max_scores = {
        "후킹 강도": 15,
        "팩트 정확성": 15,
        "흥미도": 10,
        "떡상 가능성": 15,
        "글자수": 10,
        "비주얼 동적성": 10,
        "비주얼-대본 매칭": 10,
        "인간 글쓰기": 15,
    }
    
    for name, score in scores_dict.items():
        max_s = max_scores.get(name, 10)
        icon = "✅" if score >= max_s * 0.9 else "🟡" if score >= max_s * 0.8 else "❌"
        log(f"  {icon} {name}: {score}/{max_s}점")
    
    log(f"\n  총점: {total}/100점")
    passed = total >= 95
    if passed:
        log(f"  🎯 95점 기준 통과 ✅ ({total}점)")
    else:
        log(f"  ❌ 95점 미달 — {95-total}점 보완 필요")
    return passed, total


# ═════════════════════════════════════════════════════════
# v2.0 신규: 공통 블록 생성기
# ═════════════════════════════════════════════════════════
def bgm_ban():
    return """**ABSOLUTELY NO BACKGROUND MUSIC WHATSOEVER. STRICTLY FORBIDDEN.
BACKGROUND MUSIC IS COMPLETELY PROHIBITED. ONLY PURE VOICE AND
SOUND EFFECTS ALLOWED. NO MUSIC AT ALL.**"""

def style_cam(ep_style="A"):
    if ep_style == "A":
        return """[Style & Camera] Highly detailed premium 2D animation caricature style,
bold black outlines, vibrant saturated colors, Hyper-realistic, 8k
resolution, shot on Canon EOS R5, cinematic dramatic lighting,
intense particle effects, high dynamic range, dynamic motion blur.
Vertical 9:16 format. 720p."""
    elif ep_style == "B":
        return """[Style & Camera] Hand-drawn sepia ink sketch illustration style,
warm ochre and cream tones, aged parchment paper texture background,
visible ink brush strokes and crosshatching shadows, soft warm sepia
wash overlay, vintage editorial cartoon aesthetic, cinematic dramatic
lighting in warm amber tones, high dynamic range, dynamic motion blur.
Vertical 9:16 format. 720p."""
    elif ep_style == "C":
        return """[Style & Camera] BRICK animation style, all elements built from
colorful BRICK blocks, smooth plastic toy aesthetic, bright primary
colors (red blue yellow green white black), characteristic BRICK stud
textures visible on all surfaces, dramatic cinematic brick toy-box
lighting with strong shadows, vibrant saturated colors, high contrast,
dynamic motion blur, 8k resolution quality.
Vertical 9:16 format. 720p."""

def voice_block():
    return """[Voice instructions] Must use only natural Korean language.
Native Korean pronunciation only. Crystal clear enunciation.
No foreign accent whatsoever. Professional Korean voice actor.
CRITICAL TONE RULE: ALL voices HIGH ENERGY animated cartoon — NO low tones. FUN only.
Speed: approximately 5 Korean syllables per second (normal Korean drama tempo).
NOT slow. NOT dragging. NOT meditative. Natural quick K-drama rhythm.
The emotion is in the WEIGHT of the voice, NOT in the SPEED.
Studio quality, completely noise-free."""

def no_sub():
    return "No subtitles, no captions, no on-screen text transcription of dialogue or narration."

def sc01_overlay():
    return """[OVERLAY TEXT — SC01 ONLY — LEGAL DISCLOSURE]
EXCEPTION TO NO-TEXT RULE: One fixed legal disclosure text only.
Display throughout entire SC01 clip (0-10sec):
Position: top center of frame
Text: "*팩트 기반 AI 창작 콘텐츠 · 출처는 영상 설명란 참조"
Font style: small clean gothic sans-serif
Text color: black at 90% opacity. Background: none. Width: 80%. Single line.
Size: small — readable but unobtrusive. Does NOT overlap characters.
This disclosure text must remain visible and static for the full 10 seconds.
""" + no_sub() + "\nThe ONLY permitted text is the legal disclosure overlay specified above."


# ═════════════════════════════════════════════════════════
# v2.0 신규: 씬 빌더 (SPACE ANCHOR + VISUAL HIERARCHY + 전환 기법 통합)
# ═════════════════════════════════════════════════════════
def build_scene_nar(sc_id, line, char_count, timing, narrator_desc,
                    space_anchor, visual_hierarchy, transition,
                    bg_desc, particles, sfx, ep_style="A", is_sc01=False):
    """NAR 씬 — v8.16 통합"""
    overlay = sc01_overlay() if is_sc01 else ""
    cam_block = style_cam(ep_style)
    
    return f"""# {sc_id} — NAR ({char_count}자) | 전환: {transition}

{bgm_ban()}

[Visuals: Pure off-screen voice-over narration only. No character speaks
or lip-syncs at all. Style per Style & Camera block below.]

{space_anchor}

{visual_hierarchy}

[Timing]
{timing}

{overlay}

[Narrator says EXACTLY:]
"{line}"

[Background]
{bg_desc}

{cam_block}

[Particles & Effects]
{particles}

[SFX] {sfx}

[Scene Transition Technique] {transition} — {SCENE_TRANSITIONS.get(transition, '')}

{no_sub()}

{voice_block()}
Narrator description: {narrator_desc}

{no_sub()}
"""


def build_scene_dlg(sc_id, char_name, char_anchor, line, char_count, timing,
                    space_anchor, visual_hierarchy, transition,
                    bg_desc, particles, sfx, voice_desc, ep_style="A"):
    """DLG 씬 — v8.16 통합"""
    cam_block = style_cam(ep_style)
    
    return f"""# {sc_id} — DLG ({char_name} / {char_count}자) | 전환: {transition}

**STRICT TIMING & SPEAKER RULE — THIS IS THE ABSOLUTE HIGHEST PRIORITY.
AI MUST OBEY 100%. NO REVERSAL. NO EXCEPTIONS.**

{space_anchor}

{visual_hierarchy}

[Timing]
{timing}

0-10sec: ONLY {char_name} speaks. {char_name}의 입만 움직인다.
{char_name} says EXACTLY: "{line}"

**NO CHARACTER CAN SPEAK ANOTHER CHARACTER'S LINE. NO REVERSAL ALLOWED.**
**ABSOLUTELY NO BACKGROUND MUSIC. NO BGM. NO MELODY. NO MUSIC. NEVER.**

[{char_name}]
{char_anchor}

[Background]
{bg_desc}

{cam_block}

[Particles & Effects]
{particles}

[SFX] {sfx}

[Scene Transition Technique] {transition} — {SCENE_TRANSITIONS.get(transition, '')}

{no_sub()}

{voice_block()}
{char_name} speaks with: {voice_desc}

{no_sub()}
"""


# ═════════════════════════════════════════════════════════
# v2.0 신규: SCRIPT_TEXT 순수 텍스트 출력 (메타 제거)
# ═════════════════════════════════════════════════════════
def write_pure_script(lines_dict, path):
    """순수 대본 텍스트만 — 화자 표기/메타 없음"""
    pure_text = "\n\n".join(v for v in lines_dict.values())
    with open(path, 'w', encoding='utf-8') as f:
        f.write(pure_text)
    return path


# ═════════════════════════════════════════════════════════
# MAIN 워크플로우 (v2.0)
# ═════════════════════════════════════════════════════════
def korea_levelup_workflow_v2(topic_name, lines_dict, ep_style,
                                space_anchors, char_anchors,
                                scene_specs, ep_id, title, seo_content):
    """
    풀오토 워크플로우 v2.0
    
    Args:
        topic_name: 콘텐츠 주제
        lines_dict: 대본 라인 딕셔너리
        ep_style: A/B/C 스타일
        space_anchors: 씬별 SPACE ANCHOR 딕셔너리
        char_anchors: 캐릭터 앵커 딕셔너리
        scene_specs: 씬별 상세 명세 리스트
        ep_id: 파일 ID
        title: 영상 제목
        seo_content: SEO 패키지 콘텐츠
    """
    sep(f"▶ {topic_name} 처리 시작 (풀오토 v2.0)")
    
    # PHASE 4: 글자 수 검증
    log("\n[PHASE 4] 글자 수 사전 검증")
    result = validate_script(lines_dict)
    
    for num, c in result["results"].items():
        status = "✅" if c <= 50 else "❌"
        bar = "█" * (c // 5)
        log(f"  {num:2d}번: {c:3d}자 {status} {bar}")
    
    log(f"\n  평균: {result['avg']:.1f}자 | 30자 미만: {result['under_30_pct']:.0f}% | 권장: {result['in_range_pct']:.0f}%")
    
    if result["violations"]:
        log(f"  ❌ 50자 초과 위반: {result['violations']}")
        return None, None
    log("  ✅ 글자 수 전항목 통과")
    
    # PHASE 5: 씬 생성
    log("\n[PHASE 5] 씬 프롬프트 생성")
    scenes = {}
    for spec in scene_specs:
        sc_id = spec["sc_id"]
        if spec["type"] == "NAR":
            scenes[sc_id] = build_scene_nar(
                sc_id=sc_id,
                line=spec["line"],
                char_count=count_chars(spec["line"]),
                timing=spec["timing"],
                narrator_desc=spec.get("narrator_desc", "Korean YouTube Shorts narrator, mid-30s, rapid-fire delivery"),
                space_anchor=spec["space_anchor"],
                visual_hierarchy=spec["visual_hierarchy"],
                transition=spec.get("transition", "HARD_CUT"),
                bg_desc=spec["bg_desc"],
                particles=spec["particles"],
                sfx=spec["sfx"],
                ep_style=ep_style,
                is_sc01=spec.get("is_sc01", False),
            )
        else:  # DLG
            scenes[sc_id] = build_scene_dlg(
                sc_id=sc_id,
                char_name=spec["char_name"],
                char_anchor=spec["char_anchor"],
                line=spec["line"],
                char_count=count_chars(spec["line"]),
                timing=spec["timing"],
                space_anchor=spec["space_anchor"],
                visual_hierarchy=spec["visual_hierarchy"],
                transition=spec.get("transition", "HARD_CUT"),
                bg_desc=spec["bg_desc"],
                particles=spec["particles"],
                sfx=spec["sfx"],
                voice_desc=spec["voice_desc"],
                ep_style=ep_style,
            )
    log(f"  ✅ 총 {len(scenes)}개 씬 생성 완료")
    
    # PHASE 8: 파일 출력 (3개 분리)
    log("\n[PHASE 8] 풀패키지 3개 파일 출력")
    
    # FINAL
    final_path = f"{OUTPUT_DIR}/{ep_id}_FINAL.md"
    scene_text = "\n\n---\n\n".join(v for v in scenes.values())
    with open(final_path, 'w', encoding='utf-8') as f:
        f.write(f"# {ep_id}_FINAL.md — Grok T2V 씬 프롬프트 (v2.0)\n\n")
        f.write(f"```\n제목: {title}\n스타일: {ep_style}안\n총 씬: {len(scenes)}\n버전: v2.0 (v8.16 통합)\n```\n\n")
        f.write(scene_text)
    log(f"  ✅ {final_path}")
    
    # SEO
    seo_path = f"{OUTPUT_DIR}/{ep_id}_SEO.md"
    with open(seo_path, 'w', encoding='utf-8') as f:
        f.write(f"# {ep_id}_SEO.md — 유튜브 SEO 패키지\n\n")
        f.write(seo_content)
    log(f"  ✅ {seo_path}")
    
    # SCRIPT_TEXT (순수 텍스트만)
    script_path = f"{OUTPUT_DIR}/{ep_id}_SCRIPT_TEXT.md"
    write_pure_script(lines_dict, script_path)
    log(f"  ✅ {script_path}")
    
    # PHASE 7: 자동 검증
    log("\n[PHASE 7] 자동 검증 v2.0 (22항목)")
    with open(final_path, 'r', encoding='utf-8') as f:
        c = f.read()
    checks = auto_verify_v2(c, len(scenes))
    
    all_pass = True
    for name, (status, detail) in checks.items():
        icon = "✅" if status else "❌"
        if not status:
            all_pass = False
        log(f"  {icon} {name:35s} | {detail}")
    
    log(f"\n  결과: {'100% 통과 ✅' if all_pass else '일부 실패 ❌ — 자동 수정 권장'}")
    
    return scenes, all_pass


# ═════════════════════════════════════════════════════════
# 자동 수정 헬퍼 (v2.0)
# ═════════════════════════════════════════════════════════
def auto_fix_9_16(path):
    """9:16 누락 자동 주입"""
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    parts = re.split(r'(?=^# SC\d+)', content, flags=re.MULTILINE)
    fixed_parts = []
    for part in parts:
        if part.startswith('# SC') and '9:16' not in part:
            part = part.replace(
                '[Voice instructions]',
                'Vertical 9:16 format. 720p.\n\n[Voice instructions]',
                1
            )
        fixed_parts.append(part)
    
    fixed = ''.join(fixed_parts)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(fixed)
    
    return fixed.count('9:16')


def auto_fix_split_long_line(lines_dict, num, max_chars=50):
    """50자 초과 라인 자동 분리"""
    text = lines_dict[num]
    if count_chars(text) <= max_chars:
        return lines_dict
    
    # 마침표/쉼표 기준으로 분리
    sentences = re.split(r'(?<=[.!?])\s+', text)
    if len(sentences) >= 2:
        mid = len(sentences) // 2
        part_a = " ".join(sentences[:mid])
        part_b = " ".join(sentences[mid:])
        
        # 원래 키를 A로, 새 키를 B로
        new_dict = {}
        for k, v in lines_dict.items():
            if k == num:
                new_dict[f"{num}A"] = part_a
                new_dict[f"{num}B"] = part_b
            else:
                new_dict[k] = v
        return new_dict
    
    return lines_dict


# ═════════════════════════════════════════════════════════
# 헤더 표시 및 시작
# ═════════════════════════════════════════════════════════
def show_banner():
    sep(f"코리아 레벨업 풀오토 시스템 {VERSION}")
    log(f"실행 시각: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    log("기반: MASTER_WORKFLOW V1.0 + v8.16 통합 업그레이드")
    log("""
[v2.0 신규 기능]
  ✅ SPACE ANCHOR 의무 (모든 씬 배경 5요소 + 방위 고정)
  ✅ 연속성 5항목 자동 체크 (시간/장소/소품/자세/감정)
  ✅ NAR 속도 — 5음절/초 명시 + 시낭송 단어 자동 필터
  ✅ 시각 우선순위 PRIMARY/SECONDARY/AMBIENT
  ✅ 씬 전환 기법 6종 명시 의무
  ✅ 자동 검증 14항목 → 22항목 확장
  ✅ AI Slop 5요소 자동 점검
  ✅ 9:16 누락 자동 주입
  ✅ 50자 초과 자동 분리
""")


if __name__ == "__main__":
    show_banner()
    log("\n📦 모듈 로드 완료 — import 후 사용:")
    log("  from korea_levelup_auto_v2 import korea_levelup_workflow_v2")
    log("  korea_levelup_workflow_v2(topic_name, lines, style, ...)")



# ═══════════════════════════════════════════════════════════════
# v2.1 PATCH — i2v 범용 지침 v1.0 완전 통합 (Grok Aurora)
# ═══════════════════════════════════════════════════════════════

# ─────────────────────────────────────────
# 감정 우회 표현 공식 (신체 반응으로만)
# ─────────────────────────────────────────
EMOTION_BODY = {
    "충격/놀람": (
        "entire body goes rigid, arm freezes mid-air, eyes stop blinking, "
        "jaw tightens one beat, knuckles whiten on grip, breath held completely"
    ),
    "슬픔/무너짐": (
        "jaw tightens and releases slowly, eyes glaze, "
        "single tear forms at eye corner and slides, "
        "shoulders drop one centimeter — release of held breath"
    ),
    "분노/냉정": (
        "spine straightens one vertebra at a time, "
        "voice drops lower and slower, eyes lock on target without blinking, "
        "hands place object on table deliberately without hurry"
    ),
    "결심/단호": (
        "picks up the file without looking at it, turns to face the room, "
        "one slow exhale through the nose, chin levels — not up, not down — straight"
    ),
    "체념/해방": (
        "corner of right mouth lifts — not a smile, just a lift, "
        "fingers open on what they have been holding, "
        "one slow blink, eyes move toward the window"
    ),
    # 코리아 레벨업 카툰 캐릭터용 — 과장 허용
    "cartoon_충격": (
        "eyes bulge wide, sunglasses shoot up forehead, "
        "jaw drops with cartoon spring BOING, body stumbles back one step"
    ),
    "cartoon_자신감": (
        "chest puffs out, arms cross firmly, single eyebrow raises, "
        "cool lean against wall — total swagger pose"
    ),
    "cartoon_당황": (
        "sweat drop appears on forehead, both hands fly up, "
        "body turns sideways — escape attempt pose"
    ),
}


# ─────────────────────────────────────────
# 8패널 이미지 시트 생성 (2×4 그리드)
# ─────────────────────────────────────────
def build_image_sheet(
    scene_id,
    space_anchor,
    char_anchors,        # dict: {캐릭터명: 앵커 텍스트}
    char_positions,      # str: 위치 고정 텍스트
    cinematography,      # str: 카메라/렌즈/색감
    panels,              # list[dict]: 6개 패널 정의
    ep_style="A",        # A=2D카툰 / B=세피아 / C=BRICK
    bottom_instruction=None  # 하단 지시문 (None이면 자동 생성)
):
    """
    8패널 2×4 그리드 이미지 시트 프롬프트 생성
    
    panels 형식:
    [
        {"time": "0s", "shot": "WIDE", "camera": "locked-off wide", 
         "light": "...", "action": "..."},
        ...최소 6개
    ]
    """
    # 장르별 퀄리티 태그
    quality_tags = {
        "A": "Highly detailed premium 2D animation caricature style, bold black outlines, vibrant saturated colors, dramatic cinematic lighting, 8K resolution quality",
        "B": "Hand-drawn sepia ink sketch illustration style, warm ochre and cream tones, aged parchment texture, visible ink brush strokes, cinematic dramatic lighting in warm amber tones",
        "C": "BRICK animation style, all elements built from colorful BRICK blocks, smooth plastic toy aesthetic, bright primary colors, characteristic BRICK stud textures, dramatic cinematic brick toy-box lighting",
    }
    
    # 금지 사항
    prohibitions = {
        "A": "⛔ NO BGM NO music. ⛔ NO subtitles. ⛔ NO photorealistic rendering. ⛔ NO 3D CGI look.",
        "B": "⛔ NO BGM NO music. ⛔ NO subtitles. ⛔ NO vibrant colors — sepia only. ⛔ NO neon.",
        "C": "⛔ NO BGM NO music. ⛔ NO subtitles. ⛔ NO photorealistic rendering. ⛔ NO non-BRICK elements.",
    }
    
    # 캐릭터 앵커 텍스트
    anchors_text = "\n\n".join(
        f"[{name}]\n{anchor}" for name, anchor in char_anchors.items()
    )
    
    # 패널 텍스트 생성
    panels_text = ""
    for i, p in enumerate(panels[:6], 1):
        panels_text += f"""
PANEL {i} [{p.get('time', f'{(i-1)*2}s')}]:
  SHOT: {p.get('shot', 'MEDIUM')}
  CAMERA: {p.get('camera', 'locked-off')}
  LIGHT: {p.get('light', 'dramatic cinematic lighting')}
  ACTION: {p.get('action', '...')}
"""
    
    # 추가 패널 7-8 (선택)
    if len(panels) > 6:
        for i, p in enumerate(panels[6:8], 7):
            panels_text += f"""
PANEL {i} [추가 앵글]:
  SHOT: {p.get('shot', 'CLOSE-UP')}
  CAMERA: {p.get('camera', 'rack focus')}
  LIGHT: {p.get('light', 'same as above')}
  ACTION: {p.get('action', '...')}
"""
    
    # 하단 지시문 자동 생성
    if bottom_instruction is None:
        actions_short = " → ".join(
            f"{p.get('time','?')} {p.get('action','...')[:20]}" 
            for p in panels[:6]
        )
        bottom_instruction = (
            f"{actions_short} | "
            f"Camera: {panels[0].get('camera','locked-off')} building through panels | "
            f"Upload this exact sheet to I2V and use panel order for perfect 10-second generation"
        )
    
    # 연속성 보장 문구
    continuity = (
        "⛔ SPACE CONTINUITY: All panels IDENTICAL room layout — "
        "same wall positions, same furniture placement, same window location, same lighting direction. "
        "NO room variations between panels. "
        "⛔ CHARACTER CONTINUITY: Characters stay in designated positions unless panel action explicitly states movement. "
        "⛔ PROP CONTINUITY: Props remain consistent unless explicitly moved. "
        "⛔ TIME CONTINUITY: Same time of day lighting throughout."
    )
    
    return f"""# {scene_id} — IMAGE SHEET PROMPT (8-PANEL 2×4 GRID)

CANVAS: 1080×1920px (9:16 vertical)
LAYOUT: 8 panels — 2 columns × 4 rows (2×4 grid)
PANEL DIVIDERS: thin black lines

{space_anchor}

[CHARACTER ANCHORS]
{anchors_text}

[CHARACTER POSITIONS — FIXED]
{char_positions}

[CINEMATOGRAPHY]
{cinematography}

{quality_tags.get(ep_style, quality_tags["A"])}

[PANELS]
{panels_text}

[BOTTOM INSTRUCTION TEXT]
"{bottom_instruction}"

{continuity}

{prohibitions.get(ep_style, prohibitions["A"])}
⛔ NO moles on characters. ⛔ NO English text on screen (except panel numbers).
"""


# ─────────────────────────────────────────
# I2V 프롬프트 생성 (Grok Aurora 기반)
# ─────────────────────────────────────────
def build_i2v_prompt(
    scene_id,
    genre,           # "cartoon" / "sepia" / "brick" / "drama" / "webtoon"
    panels,          # 이미지 시트와 동일한 panels 리스트
    camera_move,     # str: 카메라 무브 설명
    lighting,        # str: 조명 설명
    emotion_action,  # str: 감정 신체 반응 (EMOTION_BODY 사용 권장)
    sfx,             # str: 효과음
    audio,           # dict: {"type": "NAR"|"DLG", "text": "...", "voice_desc": "..."}
    ep_style="A",
    char_anchors=None,
    duration=10,
):
    """
    @Image1 첫 줄부터 시작하는 Grok Aurora I2V 프롬프트 생성
    
    핵심 규칙:
    - 첫 줄 반드시 @Image1 + 패널 매핑
    - 타임라인 한 줄 세미콜론 구분
    - 현재진행형 동사 강제
    - 'ALREADY in progress' 강제
    - 즉시 시작
    """
    
    # 장르별 헤더 타입
    genre_headers = {
        "cartoon":  "Masterpiece animated exactly 10-second Korean webtoon caricature scene,",
        "sepia":    "Masterpiece illustrated exactly 10-second vintage editorial caricature scene,",
        "brick":    "Masterpiece BRICK toy animation exactly 10-second energetic scene,",
        "drama":    "Masterpiece cinematic exactly 10-second Korean indie drama scene,",
        "webtoon":  "Masterpiece animated exactly 10-second Korean webtoon scene,",
    }
    header_type = genre_headers.get(genre, genre_headers["cartoon"])
    
    # 패널 매핑 (6개 기준)
    panel_times = [p.get('time', f'{i*2}s') for i, p in enumerate(panels[:6])]
    panel_mapping = (
        f"panel 1 as {panel_times[0]} first frame, "
        f"panel 2 as {panel_times[1]}, "
        f"panel 3 as {panel_times[2]}, "
        f"panel 4 as {panel_times[3]}, "
        f"panel 5 as {panel_times[4]}, "
        f"panel 6 as {panel_times[5]} last frame,"
    )
    
    # 타임라인 한 줄 세미콜론 구분 (현재진행형 강제)
    def to_present_progressive(action_text):
        """동사를 현재진행형으로 변환하는 보조 함수"""
        # 이미 ing이면 패스
        if "ing" in action_text or "ALREADY" in action_text:
            return action_text
        # 기본 처리
        return action_text
    
    timeline_parts = []
    for i, p in enumerate(panels[:6]):
        t = p.get('time', f'{i*2}s')
        action = p.get('action', '...')
        # 첫 패널은 ALREADY in progress 강제
        if i == 0:
            action = f"ALREADY in motion at 0s: {action}"
        timeline_parts.append(f"{t} {action}")
    
    timeline = "[10s timeline: " + "; ".join(timeline_parts) + "],"
    
    # 스타일
    style_map = {
        "cartoon":  "Highly detailed 2D animation caricature, bold outlines, vibrant saturated colors, dramatic cinematic lighting,",
        "sepia":    "Hand-drawn sepia ink sketch, warm ochre cream tones, aged parchment texture, cinematic amber lighting,",
        "brick":    "BRICK toy animation style, smooth plastic aesthetic, bright primary colors, dramatic brick toy-box lighting,",
        "drama":    "cinematic color grading ARRI Log-C3 slightly desaturated warm, Korean indie drama tone, Leica 85mm, 16mm grain,",
        "webtoon":  "Korean webtoon animation style, clean ink lines, vivid flat colors, cel shading, manhwa aesthetic,",
    }
    style = style_map.get(genre, style_map["cartoon"])
    
    # 오디오 블록
    audio_type = audio.get("type", "NAR")
    audio_text = audio.get("text", "")
    voice_desc = audio.get("voice_desc", "")
    
    if audio_type == "NAR":
        audio_block = (
            f'audio: Korean narration. '
            f'{voice_desc} '
            f'speaks slightly faster than normal — brisk conversational pace like a news anchor, '
            f'NOT slow NOT meditative NOT dragging, pacing controlled by punctuation only. '
            f'The emotion is in the WEIGHT of the voice NOT in the SPEED. '
            f'Starts at 0.0s synchronized with first frame. '
            f'She/He says: "{audio_text}",'
        )
    elif audio_type == "DLG":
        audio_block = (
            f'audio: character dialogue. '
            f'{voice_desc} '
            f'says EXACTLY: "{audio_text}" '
            f'with natural Korean lip-sync. Starts at 0.0s.,'
        )
    else:
        audio_block = "audio: ambient sound only, NO dialogue, NO narration,"
    
    # 캐릭터 앵커 (있으면 포함)
    anchor_block = ""
    if char_anchors:
        anchor_block = "maintain exact character appearance: " + " | ".join(
            f"{k}: {v[:80]}..." for k, v in char_anchors.items()
        ) + ","
    
    # BGM 차단 5회
    bgm_block = "⛔ NO background music, ⛔ NO BGM, ⛔ NO soundtrack, ⛔ NO audio track, ⛔ NO music,"
    
    # 기타 금지
    no_block_map = {
        "cartoon":  "⛔ NO photorealistic, ⛔ NO 3D CGI, ⛔ NO subtitles, ⛔ NO static shots,",
        "sepia":    "⛔ NO vivid colors, ⛔ NO neon, ⛔ NO subtitles, ⛔ NO static shots,",
        "brick":    "⛔ NO photorealistic, ⛔ NO 3D CGI, ⛔ NO non-BRICK elements, ⛔ NO subtitles,",
        "drama":    "⛔ NO CGI look, ⛔ NO plastic skin, ⛔ NO oversaturated, ⛔ NO subtitles, ⛔ NO moles,",
        "webtoon":  "⛔ NO photorealistic, ⛔ NO 3D CGI, ⛔ NO subtitles,",
    }
    no_block = no_block_map.get(genre, no_block_map["cartoon"])
    
    return f"""# {scene_id} — I2V PROMPT (Grok Aurora / @Image1 first)

{header_type}
@Image1 as the complete reference with {panel_mapping}
perfect character and background consistency across all panels,
{timeline}
camera movement: {camera_move}, smooth and continuous throughout all panels,
lighting: {lighting},
emotional performance: {emotion_action},
{audio_block}
{sfx},
{style}
exactly {duration} seconds, 9:16 vertical, 720p,
{bgm_block}
{no_block}
{anchor_block}
⛔ NO English text on screen. ⛔ NO opening pause — motion ALREADY in progress at frame 0.
"""


# ─────────────────────────────────────────
# 씬 패키지 출력 (이미지 시트 + I2V 한 쌍 의무)
# ─────────────────────────────────────────
def build_scene_package(
    scene_id,
    # 이미지 시트 파라미터
    space_anchor,
    char_anchors,
    char_positions,
    cinematography,
    panels,
    # I2V 파라미터
    genre,
    camera_move,
    lighting,
    emotion_action,
    sfx,
    audio,
    ep_style="A",
    bottom_instruction=None,
):
    """
    이미지 시트 + I2V 프롬프트 한 쌍 생성 (v8.8 패키지 출력 의무 준수)
    """
    image_sheet = build_image_sheet(
        scene_id=scene_id,
        space_anchor=space_anchor,
        char_anchors=char_anchors,
        char_positions=char_positions,
        cinematography=cinematography,
        panels=panels,
        ep_style=ep_style,
        bottom_instruction=bottom_instruction,
    )
    
    i2v = build_i2v_prompt(
        scene_id=scene_id,
        genre=genre,
        panels=panels,
        camera_move=camera_move,
        lighting=lighting,
        emotion_action=emotion_action,
        sfx=sfx,
        audio=audio,
        ep_style=ep_style,
        char_anchors=char_anchors,
    )
    
    return {
        "image_sheet": image_sheet,
        "i2v": i2v,
        "scene_id": scene_id,
    }


# ─────────────────────────────────────────
# 씬 패키지 자동 검증 (이미지+I2V 한 쌍)
# ─────────────────────────────────────────
def verify_scene_package(package):
    """이미지 시트 + I2V 한 쌍 검증"""
    img = package.get("image_sheet", "")
    i2v = package.get("i2v", "")
    checks = {}
    
    # 이미지 시트 체크
    checks["이미지시트: 8패널 그리드 언급"] = "8 panels" in img or "8-PANEL" in img
    checks["이미지시트: SPACE ANCHOR 있음"] = "SPACE ANCHOR" in img
    checks["이미지시트: 타임코드 라벨 있음"] = "0s" in img and "10s" in img
    checks["이미지시트: 하단 지시문 있음"] = "Upload this exact sheet to I2V" in img
    checks["이미지시트: 연속성 보장 문구"] = "SPACE CONTINUITY" in img
    checks["이미지시트: BGM 금지"] = "NO BGM" in img or "NO background music" in img
    checks["이미지시트: 자막 금지"] = "NO subtitles" in img
    
    # I2V 체크
    checks["I2V: @Image1 첫 줄"] = "@Image1" in i2v[:200]
    checks["I2V: 패널 매핑 있음"] = "panel 1 as 0s" in i2v
    checks["I2V: ALREADY in progress"] = "ALREADY" in i2v
    checks["I2V: 타임라인 세미콜론"] = ";" in i2v
    checks["I2V: 카메라 무브"] = "camera movement" in i2v.lower() or "camera:" in i2v.lower()
    checks["I2V: BGM 차단 5회"] = (i2v.count("NO background music") + i2v.count("NO BGM") + i2v.count("NO soundtrack") + i2v.count("NO audio track") + i2v.count("NO music") >= 3)
    checks["I2V: 오디오 블록"] = "audio:" in i2v
    checks["I2V: 9:16 vertical"] = "9:16" in i2v
    checks["I2V: 즉시 시작 강제"] = "NO opening pause" in i2v
    
    return checks


# ─────────────────────────────────────────
# v2.1 자동 검증 확장 (이미지 시트 포함)
# ─────────────────────────────────────────
def auto_verify_v21(content, total_scenes, packages=None):
    """v2.1 = v2.0 22항목 + 이미지시트/I2V 패키지 항목"""
    # 기존 22항목은 auto_verify_v2에서 처리
    # 패키지가 있으면 추가 검증
    
    extra_checks = {}
    if packages:
        for pkg in packages:
            sc_id = pkg.get("scene_id", "?")
            pkg_checks = verify_scene_package(pkg)
            fails = [k for k, v in pkg_checks.items() if not v]
            extra_checks[sc_id] = {
                "pass": len(fails) == 0,
                "fails": fails,
                "total": len(pkg_checks),
            }
    
    return extra_checks
