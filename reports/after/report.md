# Фактический отчёт

Запуск 2026-12-12T22:36:39.824921+00:00. Python 3.12.16, macOS-26.2-arm64-arm-64bit.

Commit `local working tree`. SHA-256 исходников и конфигураций `a6a99baae44cd147fae55008b93873cacec3ef049b1f96c76915f45771008e10`.

| Проверка | Код возврата |
|---|---|
| black | 0 |
| flake8 | 0 |
| complexity | 0 |
| pyrefly | 0 |
| vulture | 0 |
| bandit | 0 |
| pytest | 0 |
| tests-audit | 0 |

## Версии инструментов

```text
pytest==8.1.1
requests==2.32.5
javaobj-py3==0.4.4
black==26.12.0
flake8==7.5.0
flake8-cognitive-complexity==0.1.0
cognitive-complexity==1.3.0
pyrefly==1.5.3
types-requests==2.33.0.20261030
vulture==2.16
bandit==1.9.4
```

## black

`python -m black --check --diff src tests scripts vulture_whitelist.py`

Код возврата `0`.

````text
All done! ✨ 🍰 ✨
22 files would be left unchanged.

````

## flake8

`python -m flake8 src --extend-ignore=CCR001`

Код возврата `0`.

````text

````

## complexity

`python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

Код возврата `0`.

````text

````

## pyrefly

`python -m pyrefly check --python-interpreter-path /Users/xelsinki/Documents/Codex/2026-12-13/new-chat/work/venv/bin/python`

Код возврата `0`.

````text
 INFO Checking project configured at `/Users/xelsinki/Documents/Codex/2026-12-13/new-chat/outputs/task6/pyrefly.toml`
 INFO 0 errors

````

## vulture

`python -m vulture src vulture_whitelist.py`

Код возврата `0`.

````text

````

## bandit

`python -m bandit -r src`

Код возврата `0`.

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
[tester]	WARNING	nosec encountered (B603), but no failed test on file src/ru/hse/client/ApiClient.py:95
Run started:2026-12-12 22:36:40.667729+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 596
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

````

## pytest

`python -m pytest -q`

Код возврата `0`.

````text
........................................................................ [ 61%]
..............................................                           [100%]
118 passed in 5.76s

````

## tests-audit

`python scripts/checks.py tests-audit`

Код возврата `0`.

````text
vulture src tests vulture_whitelist.py
exit=0

vulture tests (полный изолированный вывод)
exit=3
tests/ru/hse/client/TestServerClientSystem.py:48: unused method 'server_for_tests' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:110: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:265: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:328: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:602: unused attribute 'side_effect' (60% confidence)

bandit -r tests -f json (полный вывод)
exit=1
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[json]	INFO	JSON output written to file: reports/latest/bandit-tests.json

Разобрано замечаний 217. Обоснованных 217.
tests/ru/hse/client/TestServerClientSystem.py:108 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerClientSystem.py:109 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerClientSystem.py:124 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerClientSystem.py:125 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerClientSystem.py:131 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerClientSystem.py:133 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerClientSystem.py:134 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerClientSystem.py:135 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:20 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:35 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:36 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:37 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:44 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:64 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:67 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:73 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:87 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:104 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:107 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:108 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:111 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:114 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:121 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:142 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:145 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:148 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:151 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:154 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:181 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:184 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:191 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:211 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:214 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:217 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:220 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:223 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:230 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:251 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:254 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:257 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:260 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:263 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:276 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:279 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:282 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:285 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:296 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:299 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:302 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:305 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:316 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:319 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:322 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:342 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:345 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:348 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:351 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:354 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:368 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:371 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:374 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:377 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:380 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:394 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:397 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:400 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:403 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:406 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:413 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:437 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:440 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:443 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:446 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:449 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:27 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:30 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:33 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:57 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:58 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:61 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:64 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:67 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:99 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:102 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:105 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:121 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:124 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:127 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:152 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:153 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:156 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:188 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:189 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:192 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:195 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:198 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:229 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:232 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:235 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:250 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:253 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:256 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:279 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:280 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:283 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:286 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:289 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:321 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:324 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:327 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessAccountModuleData.py:339 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:20 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:35 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:36 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:51 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:69 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:76 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:99 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:106 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:129 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:137 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:159 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:162 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:172 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:185 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:188 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:189 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:196 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:215 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:227 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:248 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:251 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:258 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:282 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:285 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:286 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:19 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:41 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:46 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:76 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:79 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:94 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:123 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:126 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:133 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:153 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:160 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:184 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:191 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:222 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:225 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:232 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:270 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:285 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:307 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:322 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:354 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:361 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:384 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:387 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:390 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:397 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:422 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:429 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:459 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:466 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:494 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:497 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:504 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:540 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:555 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:578 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:581 B101 — pytest использует assert для проверки ожидаемого результата
tests/ru/hse/client/TestServerlessClientIntegrationData.py:596 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/ru/hse/client/TestServerlessClientIntegrationData.py:628 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_api_compatibility.py:17 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:54 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:55 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:57 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:58 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:60 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:61 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:62 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:18 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/test_regressions.py:24 B105 — синтетическое значение somePassword, wrongPassword или credential
tests/test_regressions.py:76 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:77 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:84 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:85 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:95 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:110 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:111 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:112 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:113 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:117 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:144 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:145 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:146 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:169 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:170 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:171 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:179 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:180 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:181 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:182 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:190 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_regressions.py:191 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_session_zero.py:17 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_session_zero.py:18 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_session_zero.py:19 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_session_zero.py:21 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_wire_compatibility.py:8 B101 — pytest использует assert для проверки ожидаемого результата
tests/test_wire_compatibility.py:9 B101 — pytest использует assert для проверки ожидаемого результата
Неожиданных замечаний 0.
````
