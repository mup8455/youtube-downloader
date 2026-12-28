from sys import argv

from pytube import YouTube


def main():
    path = "./youtube-downloads"
    link = argv[1]

    # Create YouTube object
    yt = YouTube(link)

    # Retrieve highest resolution from available streams
    video = yt.streams.get_highest_resolution()

    # Download video
    video.download(path)


if __name__ == "__main__":
    main()