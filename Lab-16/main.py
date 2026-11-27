# Reading response: Digital data is information that is not easily interpreted by an individual but instead relies on machines to interpret, process, and alter it. 

#The open reporter reports a file object, which we then store in variable f using the = operator.
def read_file(filename):
  """Returns the text contained in file with given filename."""
  f = open(filename, "r")
  text = f.read()
  return text


def izzle(word):
	""" Returns the izzle translation of a word."""
	word_list = [word[i] for i in range(len(word))]
	new_word = ""
	for i in range(len(word_list)):
		if word_list[len(word_list) - (i + 1)] in ['a', 'e', 'i', 'o', 'u']:
			new_word = word_list[:len(word_list) - (i + 1)]
			new_word += "izzle"
			return "".join(new_word)
	return word


# How do we choose how something is sorted when using the "sorted" function in Python? 
  #sort can take an optional input called key which tells the sorted function how to sort. 


def top_n_words(counts, n):
    """Returns the top n words by count. For example:

    top_n_words({'and': 5, 'on': 1, 'Vegetables': 5, 'Budget': 1, 'to': 1, 'Fruit': 1, 'a': 2, 'Clean': 1, 'Fruits': 1, 'Store': 1, 'at': 1}, 2)

    would return ["and", "Vegetables"].

    In the case of a tie, it doesn't matter which words are chosen to break the tie."""
   # sort by frequency
    sorted_list = sorted(counts, key = counts.get, reverse = True)
    return sorted_list[:n] # grab the first n values
    

def print_top_n_words(counts, n):
    """Prints the top n words along with their counts. For example:

    print_top_n_words({'and': 5, 'on': 1, 'Vegetables': 5, 'Budget': 1, 'to': 1, 'Fruit': 1, 'a': 2, 'Clean': 1, 'Fruits': 1, 'Store': 1, 'at': 1}, 2)

    would print:
    and 5
    Vegetables 5"""
    top_n_list = top_n_words(counts, n)
    final_print = ""
    for i in range(n):
      final_print += top_n_list[i] + " " + str(counts[str(top_n_list[i])])+ " \n"
    print(final_print) 
# top_n_words(counts,n) --> ["Vegetables", "and"]

def apply_language_game(text, language_game):
    """Takes a text and a language_game function as inputs"""
    """ Returns the language game function applied to every word of the text. """
    words_list = text.split() # splits the text into a list of individual words
    print(words_list)
    new_text = "" # new text that will be returned

    for i in range(len(words_list)): # for each index in the words list
      print(words_list[i])
      word = words_list[i] # each word in the words list
      #new_text = new_text.join(language_game(word)) # adds the word that has has language_game applied to it to the new_text
      new_text += language_game(word) + " "

    #return new_text # returns the text that has the words that have had language_game applied to them
    return new_text