# n방컷 계산기 (Prototype)

## 📌 개요

이것은 **메이플랜드**의 스킬 데미지 계산 및 분석 기능을 제공하는 프로토타입임. 추후에 개발할
모바일 앱 버전을 단순화한 형태로, 핵심 로직과 시각화를 보여주는 데 초점을 맞추고 있다.

---

## 🎯 목적

데미지 계산 과정을 투명하게 공개하기 위한 용도 (이전에 제작된 서비스들은 이 부분이 부족했음)

사용자 입장에서 편리한 UI를 실험하고 검증하기 위한 용도

---

## ⚙️ Setup & Run

### Requirements

* [Streamlit](https://streamlit.io/)

### Installation

```bash
git clone https://github.com/epicevent/NBANG.git
cd nbangcut
pip install -r requirements.txt
```

### Run

```bash
streamlit run app.py
```

---

## 🔧 기능 (Current)

- Streamlit UI에서 기본 공격력, 스킬 배율, 타수 등의 값을 입력하면 1회 사용 시 기대 딜량을 계산함
- 보스 HP를 입력하면 필요한 `n방` 횟수와 지속 DPS를 즉시 확인 가능
- 데미지 변동 시나리오를 막대 차트와 표로 비교하여 감을 잡을 수 있음

---

## 🚧 제한사항

완성된 앱이 아닌 프로토타입 단계임
계획 중인 Flutter 버전에 비해 제한적인 UI/UX

---

## 🗺️ 로드맵

전체 기능을 갖춘 Flutter 앱으로 확장

고급 분석 기능 추가 (데미지 분포, 스킬 콤보 등)

UI 및 성능 개선

---

## 📸 Preview

---

## 📄 License

MIT License (or personal-use only, update as needed).

