import re

# [] : Represent a character class
# ^  : Matches the begining
# $  : MAtches the end
# .  : Matches any character except newline
# ?  : Matches zero or one occurence
# |  : Means OR (matches with any of the characters)
# *  : Any number of occurences(including 0)
# {} : Indicate number of occunces of a preceding RE
# () : Enclose a group of REs
pattern = r"[A-Z]+yclone"
text = """
Larry Sanger and Jimmy Wales are the ones who 
started Wikipedia.[5][6] Wales is credited with
 defining the goals of the project.[7][8] Sanger
 created the strategy of using a cyclone Dyclone wiki to reach 
Wales' goal.[9] On January 10, 2001, Larry Sanger
 proposed on the Nupedia mailing list to create 
 a wiki as a "feeder" project for Nupedia.[10]
 """
match = re.search(pattern, text)  # if matches it stops
print(match)

matches = re.finditer(pattern, text)
for match in matches:
    print(match.span())  # kaha hai vo bata dega
    print(text[match.span()[0] : match.span()[1]])
