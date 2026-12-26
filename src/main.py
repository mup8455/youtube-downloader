from sys import argv
from pytube import YouTube

path = "./youtube-downloads"
link = argv[1]

yt = YouTube(link)

yt = yt.streams.get_highest_resolution()

yt.download(path)
