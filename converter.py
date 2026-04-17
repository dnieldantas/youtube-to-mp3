import yt_dlp
import os

while True:
    url = input("\nInsert your Youtube URL: ")
    name = input("\nFile name without extension: ")
    folder = input("\nSave to folder (leave blank for current folder): ")
    if folder:
        file_path = f'{folder}/{name}'
        os.makedirs(folder, exist_ok=True)
    else:
        file_path = name

    yt_dlp.YoutubeDL({
        'format': 'bestaudio',
        'outtmpl': f'{file_path}.%(ext)s',
        'postprocessors': [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3'}]
    }).download([url])

    if os.path.exists(f'{file_path}.mp3'):
        print(f'\n{name}.mp3 successfully saved.')
    else:
        print('\nSomething went wrong. MP3 not downloaded.')

    reset = input(f'\nConvert Again?\n\n[1] Yes\n[2] No\n\n')
    if reset == '2':
        break
