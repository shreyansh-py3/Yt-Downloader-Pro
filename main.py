import os
from pytubefix import YouTube, Playlist
from pytubefix.cli import on_progress

DOWNLOAD_DIR = "downloads"


def clear():
    os.system("clear")


def banner():
    clear()
    print("""
╔════════════════════════════════════════════════════════════════════╗
║                      YT DOWNLOADER PRO                           ║
║                                                                  ║
║  Made by Shreyansh Shrivas                                       ║
║  GitHub: github.com/62vf                                         ║
╚════════════════════════════════════════════════════════════════════╝
""")


def ensure_download_dir():
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def get_streams(yt, mode):
    if mode == "1":
        return list(
            yt.streams.filter(
                progressive=True,
                file_extension="mp4"
            ).order_by("resolution").desc()
        )

    elif mode == "2":
        return list(
            yt.streams.filter(
                only_audio=True
            ).order_by("abr").desc()
        )

    elif mode == "3":
        return list(
            yt.streams.filter(
                only_video=True
            ).order_by("resolution").desc()
        )

    return []


def choose_stream(streams):
    print("\nAvailable Streams\n")
    print("-" * 60)

    for i, stream in enumerate(streams, start=1):

        quality = stream.resolution or stream.abr

        try:
            size = round(stream.filesize / (1024 * 1024), 2)
        except:
            size = "?"

        print(
            f"{i}. "
            f"{quality} | "
            f"{stream.mime_type} | "
            f"{size} MB"
        )

    while True:
        try:
            choice = int(input("\nSelect stream: "))

            if 1 <= choice <= len(streams):
                return streams[choice - 1]

            print("Invalid choice.")

        except ValueError:
            print("Enter a valid number.")


def download_single_video():

    try:
        url = input("\nEnter Video URL: ").strip()

        print("\nFetching video info...\n")

        yt = YouTube(
            url,
            on_progress_callback=on_progress
        )

        print("=" * 70)
        print(f"Title      : {yt.title}")
        print(f"Author     : {yt.author}")
        print(f"Views      : {yt.views:,}")
        print(f"Duration   : {yt.length} sec")
        print("=" * 70)

        print("\nDownload Mode\n")
        print("1. Video + Audio")
        print("2. Audio Only")
        print("3. Video Only")

        mode = input("\nSelect Mode: ").strip()

        streams = get_streams(yt, mode)

        if not streams:
            print("\nNo streams found.")
            input("\nPress Enter...")
            return

        stream = choose_stream(streams)

        ensure_download_dir()

        print("\nDownloading...\n")

        file_path = stream.download(
            output_path=DOWNLOAD_DIR
        )

        print("\nDownload Complete")
        print(f"Saved to: {file_path}")

    except Exception as e:
        print(f"\nError: {e}")

    input("\nPress Enter to continue...")


def download_playlist():

    try:
        url = input("\nEnter Playlist URL: ").strip()

        playlist = Playlist(url)

        print(f"\nPlaylist : {playlist.title}")
        print(f"Videos   : {len(playlist.video_urls)}")

        print("\nDownload Mode\n")
        print("1. Video + Audio")
        print("2. Audio Only")
        print("3. Video Only")

        mode = input("\nSelect Mode: ").strip()

        ensure_download_dir()

        for index, video_url in enumerate(
            playlist.video_urls,
            start=1
        ):

            try:

                print(
                    f"\n[{index}/{len(playlist.video_urls)}]"
                )

                yt = YouTube(
                    video_url,
                    on_progress_callback=on_progress
                )

                print(f"\nDownloading: {yt.title}")

                streams = get_streams(yt, mode)

                if not streams:
                    print("Skipped (no stream found)")
                    continue

                stream = streams[0]

                stream.download(
                    output_path=DOWNLOAD_DIR
                )

                print("Completed")

            except Exception as e:
                print(f"Failed: {e}")

        print("\nPlaylist Download Complete")

    except Exception as e:
        print(f"\nError: {e}")

    input("\nPress Enter to continue...")


def main():

    while True:

        banner()

        print("1. Download Video")
        print("2. Download Playlist")
        print("3. Exit")

        choice = input("\nSelect Option: ").strip()

        if choice == "1":
            download_single_video()

        elif choice == "2":
            download_playlist()

        elif choice == "3":

            print("""
╔════════════════════════════════════╗
║        Thanks for using!           ║
║                                    ║
║      github.com/62vf               ║
╚════════════════════════════════════╝
""")
            break

        else:
            print("\nInvalid option.")
            input("\nPress Enter...")


if __name__ == "__main__":
    main()