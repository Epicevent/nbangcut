# Weapon Formulas

무기 타입별 스공 계산식과 상수를 정의합니다.

예시:

```json
{
  "type": "sword_onehand",
  "primary_stat": "str",
  "secondary_stat": "dex",
  "formula": "((4 * STR + DEX) / 100.0) * weapon_attack",
  "notes": "실제 공식에 맞춰 수정"
}
```
```
