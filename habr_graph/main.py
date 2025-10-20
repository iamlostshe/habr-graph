"""Запуск сбора статей."""

from loguru import logger

from habr_graph.pars import fetch


async def main() -> None:
    logger.add("obsa-habr.log")
    for i in range(946696, 946596, -2):
        await fetch(i)
