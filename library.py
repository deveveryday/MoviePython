import csv
class Library:
  def __init__(self):
    self.title = ""
    self.movies = []
    self.__current = ""
    self.__playing = False
    self.__current_index = 0
    self.__user_choice = 0


  def add(self, movie):
    for i in self.movies:
      if i.title.lower() == movie.title.lower():
        print("error", i.title, "já está na playlist")
        return False

    print(movie.title, "adicionado")
    self.movies.append(movie)


  def remove(self, movie):
    self.movies.pop(movie)


  def ask_choice(self):
    for i in enumerate(self.movies):
      if i[0] == 0:
        print("Opção ---- Filme")
      print(i[0], "--------", i[1].title)

    self.__user_choice = input("\nQual filme você quer assistir? Digite o número da opção desejada\n")



  def play(self):
    if not self.__playing:
      self.ask_choice()

    for i in enumerate(self.movies):
      if i[0] == int(self.__user_choice):
        self.__current = i[1]
        self.__playing = True
        i[1].watched_count += 1
        self.__current_index = int(self.__user_choice)

        print("playing --- ", i[1].title, i[1].watched_count)
        player_option = int(input(f"0 - para STOP\n1 - para PAUSE\n2 - para DESLIGAR\n"))
        if player_option == 0:
          self.stop()
        elif player_option == 1:
          self.pause()
        else:
          self.turn_off()


  def stop(self):
    self.__playing = False
    self.play()


  def pause(self):
    print("paused --- ", self.__current)
    player_option = int(input(f"0 - para STOP\n1 - para PLAY\n2 - para DESLIGAR\n"))

    if player_option == 0:
      self.__playing = False
      self.play()
    elif player_option == 1:
      self.__playing = True
      self.play()

  def show_items(self):
    the_list = []
    for i in self.movies:
      print(i.title)


  def turn_off(self):
    self.__playing = False


  def watch_report(self):
    for movie in self.movies:
      print(f"{movie.title} [assistido {movie.watched_count} {'vez' if movie.watched_count == 1 else 'vezes'}]")

  def export_csv(self, filename):
    try:
      with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["title", "synopsis", "genre", "year", "director", "label", "watched_count"])
        for movie in self.movies:
          writer.writerow([movie.title, movie.synopsis, movie.genre, movie.year, movie.director, movie.label, movie.watched_count])
      print(f"Filmes exportados com sucesso para '{filename}'")
    except Exception as e:
      print(f"Erro ao exportar: {e}")

  def import_csv(self, filename):
    try:
      with open(filename, 'r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
          movie = Movie(row["title"])
          movie.synopsis = row.get("synopsis", "")
          movie.genre = row.get("genre", "")
          movie.year = int(row.get("year", 0))
          movie.director = row.get("director", "")
          movie.label = row.get("label", "")
          movie.watched_count = int(row.get("watched_count", 0))
          self.add(movie)
      print(f"Filmes importados com sucesso de '{filename}'")
    except Exception as e:
      print(f"Erro ao importar: {e}")

