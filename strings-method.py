# Strings upper() method
city = "Abbottabad"
print(city.upper())

# Strings lower() method
country = "Pakistan"
print(country.lower())

# String title() Method: It capitalize the first word of the letter
fullname = "inam khan jadoon"
print(fullname.title())

# String strip() Method: Removes extra spaces from start and end
message = "   Welcome to Python Programming   "
print(message.strip())

# String replace() Method: he replace() method replaces a specific word or text with another word or text in a string.
course = "I am studying Java"
print(course.replace("Java", "Python"))

# String split() Method: The split() method divides a string into a list of smaller parts.
sentence = "Python is important for AI development"
words = sentence.split()
print(words)

# String join() Method: The join() method combines elements of a list into a single string using a specified separator.
word = ["Python", "is", "powerful"]
sentence= " ".join(word)
print(sentence)

# String find() Method: The find() method returns the index of the first occurrence of a specified word or character in a string.
message = "I am learning Artificial Intelligence"
print(message.find("Artificial"))

# String count() Method: The count() method returns the number of times a specified character or substring appears in a string.
text = "Python is easy. I love Python. Python is useful."
print(text.count("Python"))

# String startswith() Method: The startswith() method checks whether a string starts with a specified word or character and returns True or False.
message = "Artificial Intelligence is the future"
print(message.startswith("Artificial"))

# String endswith() Method: The endswith() method checks whether a string ends with a specified word or character and returns True or False.
website = "www.openai.com"
print(website.endswith(".com"))

# String Slicing: String slicing extracts a specific portion of a string using index positions.
language = "Artificial"
print(language[0:4])
 
# String Slicing — Negative Indexing: Negative indexing allows us to access characters in a string from right to left.
language = "Artificial"
print(language[-4:])

word = "programming"
print(word[-4:])

# Step Slicing: Step slicing allows us to skip characters while extracting a portion of a string.
# Syntax string[start:stop:step]
word= "artificial"
print(word[0:9:2])

# Reverse Slicing: Reverse slicing is used to read a string from right to left.
city = "Abbottabad"
print(city[::-1])

website = "www.openai.com"
print(website[4:10:1])