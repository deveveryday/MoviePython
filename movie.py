
#drive.mount('/content/drive')
#google_drive_prefix = "/content/drive/MyDrive/cdai/csv/"

class Movie:
  def __init__(self, title):
    self.title = title
    self.synopsis = ""
    self.genre = ""
    self.year = 0
    self.director = ""
    self.label = ""
    self.watched_count = 0


  def __str__(self):
    return (self.title)