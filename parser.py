import asyncio
import json  # Добавили импорт для работы с файлами json
import logging
import time

import aiohttp

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)

URLS = [
    "https://google.com",
    "https://github.com",
    "https://python.org",
    "https://this-site-does-not-exist-12345.com",
]


async def check_url(session, url):
    logging.info(f"Начинаю проверку: {url}")
    start_time = time.time()

    try:
        async with session.get(url, timeout=5) as response:
            elapsed = time.time() - start_time
            logging.info(
                f"✅ {url} ответил за {elapsed:.2f} сек. Статус: {response.status}"
            )
            return {
                "url": url,
                "status": response.status,
                "time": round(elapsed, 3),
                "error": None,
            }

    except Exception as e:
        logging.error(f"❌ Ошибка при проверке {url}: {e}")
        return {"url": url, "status": None, "time": None, "error": str(e)}


async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [check_url(session, url) for url in URLS]
        results = await asyncio.gather(*tasks)

        print("\n--- Финальные результаты ---")
        for res in results:
            print(res)

        # --- НАШ НОВЫЙ БЛОК: СОХРАНЕНИЕ В ФАЙЛ ---
        filename = "results.json"
        with open(filename, "w", encoding="utf-8") as f:
            # ensure_ascii=False сохранит читаемый текст, indent=4 сделает красивые отступы
            json.dump(results, f, ensure_ascii=False, indent=4)

        logging.info(f"💾 Результаты успешно сохранены в файл: {filename}")


if __name__ == "__main__":
    asyncio.run(main())
