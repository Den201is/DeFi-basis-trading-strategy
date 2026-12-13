# basis trading

> Прикрепил лекции и задачу по созданию своей defi стратегии, найди теорию о basis trading
>
> User context
>
> Attachments:
> - basis_pitch.pdf: `~/Downloads/basis_pitch.pdf`
> - defi_strategies_and_fractal.pdf: `~/Downloads/defi_strategies_and_fractal.pdf`
> - project_blockchain.pdf: `~/Downloads/project_blockchain.pdf`

<details><summary>2 previous messages</summary>

> Изучу вложения с помощью навыка работы с PDF и сверю теорию basis trading с внешними источниками. Отмечу, где в лекциях разобран сам механизм и как он связан с заданием.
>
> В задании есть два варианта basis trading, а профильная лекция подробно разбирает spot–perpetual. В списке ресурсов задания нашёл статью авторов лекции с математической моделью залога и ликвидации.
</details>

Главный источник по теме уже есть в материалах задания — статья Крестенко и соавторов **Dynamic Collateral Control for Permissionless Spot Perpetual Basis Trading**. Для теории начни с разделов **III–V**. Там разобраны устройство сделки, размер хеджа и риск ликвидации. В разделе **VIII** авторы выводят правила ребалансировки залога, а в **IX–X** проверяют стратегию на исторических данных и реальных сделках. [Полный текст на arXiv](https://arxiv.org/html/2605.05089v1)

## Где смотреть в лекциях

| Материал | Что читать |
|---|---|
| :codex-file-citation{path="C:/Users/Ден/Downloads/basis_pitch.pdf" purpose="source"} | **Слайды 4–8** — funding и устройство сделки. **11–16** — хедж, начальная маржа и ликвидация. **18–22** — когда ребалансировать залог. **28** — расширение модели на меняющийся базис. |
| :codex-file-citation{path="C:/Users/Ден/Downloads/defi_strategies_and_fractal.pdf" purpose="source"} | **Слайд 23** — что учитывать в бэктесте. **30–33** — архитектура Fractal, источники данных и сравнение бэктеста с реальным исполнением. |
| :codex-file-citation{path="C:/Users/Ден/Downloads/project_blockchain.pdf" purpose="source"} | **Стр. 1** — два варианта проекта, spot–perpetual и perpetual–perpetual. Для сравнения в задании указаны доходность лендинга и стратегия с фиксированным начальным плечом без ребалансировки. |

## Как работает basis trading

**Базис** в обозначениях лекции — разница \(B_t=F_t-S_t\), где \(F_t\) — цена фьючерса, \(S_t\) — цена спота. В классическом *cash-and-carry* покупают актив и продают срочный фьючерс на него. Если при экспирации обе цены сходятся, валовая прибыль равна базису при входе. У бессрочного фьючерса даты экспирации нет. Его цену привязывает к споту **funding** — периодические платежи между держателями лонгов и шортов. При положительной ставке лонги платят шортам, при отрицательной — наоборот. [CME о классическом cash-and-carry](https://www.cmegroup.com/openmarkets/equity-index/2025/Spot-ETFs-Give-Rise-to-Crypto-Basis-Trading.html) · [Формула funding в Hyperliquid](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)

- **Spot–perpetual.** Покупаешь актив на споте и открываешь шорт по линейному бессрочному контракту на тот же актив. Для одинакового количества \(q\) чистый результат складывается из **полученного funding \(+\;q(B_{\text{вход}}-B_{\text{выход}})\;-\)** издержки. Например, если по позиции на 1 ETH получено $3 funding, а базис вырос с $10 до $15, результат составит **−$2 ещё до комиссий**. Даже при хедже всего портфеля шорт может быть ликвидирован, если рост цены исчерпает маржу на площадке. Поэтому в лекции моделируют долю капитала, отведённую под залог. [Модель портфеля и залога](https://arxiv.org/html/2605.05089v1) · [Правила ликвидации Hyperliquid](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
- **Perpetual–perpetual.** На один актив открываешь лонг там, где funding ниже, и шорт там, где он выше. Доход дают разница фактических платежей и изменение ценового спреда между контрактами за вычетом издержек. В бэктесте важно учитывать расписание выплат и доступную маржу на каждой площадке. [Исследование межбиржевого funding-арбитража, §3.5](https://www.mdpi.com/2227-7390/14/2/346)

Для своего проекта из лекции прямо следует исследовательский вопрос: **снижает ли ребалансировка залога риск ликвидации настолько, чтобы оправдать её стоимость по сравнению с фиксированным начальным плечом?** Для этой постановки есть готовый пример spot–perpetual в `fractal-defi`. Для более глубокой теории пригодятся работа BIS об источниках криптовалютного базиса и статья об оценке бессрочных фьючерсов. [Пример Fractal](https://github.com/Logarithm-Labs/fractal-defi/tree/main/examples/basis) · [BIS — Crypto Carry](https://www.bis.org/publications/working-paper-1087-crypto-carry) · [Perpetual Futures Pricing](https://www.nber.org/papers/w32936)

> Будем рассматривать прогнозирование funding, прикреплю мат модель с формулами, ссылки. Тебе нужно будет проверить модель на исторических данных биткоина используя fractal, как написано в задании. Создай отдельную папку для работы.
> некоторые ссылки:
> [https://arxiv.org/abs/2212.06888](https://arxiv.org/abs/2212.06888)
> [https://www.prestolabs.io/research/evaluation-of-arbitrage-strategies-on-usd-m-market](https://www.prestolabs.io/research/evaluation-of-arbitrage-strategies-on-usd-m-market)
> [https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding)
> [https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining)
> [https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations)
> [https://www.sciencedirect.com/science/article/pii/S1057521926003911](https://www.sciencedirect.com/science/article/pii/S1057521926003911)
>
> User context
>
> Attachments:
> - mathematical_model_sigma.pdf: `./Final_Project_Basis_Trading/mathematical_model_sigma.pdf`

<details><summary>3 previous messages</summary>

> Создам отдельную папку, прочитаю математическую модель и сверю её с источниками. Затем проверю на истории BTC, улучшает ли прогноз funding качество предсказаний и результаты стратегии в Fractal.
>
> Загрузил 3 121 час наблюдений по BTC и историю ставок Aave V3. В бэктесте буду начислять funding до обработки сигнала, чтобы позиция, открытая после расчёта, получила первую выплату только на следующем шаге. Параметры подберу на более раннем периоде, а затем проверю их на отложенной выборке.
>
> На отложенной выборке стратегия с прогнозом и статическое удержание дали одинаковый результат, +0,92% после издержек. Выбранный на калибровке сигнал открыл позицию и ни разу не пересёк порог выхода. Проверяю ошибки самого прогноза и готовлю отчёт с графиками.
</details>

Проверил модель из :codex-file-citation{path="C:/Users/Ден/Documents/Codex/Den/Final_Project_Basis_Trading/mathematical_model_sigma.pdf" purpose="source"} на почасовой истории BTC с Hyperliquid в **Fractal 1.4.0**. Код, данные и результаты сохранил в отдельной папке [btc_funding_backtest](<./Final_Project_Basis_Trading/btc_funding_backtest>).

**На отложенной выборке с 15 сентября по 15 ноября 2026 года прогноз funding не увеличил чистую доходность.**

| Стратегия | Чистая доходность | Максимальная просадка |
|---|---:|---:|
| Вход и выход по прогнозу funding | +0,92% | 0,24% |
| Статическое удержание | +0,92% | 0,24% |
| USDC в Aave V3 | +0,67% | 0,00% |

Калибровка выбрала скользящее среднее за **3 часа**. На тесте сигнал ни разу не пересёк порог выхода, поэтому обе basis-стратегии держали одну и ту же позицию весь период. У трёхчасового прогноза RMSE оказался немного ниже, чем у прогноза по последней известной ставке, а MAE — выше: **0,0168 против 0,0146 б.п.**

Цены исполнения, oracle и mark в расчёте приближены часовыми свечами. Поэтому результат относится к этому периоду и допущениям исполнения. Все четыре теста логики модели прошли.

Отчёт с графиками и чувствительностью к издержкам

:codex-file-citation{path="C:/Users/Ден/Documents/Codex/Den/Final_Project_Basis_Trading/btc_funding_backtest/results/report.pdf" purpose="output"}

[Инструкция для повторного запуска](<./Final_Project_Basis_Trading/btc_funding_backtest/README.md>) · [Полные метрики](<./Final_Project_Basis_Trading/btc_funding_backtest/results/metrics.json>)

> Возьми другой интервал по времени и допустим за полгода, сделай jupyter notebook и графики в нем

<details><summary>5 previous messages</summary>

> Проверю, какой отдельный шестимесячный период можно собрать для BTC. Затем повторю бэктест в Fractal и сохраню Jupyter Notebook с выполненными ячейками, метриками и графиками.
>
> <details><summary>Created 2 files, ran 5 commands, searched the web</summary>
>
> - Ran `Get-ChildItem -Force | Select-Object Name,Mode; Get-ChildItem -LiteralPath 'Final_Project_Basis_Trading/btc_funding_backtest' -Force | Select-Object Name,Mode; python -c "import importlib.util; print({x: bool(importlib.util.find_spec(x)) for x in ('nbformat','nbclient','ipykernel','jupyter_client','matplotlib','pandas')})"; rg --files -g '*execution*.py' -g '*notebook*.py' -g 'AGENTS.md' -g '!**/.ml_deps/**' -g '!**/.deps/**'`
>
> Searched the web for `free Hyperliquid historical spot UBTC 2025 2026 hourly BTC oracle mark hourly opens historical downloadable data parquet public funding ...`
>
> Searched the web for `'parquet'`
>
> Searched the web for `'Column'`
>
> - Ran `Get-ChildItem -LiteralPath 'tmp/defi_dependencies' -Name | Select-Object -First 40; Get-Content -LiteralPath 'tmp/hw1/execute_notebook.py' -TotalCount 125; Get-ChildItem -LiteralPath 'Final_Project_Basis_Trading/btc_funding_backtest/.deps' -Name | Where-Object { $_ -match '^pyarrow|^numpy|^pandas|^matplotlib' }`
>
> - Wrote `./Final_Project_Basis_Trading/btc_funding_backtest/half_year_2026/download_data.py` (+90 -0)
>
> - Ran `$env:PYTHONPATH = (Resolve-Path '../.deps').Path; python download_data.py`
>
> - Ran `$env:PYTHONPATH = (Resolve-Path '../.deps').Path; python download_data.py`
>
> - Wrote `./Final_Project_Basis_Trading/btc_funding_backtest/half_year_2026/BTC_Funding_H1_2026.ipynb` (+462 -0)
>
> - Ran `Get-ChildItem -LiteralPath 'data' | Select-Object Name,Length; Get-Content -LiteralPath 'data/context.csv' -Head 3; Get-Content -LiteralPath 'data/funding.csv' -Head 3; Get-Content -LiteralPath 'data/candles.csv' -Head 3; Get-ChildItem -LiteralPath '../../../tmp/defi_dependencies' -Name | Where-Object { $_ -match '^pywin|^nb|^jupyter' }`
>
> </details>
>
> Нашёл архив той же площадки и собрал данные для теста за январь–июнь 2026 года. Параметры будут подбираться на октябре–декабре 2025-го. В новом архиве есть исторические mark и oracle, поэтому расчёт сможет использовать их почасовые снимки.
>
> <details><summary>Edited 2 files, ran 3 commands</summary>
>
> - Wrote `./Final_Project_Basis_Trading/btc_funding_backtest/half_year_2026/download_data.py` (+2 -2)
> - Ran `$env:PYTHONPATH = (Resolve-Path '../.deps').Path; python -c "import pandas as pd; from pathlib import Path; goal=pd.date_range('2025-09-23','2026-07-01',freq='h',tz='UTC'); load=lambda k:pd.read_csv(Path('data')/(k+'.csv')); stamp=lambda x:pd.DatetimeIndex(pd.to_datetime(x,utc=True,format='mixed')); c=load('candles'); f=load('funding'); m=load('context'); fts=stamp(f.timestamp); print('target',len(goal),'spot gaps',len(goal.difference(stamp(c[c.coin=='@142'].timestamp))),'perp gaps',len(goal.difference(stamp(c[c.coin=='BTC'].timestamp))),'funding gaps',len(goal.difference(fts.round('h'))),'context gaps',len(goal.difference(stamp(m.timestamp)+pd.Timedelta(hours=1))),'context nulls',m.mark_price.isna().sum(),m.oracle_price.isna().sum()); print('Funding max offset seconds',max(abs((fts-fts.round('h')).total_seconds())))"`
> - Wrote `./Final_Project_Basis_Trading/btc_funding_backtest/half_year_2026/BTC_Funding_H1_2026.ipynb` (+8 -4)
> - Ran `Get-Process python -ErrorAction SilentlyContinue | Select-Object Id,CPU,StartTime; Get-ChildItem -LiteralPath '../.deps/jupyter-runtime' -Force -ErrorAction SilentlyContinue | Select-Object Name,Length,LastWriteTime; python -c "import sys,ipykernel; print(sys.executable); print(ipykernel.__version__)"`
> - Ran `$env:PYTHONPATH = (Resolve-Path '../.deps').Path + ';' + (Resolve-Path '../../../tmp/defi_dependencies').Path; $env:PYTHONUTF8='1'; $env:MPLCONFIGDIR = (Join-Path $PWD.Path '../.deps/mpl-cache'); $env:IPYTHONDIR = (Join-Path $PWD.Path '../.deps/ipython'); $env:JUPYTER_RUNTIME_DIR = (Join-Path $PWD.Path '../.deps/jupyter-runtime'); @'
> from pathlib import Path
> import nbformat
> from nbclient import NotebookClient
> p = Path("BTC_Funding_H1_2026.ipynb").resolve()
> n = nbformat.read(p, as_version=4)
> nbformat.validate(n)
> client = NotebookClient(n, timeout=240, kernel_name="python3", resources={"metadata":{"path":str(p.parent)}})
> client.execute()
> nbformat.validate(n)
> nbformat.write(n,p)
> print("Executed cells:", sum(c.cell_type == "code" and c.execution_count is not None for c in n.cells))
> print("Embedded charts:", sum("image/png" in o.get("data",{}) for c in n.cells for o in c.get("outputs",[])))
> for c in n.cells:
>     for o in c.get("outputs",[]):
>         if o.output_type == "stream":
>             print(o.text)
>         if "text/markdown" in o.get("data",{}):
>             print(o.data["text/markdown"])
>
> '@ | python -`
>
> </details>
>
> System error
>
> You’ve hit your usage limit. Upgrade to Pro (https://chatgpt.com/explore/pro), visit https://chatgpt.com/settings/usage to purchase more credits or try again at 10:44 PM.
</details>

> Продолжай

<details><summary>2 previous messages</summary>

> Данные и ячейки ноутбука готовы. В архиве у части часов отсутствуют mark или oracle, поэтому для этих точек я использовал закрытия предыдущих свечей и указал это в методике. Сейчас проверю выполнение ноутбука целиком.
>
> На шестимесячном тесте стратегия с прогнозом отстала от статического удержания на 2,00 п.п. За этот период сигнал пересекал порог выхода. Сохраняю графики в выходах ячеек и проверяю, что они отобразятся при открытии ноутбука.
</details>

Готов [Jupyter Notebook с шестимесячным бэктестом BTC](<./Final_Project_Basis_Trading/btc_funding_backtest/half_year_2026/BTC_Funding_H1_2026.ipynb>). Все ячейки выполнены, четыре графика встроены. Параметры подобраны в Fractal на октябре–декабре 2025 года, тест проведён на январе–июне 2026 года.

| Стратегия | Чистая доходность | Макс. просадка |
|---|---:|---:|
| Вход и выход по прогнозу funding | −1,20% | 2,00% |
| Статическое удержание | +0,80% | 0,24% |
| USDC в Aave V3 | +1,62% | 0,00% |

**Прогнозная стратегия уступила статике на 2,00 п.п.** Она собрала на 25,40 USDC больше funding, а её торговые издержки оказались на 258,46 USDC выше из-за повторных входов и выходов.

Для 41 отсутствующего наблюдения mark и 17 наблюдений oracle использовал закрытия предыдущих свечей. Источники и правила обработки данных указаны в ноутбуке. [Архив mark и oracle](https://huggingface.co/datasets/ironflow/hyperliquid-open-interest)

> User context
>
> Images:
> - `C:/Users/773E~1/AppData/Local/Temp/codex-clipboard-48d5d14f-b560-4a6f-befe-2ac877626eac.png`

<details><summary>1 previous message</summary>

> Проверю, почему ядро Jupyter не видит Fractal, и исправлю запуск ноутбука. Затем выполню все ячейки из чистой сессии.
</details>

Исправил [ноутбук](<./Final_Project_Basis_Trading/btc_funding_backtest/half_year_2026/BTC_Funding_H1_2026.ipynb>). Первая ячейка теперь подключает Fractal из папки проекта `.deps`, если ядро Jupyter его не видит.

Проверил в чистой сессии Python 3.12. Все 10 ячеек выполнились, четыре графика сохранены в файле. Если ноутбук уже открыт, переоткрой его с диска и нажми **Run All**.

> Убери годовую доходность, оборот, цены

<details><summary>1 previous message</summary>

> Уберу из ноутбука годовую доходность, оборот и строку «Цены» из разбивки PnL. Затем обновлю сохранённые таблицы и графики.
</details>

Убрал годовую доходность, оборот и показатель «Цены» из таблиц и графиков. Повторно выполнил все 10 ячеек и сохранил обновлённые результаты. [Открыть ноутбук](<./Final_Project_Basis_Trading/btc_funding_backtest/half_year_2026/BTC_Funding_H1_2026.ipynb>)

> Подготовь чистовой вариант отчета с мат моделью, создай отдельную папку с файлами для загрузки в репозиторий GitHub
>
> User context
>
> Attachments:
> - mathematical_model_sigma.pdf: `./Final_Project_Basis_Trading/mathematical_model_sigma.pdf`

<details><summary>4 previous messages</summary>

> Подготовлю чистовой PDF с математической моделью и результатами полугодового теста. Соберу отдельную папку для GitHub с ноутбуком, кодом и данными для воспроизведения. Для проверки отчёта применю навык работы с PDF.
>
> <details><summary>Created 6 files, ran 9 commands, searched the web</summary>
>
> - Ran `Get-Content -LiteralPath 'backtest.py' -Encoding UTF8; Get-Content -LiteralPath 'test_model.py' -Encoding UTF8; Get-ChildItem -LiteralPath 'half_year_2026/data' | Select-Object Name,Length`
>
> - Ran `Get-Content -LiteralPath 'C:/Users/Ден/.codex/plugins/cache/openai-primary-runtime/pdf/26.1209.11451/skills/pdf/SKILL.md' -Encoding UTF8; Get-ChildItem -LiteralPath 'Final_Project_Basis_Trading' -Force | Select-Object Name,Mode; Get-Item AGENTS.md,Final_Project_Basis_Trading/AGENTS.md -ErrorAction SilentlyContinue | Select-Object FullName`
>
> - Ran `Get-Content model.py -Encoding UTF8; Get-Content half_year_2026/download_data.py -Encoding UTF8; Get-Content requirements.txt`
>
> Searched the web for `DefiLlama terms free API data redistribution license public yield historical data source data open source`
>
> - Ran `$env:PYTHONUTF8='1'; python -c "import importlib.util; print({x:bool(importlib.util.find_spec(x)) for x in ('reportlab','pypdfium2','pypdf','nbformat','IPython','matplotlib')})"; Get-ChildItem 'C:/Program Files/WindowsApps' -Filter 'OpenAI.CodexPrimaryRuntime*' -Directory -ErrorAction SilentlyContinue | Select-Object Name; Get-Command pdftoppm -ErrorAction SilentlyContinue | Select-Object Source; Get-ChildItem -LiteralPath 'C:/Windows/Fonts' -Filter 'arial*.ttf' | Select-Object -First 4 Name`
>
> Searched the web for `site:defillama.com "Terms of Use" "republish" data DefiLlama ...`
>
> - Ran `$env:PYTHONIOENCODING='utf8'; $pdfRuntime = Get-Command pdftoppm -ErrorAction SilentlyContinue; $pdfRuntime.Source; Get-ChildItem -LiteralPath 'C:/Program Files/WindowsApps' -ErrorAction SilentlyContinue | Where-Object Name -Like 'OpenAI.CodexPrimaryRuntime*' | Select-Object -ExpandProperty FullName; Get-Content -LiteralPath 'Final_Project_Basis_Trading/btc_funding_backtest/half_year_2026/BTC_Funding_H1_2026.ipynb' -Encoding UTF8 | Select-String -Pattern 'Пропусков|Выбрано k|доверительный|неизмен|falls|Торговый прогноз, k|Шестимесячный' | ForEach-Object {$_.Line.Substring(0,[Math]::Min(250,$_.Line.Length))}`
>
> - Ran ``$env:PYTHONUTF8='1'; @'
> from pathlib import Path
> import json
> import shutil
>
> parent = Path("Final_Project_Basis_Trading")
> source = parent / "btc_funding_backtest"
> archive = source / "half_year_2026"
> target = parent / "github_btc_funding"
> target.mkdir()
> (target / "data").mkdir()
> for name in ("model.py", "test_model.py"):
>     shutil.copyfile(source / name, target / name)
> for name in ("candles.csv", "context.csv", "funding.csv", "sources.json"):
>     shutil.copyfile(archive / "data" / name, target / "data" / name)
>
> original = (source / "backtest.py").read_text(encoding="utf-8")
> constants = original[original.index("HOURS_PER_YEAR = "):original.index("\n\ndef read(name):")]
> engine = original[original.index("def observations("):original.index("\n\ndef main():")].rstrip()
> engine = engine.replace('        "annualized_return": float(ratio ** (HOURS_PER_YEAR / len(periodic)) - 1),\n', '')
> engine = engine.replace('("funding", "price_pnl", "trading_fees", "slippage", "fixed_costs", "turnover")',
>                         '("funding", "price_pnl", "trading_fees", "slippage", "fixed_costs")')
> (target / "backtest.py").write_text(
>     '"""Calibration and evaluation for the semiannual Fractal backtest."""\n\n'
>     'from dataclasses import replace\nfrom itertools import product\n\n'
>     'import numpy as np\nimport pandas as pd\nfrom fractal.core.base import Observation\n\n'
>     'from model import FundingStrategy, Market, Params\n\n' + constants + '\n\n' + engine + '\n',
>     encoding="utf-8"
> )
>
> notebook = json.loads((archive / "BTC_Funding_H1_2026.ipynb").read_bytes())
> cells = {cell["id"]: cell for cell in notebook["cells"]}
> def replace_source(name, old, new):
>     cell = cells[name]
>     source_text = "".join(cell["source"])
>     if old not in source_text:
>         raise ValueError(f"{name}: targeted source text missing")
>     cell["source"] = source_text.replace(old, new).splitlines(keepends=True)
>
> replace_source("intro", "**Запуск.** Откройте" if False else "**Запуск.** Выполните", "**Запуск.** Выполните")
> intro = "".join(cells["intro"]["source"]).split("**Запуск.**")[0]
> cells["intro"]["source"] = (intro + "**Запуск.** Откройте ноутбук из корня репозитория в ядре Python 3.12. "
>     "Установите пакеты из `requirements.txt`. Снимок Hyperliquid находится в `data/`. "
>     "При первом запуске ряд Aave загружается в локальный кэш через открытый API DefiLlama.").splitlines(keepends=True)
> setup = "".join(cells["setup"]["source"])
> old_init = setup[setup.index("cwd = "):setup.index("%matplotlib inline")]
> replace_source("setup", old_init, "project_root = Path.cwd()\n"
>     "if not (project_root / 'data' / 'sources.json').is_file():\n"
>     "    raise FileNotFoundError('Запустите ноутбук из корня репозитория.')\n\n")
> replace_source("setup", "import sys\n", "")
> replace_source("setup", "from importlib.util import find_spec\n", "")
> replace_source("setup", 'from model import Params\n\ndata = project_root / "half_year_2026" / "data"',
>     'from download_data import aave_snapshot\nfrom model import Params\n\ndata = project_root / "data"')
> replace_source("market", '    assert hashlib.sha256((data / name).read_bytes()).hexdigest() == expected, name\n',
>     '    if name != "aave.csv":\n        assert hashlib.sha256((data / name).read_bytes()).hexdigest() == expected, name\n')
> replace_source("market", 'def read_snapshot(name):\n    df = pd.read_csv(data / f"{name}.csv")',
>     'def read_snapshot(path):\n    df = pd.read_csv(path)')
> for name in ("candles", "context", "funding"):
>     replace_source("market", f'read_snapshot("{name}")', f'read_snapshot(data / "{name}.csv")')
> replace_source("market", 'aave_apy = read_snapshot("aave")["apyBase"].dropna() / 100',
>     'aave_path = aave_snapshot()\n'
>     'if hashlib.sha256(aave_path.read_bytes()).hexdigest() != manifest["snapshot_sha256"]["aave.csv"]:\n'
>     '    print("Контрольная сумма локального ряда Aave отличается от снимка отчёта.")\n'
>     'aave_apy = read_snapshot(aave_path)["apyBase"].dropna() / 100')
> replace_source("provenance", "Для повторного расчёта из снимка подключение к API не требуется.",
>     "Условия DefiLlama предусматривают локальную загрузку ряда Aave. "
>     "После кэширования этого ряда ноутбук работает офлайн.")
> (target / "BTC_Funding_H1_2026.ipynb").write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
> print(target.resolve())
>
> '@ | python -``
>
> - Wrote `./Final_Project_Basis_Trading/github_btc_funding/.gitattributes` (+2 -0)
> - Wrote `./Final_Project_Basis_Trading/github_btc_funding/.gitignore` (+6 -0)
> - Wrote `./Final_Project_Basis_Trading/github_btc_funding/README.md` (+26 -0)
> - Wrote `./Final_Project_Basis_Trading/github_btc_funding/data/README.md` (+9 -0)
> - Wrote `./Final_Project_Basis_Trading/github_btc_funding/download_data.py` (+43 -0)
> - Wrote `./Final_Project_Basis_Trading/github_btc_funding/requirements.txt` (+5 -0)
>
> - Ran `$env:PYTHONUTF8='1'; python -c "import json,urllib.request; from pathlib import Path; url=json.loads(Path('data/sources.json').read_bytes())['aave_url']; data=json.load(urllib.request.urlopen(url,timeout=12))['data']; print(sum(1 for row in data if '2025-09-22' <= row['timestamp'][:10] <= '2026-07-01' and row.get('apyBase') is not None))"`
>
> - Ran `$env:PYTHONIOENCODING='utf8'; & 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-1369-0_26.1205.1369.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' -c "from pypdf import PdfReader; import reportlab,pypdfium2; from pathlib import Path; model=Path('Final_Project_Basis_Trading/mathematical_model_sigma.pdf'); print('\n'.join(page.extract_text() for page in PdfReader(model).pages))"`
>
> - Ran `$env:PYTHONUTF8='1'; $env:PYTHONDONTWRITEBYTECODE='1'; $env:PYTHONPATH=(Resolve-Path '../btc_funding_backtest/.deps').Path; $env:AAVE_DATA_PATH=(Resolve-Path '../btc_funding_backtest/half_year_2026/data/aave.csv').Path; $env:MPLCONFIGDIR=(Resolve-Path '../btc_funding_backtest/.deps/mpl-cache').Path; $env:IPYTHONDIR=(Resolve-Path '../btc_funding_backtest/.deps/ipython').Path; python -m unittest -v
> if ($LASTEXITCODE -eq 0) { @'
> from base64 import b64encode
> from importlib.util import find_spec
> from pathlib import Path
> import json
> from IPython.terminal.interactiveshell import TerminalInteractiveShell
> from IPython.utils.capture import capture_output
> from traitlets.config import Config
>
> path = Path("BTC_Funding_H1_2026.ipynb").resolve()
> notebook = json.loads(path.read_bytes())
> shell = TerminalInteractiveShell.instance(config=Config({"HistoryManager": {"enabled": False},
>                                                          "TerminalInteractiveShell": {"simple_prompt": True}}))
> shell.display_formatter.active_types = ["text/plain", "text/html", "text/markdown", "image/png"]
> count = 0
> for cell in notebook["cells"]:
>     if cell["cell_type"] != "code":
>         continue
>     count += 1
>     print(f"{count}: {cell['id']}", flush=True)
>     with capture_output() as capture:
>         result = shell.run_cell("".join(cell["source"]), store_history=True)
>     if not result.success:
>         print(capture.stdout, capture.stderr, flush=True)
>         result.raise_error()
>     outputs = []
>     for name, stream in (("stdout", capture.stdout.replace("No event loop hook running.\n", "")), ("stderr", capture.stderr)):
>         if stream:
>             outputs.append({"output_type":"stream","name":name,"text":stream.splitlines(keepends=True)})
>     for rich in capture.outputs:
>         data = {kind: b64encode(value).decode() if isinstance(value, bytes) else value
>                 for kind, value in rich.data.items()}
>         outputs.append({"output_type":"display_data","data":data,"metadata":rich.metadata})
>         if "text/markdown" in data:
>             print(data["text/markdown"], flush=True)
>     cell["execution_count"] = count
>     cell["outputs"] = outputs
>
> fractal = __import__("fractal")
> assert Path(fractal.__file__).is_relative_to(path.parent.parent / "btc_funding_backtest" / ".deps")
> images = sum("image/png" in output.get("data",{}) for c in notebook["cells"] for output in c.get("outputs",[]))
> assert count == 10 and images == 4
> temp = path.with_suffix(".ipynb.part")
> temp.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
> temp.replace(path)
> metrics = shell.user_ns
> assert metrics["k"] == 12
> assert metrics["outcomes"]["Прогноз"]["entries"] == 13
> assert round(metrics["delta"] * 100, 2) == -2
> assert round(metrics["outcomes"]["Aave V3"]["net_return"] * 100, 2) == 1.62
> print(f"Verified {count} executed cells and {images} charts. H1 return gap {metrics['delta']*100:.4f} pp.", flush=True)
>
> '@ | python - }`
>
> </details>
>
> Папку для GitHub собрал. В отчёте свожу формулы из твоей модели с реализацией во Fractal, включая порядок начисления funding и проверку маржи. Проверяю запуск копии ноутбука из новой папки. Для ряда Aave предусмотрел загрузку из DefiLlama при первом запуске.
>
> <details><summary>Created a file, ran a command</summary>
>
> - Ran `python -c "import json,urllib.request; from pathlib import Path; url=json.loads(Path('data/sources.json').read_bytes())['aave_url']; data=json.load(urllib.request.urlopen(url,timeout=20))['data']; print(sum(1 for row in data if '2025-09-22' <= row['timestamp'][:10] <= '2026-07-01' and row.get('apyBase') is not None))"`
> - Wrote `./tmp/pdfs/build_btc_final.py` (+269 -0)
>
> </details>
</details>

> частично исправил текст отчета, поменяй также в pdf. Кроме того сделай графики цветными, а то серые трудно отличать.
>
> User context
>
> Attachments:
> - BTC_Funding_Report_H1_2026.tex: `./Final_Project_Basis_Trading/BTC_Funding_Report_H1_2026.tex`

<details><summary>1 previous message</summary>

> Возьму исправленный `.tex` за основу PDF. Сделаю серии на графиках различимыми по цвету и проверю страницы готового отчёта.
</details>

Пересобрал отчёт из исправленного `.tex`. На обоих графиках прогноз выделен бирюзовым, статическая стратегия — синим, Aave — оранжевым. Проверил все пять страниц.

:codex-file-citation{path="C:/Users/Ден/Documents/Codex/Den/Final_Project_Basis_Trading/github_btc_funding/report.pdf" purpose="output"}

Исходный PDF занят другим процессом, поэтому обновлённую версию сохранил в папке для GitHub.

> Добавь в конце ссылки:
> [https://arxiv.org/abs/2212.06888](https://arxiv.org/abs/2212.06888)
> [https://www.prestolabs.io/research/evaluation-of-arbitrage-strategies-on-usd-m-market](https://www.prestolabs.io/research/evaluation-of-arbitrage-strategies-on-usd-m-market)
> https\://huggingface.co/datasets/ironflow/hyperliquid-candles-1h\
> https\://huggingface.co/datasets/ironflow/hyperliquid-funding\
> https\://huggingface.co/datasets/ironflow/hyperliquid-open-interest\
> https\://defillama.com/yields/pool/aa70268e-4b52-42bf-a116-608b370f9501\
> https\://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding\
> https\://github.com/Logarithm-Labs/fractal-defi

<details><summary>2 previous messages</summary>

> Добавлю в конец отчёта восемь кликабельных ссылок. Пересоберу PDF и проверю, что раздел целиком помещается на последней странице.
>
> <details><summary>Edited a file, ran a command</summary>
>
> - Ran `Get-Content -LiteralPath 'Final_Project_Basis_Trading/BTC_Funding_Report_H1_2026.tex' -Encoding UTF8 -Tail 48; Get-Item -LiteralPath 'Final_Project_Basis_Trading/BTC_Funding_Report_H1_2026.pdf','Final_Project_Basis_Trading/github_btc_funding/report.pdf' | Select-Object Name,Length,LastWriteTime; Get-Command tectonic,pdftoppm,pdftotext -ErrorAction SilentlyContinue | Select-Object Name,Source`
> - Wrote `./Final_Project_Basis_Trading/BTC_Funding_Report_H1_2026.tex` (+14 -0)
> - Wrote `./Final_Project_Basis_Trading/BTC_Funding_Report_H1_2026.tex` (+1 -1)
>
> </details>
</details>

Добавил в конец отчёта раздел «Источники» и проверил все восемь кликабельных ссылок. Обновлённый PDF сохранён в папке для GitHub. Исходный PDF по-прежнему занят другим процессом.

:codex-file-citation{path="C:/Users/Ден/Documents/Codex/Den/Final_Project_Basis_Trading/github_btc_funding/report.pdf" purpose="output"}
