"""Запуск сбора статей."""

import asyncio

from habr_graph.main import main

if __name__ == "__main__":
    asyncio.run(main())
