class Book:
    language = 'English'
    worn_down = False
    varieties = {}

    def __init__(self, genre, title, author, publication_year):
        self.genre = genre
        self.title = title
        self.author = author
        self.publication_year = publication_year

    def calculate_age(self):
        return 2018 - self.publication_year

    def outdated(self, age):
        if self.calculate_age() > age:
            self.worn_down = True
    
    
    def add_genres(self):
      if self.genre in Book.varieties:
        if [self.title, self.author] not in Book.varieties[self.genre]:
          Book.varieties[self.genre].append([self.title, self.author])
      else:
        Book.varieties[self.genre] = [[self.title, self.author]]


class UCBMFET:
  members = 173532
  topic = "memes"
  posts = {}
  
  def __init__(self, name):
    self.name = name
    self.activity = 0
    self.posts = 0
    self.member = True
    UCBMFET.members += 1

  def tag_your_friend_in_meme(self, friend):
    if isinstance(friend, UCBMFET):
      self.activity += 1
      return "@" + friend.name + " is in CS10!"
    else:
      return "You cannot tag someone in a meme if they are not a member of UCBMFET."
      
  def post_in_UCBMFET(self, title_of_post):
    if title_of_post in UCBMFET.posts:
      return "You have been banned for reposting a meme."
    else:
      UCBMFET.posts[title_of_post] = 0
      self.activity += 1
      self.posts += 1

  def like_a_post_in_UCBMFET(self, title_of_post):
    self.activity += 1
    if title_of_post in UCBMFET.posts:
      UCBMFET.posts[title_of_post] += 1 
      #UCBMFET.posts[title_of_post] = UCBMFET.posts.get[title_of_post] + 1 
      # increases the value of the key that corresponds to the post's title in the class attribute posts by 1
    return "Your total activity on UCBMFET is " + str(self.activity) + ". " + title_of_post + " is " + str(UCBMFET.posts[title_of_post])
