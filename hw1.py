from pathlib import Path
import shutil
import argparse

def dir_move(initial_dir:Path, dist:Path):

    try:
        things = list(initial_dir.iterdir())
    except Exception as e:
        print(f"Помилка доступу до директорії {initial_dir}: {e}")
        return 
    
    for item in things:

        if item.is_dir():
            dir_move(item, dist)

        elif item.is_file():

            suf = item.suffix.lower()
            name = item.name

            dir_for_suf = dist / suf

            try:
                dir_for_suf.mkdir(parents=True, exist_ok=True)
            except Exception as e:
                print(f"Не вдалося створити директорію {dir_for_suf}: {e}")
                continue

            try:
                shutil.copy(item, dir_for_suf / name)
                print(f'Копіювання вдалося: {item} -> {dir_for_suf}')
            except Exception as e:
                print(f'Помилка копіювання {item}, type: {e}')

def main():
    parser = argparse.ArgumentParser(description="Рекурсивне сортування файлів за розширеннями.")
    parser.add_argument("source", help="Вихідна директорія")
    parser.add_argument(
        "dist",
        nargs="?",        
        default="dist",   
        help="Директорія призначення (за замовчуванням dist)"
    )

    args = parser.parse_args()

    initial_dir = Path(args.source)
    dist_dir = Path(args.dist)

    if not initial_dir.is_dir():
        print("Вихідна директорія не існує.")
        return

    dist_dir.mkdir(exist_ok=True)

    dir_move(initial_dir, dist_dir)


if __name__ == "__main__":
    main()



