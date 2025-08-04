import yt_dlp
import os

def download_media(url, download_type):
    """
    Завантажує медіа-файл за посиланням, враховуючи тип завантаження.

    Args:
        url (str): Посилання на медіа-файл.
        download_type (str): Тип завантаження. 'video' або 'audio'.
    """
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': '%(title)s.%(ext)s',
        'merge_output_format': 'mp4',
    }

    if download_type == 'audio':
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
        print("\nЗавантажую аудіо...")
    else:
        print("\nЗавантажую відео...")

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nЗавантаження завершено!")
    except yt_dlp.utils.DownloadError as e:
        print(f"\nПомилка завантаження: {e}")
    except Exception as e:
        print(f"\nСталася непередбачена помилка: {e}")

def main():
    """Основна функція для взаємодії з користувачем."""
    print("Привіт! Цей скрипт завантажує відео або музику за посиланням.")
    
    url = input("Вставте посилання на медіа-файл: ")
    
    while True:
        choice = input("Що завантажити? Введіть 'v' для відео або 'a' для аудіо: ").lower()
        if choice == 'v':
            download_media(url, 'video')
            break
        elif choice == 'a':
            download_media(url, 'audio')
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")

if __name__ == "__main__":
    main()
