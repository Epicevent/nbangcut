import math
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st


JOB_METADATA = OrderedDict(
    [
        (
            "초보자",
            {
                "group": "novice",
                "weapon_label": "무기 (자유 선택)",
                "supports_shield": False,
                "needs_projectile": False,
                "level_range": (1, 200),
                "primary_stat": "STR",
                "secondary_stat": "DEX",
                "base_secondary_requirement": 25,
            },
        ),
        (
            "보우마스터",
            {
                "group": "archer",
                "weapon_label": "무기 (활/석궁)",
                "supports_shield": False,
                "needs_projectile": False,
                "level_range": (10, 200),
                "primary_stat": "DEX",
                "secondary_stat": "STR",
                "base_secondary_requirement": 25,
            },
        ),
        (
            "신궁",
            {
                "group": "archer",
                "weapon_label": "무기 (활/석궁)",
                "supports_shield": False,
                "needs_projectile": False,
                "level_range": (10, 200),
                "primary_stat": "DEX",
                "secondary_stat": "STR",
                "base_secondary_requirement": 25,
            },
        ),
        (
            "나이트로드",
            {
                "group": "thief",
                "weapon_label": "무기 (아대/단검)",
                "supports_shield": False,
                "needs_projectile": True,
                "level_range": (10, 200),
                "primary_stat": "LUK",
                "secondary_stat": "DEX",
                "base_secondary_requirement": 25,
            },
        ),
        (
            "섀도어",
            {
                "group": "thief",
                "weapon_label": "무기 (아대/단검)",
                "supports_shield": True,
                "needs_projectile": True,
                "level_range": (10, 200),
                "primary_stat": "LUK",
                "secondary_stat": "DEX",
                "base_secondary_requirement": 25,
            },
        ),
        (
            "다크나이트",
            {
                "group": "warrior",
                "weapon_label": "무기 (창/폴암/검)",
                "supports_shield": False,
                "needs_projectile": False,
                "level_range": (10, 200),
                "primary_stat": "STR",
                "secondary_stat": "DEX",
                "base_secondary_requirement": 25,
            },
        ),
        (
            "히어로",
            {
                "group": "warrior",
                "weapon_label": "무기 (도끼/검)",
                "supports_shield": True,
                "needs_projectile": False,
                "level_range": (10, 200),
                "primary_stat": "STR",
                "secondary_stat": "DEX",
                "base_secondary_requirement": 25,
            },
        ),
        (
            "팔라딘",
            {
                "group": "warrior",
                "weapon_label": "무기 (둔기/검)",
                "supports_shield": True,
                "needs_projectile": False,
                "level_range": (10, 200),
                "primary_stat": "STR",
                "secondary_stat": "DEX",
                "base_secondary_requirement": 25,
            },
        ),
        (
            "아크메이지(썬,콜)",
            {
                "group": "mage",
                "weapon_label": "무기 (완드/스태프)",
                "supports_shield": False,
                "needs_projectile": False,
                "level_range": (8, 200),
                "primary_stat": "INT",
                "secondary_stat": "LUK",
                "base_secondary_requirement": 25,
            },
        ),
        (
            "아크메이지(불,독)",
            {
                "group": "mage",
                "weapon_label": "무기 (완드/스태프)",
                "supports_shield": False,
                "needs_projectile": False,
                "level_range": (8, 200),
                "primary_stat": "INT",
                "secondary_stat": "LUK",
                "base_secondary_requirement": 25,
            },
        ),
        (
            "비숍",
            {
                "group": "mage",
                "weapon_label": "무기 (완드/스태프)",
                "supports_shield": False,
                "needs_projectile": False,
                "level_range": (8, 200),
                "primary_stat": "INT",
                "secondary_stat": "LUK",
                "base_secondary_requirement": 25,
            },
        ),
    ]
)
JOB_OPTIONS = list(JOB_METADATA.keys())

STAT_KEYS = ["STR", "DEX", "INT", "LUK", "ATT", "MAT", "ACC"]
STAT_LABELS = {
    "STR": "STR",
    "DEX": "DEX",
    "INT": "INT",
    "LUK": "LUK",
    "ATT": "공격력 (ATT)",
    "MAT": "마력 (MAT)",
    "ACC": "명중률",
}

BASE_DIR = Path(__file__).parent

WEAPON_LIBRARY = {
    "one_hand_sword": {"label": "한손검", "icon": "assets/icons/weapons/one_hand_sword.png"},
    "two_hand_sword": {"label": "두손검", "icon": "assets/icons/weapons/two_hand_sword.png"},
    "one_hand_axe": {"label": "한손도끼", "icon": "assets/icons/weapons/one_hand_axe.png"},
    "two_hand_axe": {"label": "두손도끼", "icon": "assets/icons/weapons/two_hand_axe.png"},
    "one_hand_blunt": {"label": "한손둔기", "icon": "assets/icons/weapons/one_hand_blunt.png"},
    "two_hand_blunt": {"label": "두손둔기", "icon": "assets/icons/weapons/two_hand_blunt.png"},
    "spear": {"label": "창", "icon": "assets/icons/weapons/spear.png"},
    "polearm": {"label": "폴암", "icon": "assets/icons/weapons/polearm.png"},
    "bow": {"label": "활", "icon": "assets/icons/weapons/bow.png"},
    "crossbow": {"label": "석궁", "icon": "assets/icons/weapons/crossbow.png"},
    "claw": {"label": "아대", "icon": "assets/icons/weapons/claw.png"},
    "dagger": {"label": "단검", "icon": "assets/icons/weapons/dagger.png"},
}

WEAPON_CONFIG = {
    "초보자": {
        "mode": "select",
        "options": [
            "one_hand_sword",
            "two_hand_sword",
            "one_hand_axe",
            "two_hand_axe",
            "spear",
            "polearm",
            "bow",
            "crossbow",
            "dagger",
            "claw",
        ],
        "default": "one_hand_sword",
    },
    "보우마스터": {
        "mode": "select",
        "options": [
            "bow",
            "crossbow",
        ],
        "default": "bow",
    },
    "신궁": {
        "mode": "select",
        "options": [
            "bow",
            "crossbow",
        ],
        "default": "crossbow",
    },
    "다크나이트": {
        "mode": "select",
        "options": [
            "spear",
            "polearm",
            "two_hand_sword",
        ],
        "default": "spear",
    },
    "히어로": {
        "mode": "select",
        "options": [
            "one_hand_sword",
            "two_hand_sword",
            "one_hand_axe",
            "two_hand_axe",
        ],
        "default": "two_hand_sword",
    },
    "팔라딘": {
        "mode": "select",
        "options": [
            "one_hand_sword",
            "two_hand_sword",
            "one_hand_blunt",
            "two_hand_blunt",
        ],
        "default": "one_hand_blunt",
    },
    "나이트로드": {
        "mode": "fixed",
        "options": [
            "claw",
        ],
    },
    "섀도어": {
        "mode": "fixed",
        "options": [
            "dagger",
        ],
    },
}

MAGE_JOBS = [
    "아크메이지(썬,콜)",
    "아크메이지(불,독)",
    "비숍",
]

for mage_job in MAGE_JOBS:
    WEAPON_CONFIG[mage_job] = {
        "mode": "skip",
        "options": ["wand", "staff"],
    }


@dataclass
class DamageResult:
    damage_per_cast: float
    sustained_dps: float
    average_line: float


def calculate_damage(
    base_attack: float,
    skill_multiplier: float,
    hit_count: int,
    crit_rate: float,
    crit_bonus: float,
    boss_bonus: float,
    final_damage_bonus: float,
    cooldown: float,
) -> DamageResult:
    # Expected critical multiplier blends normal and critical hits.
    crit_multiplier = 1.0 + crit_bonus / 100.0
    expected_crit = 1.0 + (crit_rate / 100.0) * (crit_multiplier - 1.0)

    line_damage = base_attack * (skill_multiplier / 100.0)
    total_damage = (
        line_damage
        * hit_count
        * expected_crit
        * (1.0 + boss_bonus / 100.0)
        * (1.0 + final_damage_bonus / 100.0)
    )

    # Avoid division by zero when cooldown is 0 (spam skill assumption).
    effective_cooldown = max(cooldown, 0.1)
    sustained_dps = total_damage / effective_cooldown

    average_line = total_damage / hit_count if hit_count else 0.0

    return DamageResult(
        damage_per_cast=total_damage,
        sustained_dps=sustained_dps,
        average_line=average_line,
    )


def main():
    st.set_page_config(
        page_title="n방컷 계산기 (Prototype)",
        page_icon="🔥",
        layout="wide",
    )

    st.title("n방컷 계산기 (Prototype)")
    st.caption("메이플랜드 스킬 데미지 계산 과정을 투명하게 보여주는 프로토타입")

    mobile_preview = st.toggle("📱 모바일 미리보기", value=False, help="활성화하면 화면 폭을 420px으로 제한해 모바일 레이아웃을 확인합니다.")
    if mobile_preview:
        st.markdown(
            """
            <style>
            .block-container {
                max-width: 420px !important;
                margin: 0 auto;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )

    st.header("📋 기본 정보")
    selected_job = st.selectbox("직업", JOB_OPTIONS, index=0)
    job_meta = JOB_METADATA[selected_job]
    min_level, max_level = job_meta.get("level_range", (1, 200))
    level = st.number_input(
        "레벨",
        min_value=min_level,
        max_value=max_level,
        value=max(min_level, min(max_level, 200)),
        step=1,
    )
    primary_stat = job_meta.get("primary_stat", "STR")
    secondary_stat = job_meta.get("secondary_stat", "DEX")
    base_secondary_requirement = job_meta.get("base_secondary_requirement", 25)

    total_ap = int(level * 5 + 20)
    other_stats_floor = 8  # 남은 두 스탯은 기본 4씩 배분
    allocatable_ap = max(total_ap - other_stats_floor, 0)
    default_secondary = min(base_secondary_requirement, allocatable_ap)

    st.markdown(
        f"**주스탯:** {STAT_LABELS[primary_stat]} · **부스탯:** {STAT_LABELS[secondary_stat]}"
    )

    ap_cols = st.columns(2)
    ap_cols[0].metric("총 AP", f"{total_ap:,}")
    ap_cols[1].metric("배분 가능 AP (주/부)", f"{allocatable_ap:,}")

    secondary_key = f"secondary_ap_{selected_job}"
    last_job_key = "__last_job_for_secondary"
    if st.session_state.get(last_job_key) != selected_job:
        st.session_state[last_job_key] = selected_job
        st.session_state[secondary_key] = default_secondary
    else:
        current_secondary = int(st.session_state.get(secondary_key, default_secondary))
        st.session_state[secondary_key] = max(0, min(allocatable_ap, current_secondary))

    allocation_cols = st.columns(2)
    with allocation_cols[0]:
        secondary_ap = st.number_input(
            f"순수 {STAT_LABELS[secondary_stat]}",
            min_value=0,
            max_value=allocatable_ap,
            step=1,
            key=secondary_key,
        )
    secondary_ap = int(secondary_ap)
    primary_ap = allocatable_ap - secondary_ap
    with allocation_cols[1]:
        st.number_input(
            f"순수 {STAT_LABELS[primary_stat]}",
            value=primary_ap,
            min_value=0,
            max_value=allocatable_ap,
            step=1,
            disabled=True,
        )
    st.caption(
        f"※ 남은 두 스탯은 기본 4씩 배분되어 총 8 AP가 사용됩니다. {STAT_LABELS[secondary_stat]}에 입력한 값을 제외한 AP는 자동으로 {STAT_LABELS[primary_stat]}에 할당됩니다."
    )

    with st.sidebar:
        st.header("Quick Start")
        st.markdown(
            """
            1. 스킬과 장비 정보를 입력합니다.  
            2. 보스 HP를 설정하면 `n방`이 계산됩니다.  
            3. 아래 차트로 여러 시나리오를 비교해 보세요.
            """
        )
        st.markdown("---")
        st.markdown(
            """
            이 프로토타입은 추후 모바일 앱 버전에서 검증할 핵심 로직을
            Streamlit으로 빠르게 시각화하기 위한 용도입니다.
            """
        )

    st.header("💥 스킬 기본 정보")
    base_col, multi_col, hit_col = st.columns(3)
    base_attack = base_col.number_input(
        "기본 공격력",
        min_value=0.0,
        value=35000.0,
        step=100.0,
        format="%.1f",
    )
    skill_multiplier = multi_col.number_input(
        "스킬 배율 (%)",
        min_value=0.0,
        value=850.0,
        step=10.0,
        format="%.1f",
    )
    hit_count = hit_col.number_input(
        "타수 (총 히트 수)",
        min_value=1,
        value=8,
        step=1,
    )

    st.subheader("📊 추가 보정값")
    c1, c2, c3, c4 = st.columns(4)
    crit_rate = c1.slider("크리티컬 확률 (%)", min_value=0, max_value=100, value=55)
    crit_bonus = c2.number_input(
        "크리티컬 데미지 보너스 (%)", min_value=0.0, value=115.0, step=5.0
    )
    boss_bonus = c3.number_input(
        "보스 추가 데미지 (%)", min_value=0.0, value=60.0, step=5.0
    )
    final_damage_bonus = c4.number_input(
        "최종 데미지 (%)", min_value=0.0, value=40.0, step=5.0
    )

    cooldown = st.number_input(
        "스킬 쿨타임 (초)",
        min_value=0.0,
        value=5.0,
        step=0.5,
        help="0 입력 시 자동으로 0.1초로 처리하여 DPS 계산을 안정화합니다.",
    )

    boss_hp = st.number_input(
        "보스 HP (억 단위 입력 시 `e8` 형태로 표현 가능)",
        min_value=1.0,
        value=2.4e11,
        step=1e10,
        format="%.0f",
    )

    result = calculate_damage(
        base_attack=base_attack,
        skill_multiplier=skill_multiplier,
        hit_count=hit_count,
        crit_rate=float(crit_rate),
        crit_bonus=crit_bonus,
        boss_bonus=boss_bonus,
        final_damage_bonus=final_damage_bonus,
        cooldown=cooldown,
    )

    n_bang = math.ceil(boss_hp / result.damage_per_cast) if result.damage_per_cast else 0

    overview_col1, overview_col2, overview_col3 = st.columns(3)
    overview_col1.metric(
        "한 번 사용 시 총 데미지",
        f"{result.damage_per_cast:,.0f}",
        help="입력한 스킬을 1회 사용했을 때 기대되는 총 딜량입니다.",
    )
    overview_col2.metric(
        "필요한 n방",
        f"{n_bang} 방",
        (f"목표 HP 대비 {(boss_hp / result.damage_per_cast):.2f}배" if result.damage_per_cast else None),
    )
    overview_col3.metric(
        "예상 DPS",
        f"{result.sustained_dps:,.0f} /s",
        help="쿨타임을 고려한 지속 딜량입니다.",
    )

    st.progress(min(result.damage_per_cast / boss_hp, 1.0))

    st.header("📈 시나리오 비교")
    modifiers = np.linspace(0.8, 1.2, num=5)
    simulation = []
    for mod in modifiers:
        simulated_damage = result.damage_per_cast * mod
        simulated_n_bang = math.ceil(boss_hp / simulated_damage) if simulated_damage else 0
        simulation.append(
            {
                "시나리오": f"{int(mod * 100)}%",
                "총 데미지": simulated_damage,
                "필요 n방": simulated_n_bang,
            }
        )

    sim_df = pd.DataFrame(simulation).set_index("시나리오")
    st.bar_chart(sim_df["총 데미지"])
    formatted_df = sim_df.copy()
    formatted_df["총 데미지"] = formatted_df["총 데미지"].map(lambda x: f"{x:,.0f}")
    formatted_df["필요 n방"] = formatted_df["필요 n방"].map(lambda x: f"{x:d}")
    st.dataframe(formatted_df, use_container_width=True)

    with st.expander("계산 로직 설명"):
        st.markdown(
            """
            데미지 계산식은 다음과 같이 단순화했습니다.

            ```
            총 데미지 = 기본 공격력 × (스킬 배율 ÷ 100) × 타수 × 기대 크리티컬 배율 × (1 + 보스 데미지 보너스) × (1 + 최종 데미지 보너스)
            ```

            - 기대 크리티컬 배율 = `1 + 크리티컬 확률 × (크뎀 배율 - 1)`
            - DPS는 `총 데미지 ÷ 쿨타임` 으로 계산했습니다.
            - `n방` 은 `ceil(보스 HP ÷ 총 데미지)` 로 산출됩니다.

            이 공식은 실제 게임 수치와 1:1 대응되기보다는 프로토타입 검증용으로 단순화한 모델입니다.
            """
        )

    st.info(
        "추후 Flutter 버전으로 확장 시, 이 로직을 공유하여 시스템 신뢰성과 투명성을 높이는 것이 목표입니다."
    )

    st.header("🛡️ 장비·버프 기본 스탯 (스킬 적용 전)")
    st.write(
        "전투 시작 전의 순수 스탯을 입력하세요. 직업 선택에 따라 필요한 슬롯이 자동으로 정리됩니다."
    )

    base_sections = OrderedDict(
        [
            ("핵심 장비", []),
            (
                "방어구",
                ["모자", "얼굴장식", "상의", "하의", "전신옷", "신발", "망토"],
            ),
            (
                "장신구",
                ["귀고리", "펜던트", "벨트", "장갑", "훈장"],
            ),
            ("버프", ["버프", "이벤트 버프"]),
        ]
    )

    main_slots = base_sections["핵심 장비"]
    main_slots.append(job_meta["weapon_label"])
    if job_meta["supports_shield"]:
        main_slots.append("방패")
    if job_meta["needs_projectile"]:
        main_slots.append("표창")

    slot_definitions: list[tuple[str, str]] = []
    for section_name, slots in base_sections.items():
        for slot in slots:
            slot_definitions.append((section_name, slot))

    if (
        st.session_state.get("slot_stats_job") != selected_job
        or "slot_stats" not in st.session_state
    ):
        st.session_state["slot_stats"] = {
            slot: {stat: 0 for stat in STAT_KEYS} for _, slot in slot_definitions
        }
        st.session_state["slot_stats_job"] = selected_job
    else:
        for _, slot in slot_definitions:
            st.session_state["slot_stats"].setdefault(
                slot, {stat: 0 for stat in STAT_KEYS}
            )

    def render_slot_section(title: str, slots: list[str], expanded: bool = False):
        with st.expander(title, expanded=expanded):
            for slot in slots:
                stats = st.session_state["slot_stats"][slot]
                st.markdown(f"**{slot}**")
                top_row = st.columns(3)
                for col, stat in zip(top_row, STAT_KEYS[:3]):
                    key = f"{slot}:{stat}"
                    stats[stat] = col.number_input(
                        STAT_LABELS[stat],
                        key=key,
                        value=stats[stat],
                        min_value=0,
                        step=1,
                    )
                bottom_row = st.columns(4)
                for col, stat in zip(bottom_row, STAT_KEYS[3:]):
                    key = f"{slot}:{stat}"
                    stats[stat] = col.number_input(
                        STAT_LABELS[stat],
                        key=key,
                        value=stats[stat],
                        min_value=0,
                        step=1,
                    )
                st.divider()

    render_slot_section("핵심 장비", main_slots, expanded=True)
    render_slot_section("방어구", base_sections["방어구"])
    render_slot_section("장신구", base_sections["장신구"])
    render_slot_section("버프", base_sections["버프"])

    equipment_totals = {stat: 0 for stat in STAT_KEYS}
    buff_totals = {stat: 0 for stat in STAT_KEYS}

    for section_name, slot in slot_definitions:
        stats = st.session_state["slot_stats"][slot]
        target = buff_totals if section_name == "버프" else equipment_totals
        for stat in STAT_KEYS:
            target[stat] += stats[stat]

    overall_totals = {
        stat: equipment_totals[stat] + buff_totals[stat] for stat in STAT_KEYS
    }

    summary_df = pd.DataFrame(
        {
            "장비 합계": equipment_totals,
            "버프 합계": buff_totals,
            "전체 합계": overall_totals,
        },
        index=[STAT_LABELS[stat] for stat in STAT_KEYS],
    )
    st.subheader("합계 요약")
    st.table(summary_df.astype(int))

    highlight_cols = st.columns(3)
    highlight_cols[0].metric("총 STR", f"{overall_totals['STR']:,.0f}")
    highlight_cols[1].metric("총 공격력 (ATT)", f"{overall_totals['ATT']:,.0f}")
    highlight_cols[2].metric("총 마력 (MAT)", f"{overall_totals['MAT']:,.0f}")


if __name__ == "__main__":
    main()
