# Данные

`candles.csv`, `funding.csv` и `context.csv` получены из архивов **Ironflow (ironflow.sh)** с данными Hyperliquid под лицензией [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Выбраны инструменты BTC perpetual и UBTC/USDC, нужные поля и часы с 22 сентября 2025 года по 2 июля 2026 года. Строки упорядочены по времени и сохранены в CSV. Точные версии исходных архивов и их SHA-256 указаны в [sources.json](sources.json).

- [Часовые свечи](https://huggingface.co/datasets/ironflow/hyperliquid-candles-1h)
- [Рассчитанные ставки funding](https://huggingface.co/datasets/ironflow/hyperliquid-funding)
- [Исторические mark и oracle](https://huggingface.co/datasets/ironflow/hyperliquid-open-interest)

Исторический базовый APY USDC Aave V3 на Ethereum предоставлен DefiLlama. Ноутбук загружает его в локальный кэш `aave.csv`, который исключён из Git в соответствии с условиями провайдера. Контрольная сумма исходного снимка сохранена для сравнения с повторной выгрузкой. [Пул Aave V3](https://defillama.com/yields/pool/aa70268e-4b52-42bf-a116-608b370f9501) · [Условия использования DefiLlama](https://defillama.com/terms)
