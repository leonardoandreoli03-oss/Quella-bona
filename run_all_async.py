# run_all_async.py
import asyncio

# Assicurati che i nomi dei file e delle funzioni corrispondano
from main_bot import create_main_app
from Laura_bot import create_laura_app
from Sara_bot import create_sara_app
from Gabriele_bot import create_gabriele_app
from Beatrice_bot import create_beatrice_app
from Francesco_bot import create_francesco_app
from Chris_bot import create_chris_app

async def main():
    # Crea tutte le app
    main_app = create_main_app()
    laura_app = create_laura_app()
    sara_app = create_sara_app()
    gabriele_app = create_gabriele_app()
    beatrice_app = create_beatrice_app()
    francesco_app = create_francesco_app()
    chris_app = create_chris_app

    print("Avvio di tutti i 7 bot...")

    # Avvia tutti i polling contemporaneamente
    await asyncio.gather(
        main_app.run_polling(poll_interval=1.0),
        laura_app.run_polling(poll_interval=1.0),
        sara_app.run_polling(poll_interval=1.0),
        gabriele_app.run_polling(poll_interval=1.0),
        beatrice_app.run_polling(poll_interval=1.0),
        francesco_app.run_polling(poll_interval=1.0),
        chris_app.run_polling(poll_interval=1.0)
    )

if __name__ == "__main__":
    asyncio.run(main())