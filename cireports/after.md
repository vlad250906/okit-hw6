# Отчёт по автопроверке проекта

Коммит `974df77669018c6d1caab8bd2132f42865d7e879`

## 1. black --check --diff src tests scripts vulture_whitelist.py

Код возврата `0`

````text
All done! ✨ 🍰 ✨
21 files would be left unchanged.

````

## 2. flake8 src --extend-ignore=CCR001

Код возврата `0`

````text

````

## 3. flake8 src --select=CCR001 --max-cognitive-complexity=7

Код возврата `0`

````text

````

## 4. pyrefly check

Код возврата `0`

````text
 INFO Checking project configured at `./pyrefly.toml`
 INFO 0 errors

````

## 5. vulture src vulture_whitelist.py

Код возврата `0`

````text

````

## 6. bandit -r src

Код возврата `0`

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
Run started:2026-12-13 00:43:36.503459+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 425
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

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

## 7. pytest -q --tb=short

Код возврата `0`

````text
........................................................................ [ 77%]
.....................                                                    [100%]
93 passed in 6.26s

````

## 8. vulture tests scripts/vulture_tests.py

Код возврата `0`

````text

````

## 9. python scripts/audit_tests.py

Код возврата `0`

````text
$ bandit -r tests -f json
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
tests/ru/hse/client/TestServerClientSystem.py 6 B404 Consider possible security implications associated with the subprocess module. reviewed
tests/ru/hse/client/TestServerClientSystem.py 53 B603 subprocess call - check for execution of untrusted input. reviewed
tests/ru/hse/client/TestServerClientSystem.py 71 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 72 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 73 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 78 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 80 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 81 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 82 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 86 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 88 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 89 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 90 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerClientSystem.py 91 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 19 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 34 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 35 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 36 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 43 B105 Possible hardcoded password: 'wrongPassword' reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 63 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 66 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 72 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 75 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 86 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 103 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 106 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 107 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 110 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 113 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 120 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 141 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 144 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 147 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 150 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 153 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 160 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 179 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 182 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 189 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 209 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 212 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 215 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 218 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 221 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 228 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 249 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 252 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 255 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 258 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 261 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 273 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 276 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 279 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 282 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 293 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 296 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 299 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 302 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 313 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 316 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 319 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 322 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 339 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 342 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 345 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 348 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 351 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 365 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 368 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 371 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 374 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 377 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 391 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 394 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 397 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 400 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 403 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 410 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 433 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 436 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 439 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 442 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountManagerAuth.py 445 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 27 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 30 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 33 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 57 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 58 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 61 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 64 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 67 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 99 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 102 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 105 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 121 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 124 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 127 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 152 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 153 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 156 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 187 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 188 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 191 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 194 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 197 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 227 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 230 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 233 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 248 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 251 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 254 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 277 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 278 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 281 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 284 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 287 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 318 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 321 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 324 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessAccountModuleData.py 336 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 20 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 35 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 36 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 51 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 69 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 76 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 99 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 106 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 129 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 137 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 159 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 162 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 165 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 184 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 187 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 188 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 195 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 214 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 226 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 247 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 250 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 257 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 281 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 284 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py 285 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 19 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 41 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 46 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 76 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 79 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 94 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 123 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 126 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 133 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 153 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 160 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 184 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 191 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 221 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 224 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 231 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 267 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 282 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 304 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 319 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 350 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 357 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 380 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 383 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 386 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 393 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 418 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 425 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 454 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 461 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 489 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 492 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 499 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 534 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 549 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 571 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 574 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 589 B105 Possible hardcoded password: 'somePassword' reviewed
tests/ru/hse/client/TestServerlessClientIntegrationData.py 620 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 17 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 18 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 19 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 25 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 26 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 31 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 32 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 40 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 41 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 48 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 62 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 63 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 64 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 75 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 76 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 80 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 82 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 91 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
tests/test_regressions.py 92 B101 Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. reviewed
Bandit tests exit code: 1
By rule: {'B404': 1, 'B603': 1, 'B101': 169, 'B105': 32}

````

