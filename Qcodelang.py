# Write a python program to translate a message into secrete code language.
#  Use the rules below to translate normal english into secrete code language.

# Coding:
# if: the word contains atleast 3 characters , remove the first letter and append it at the end 
# now append three random characters at the end and starting
# else:
#   simply reverse it
 

# Decoding:
# if: the word contains less than 3 characters, reverse it
# else:
#   remove 3 characters from starting and end then remove the last letter and append it at the start

st = input("Enter the message")
words = st.split(" ")
coding = input("1 for coding 0 for decoding")
coding = True if coding == 1 else False
if(coding):
    nwords = []
    for word in words:
        if(len(word)>=3):
            r1 = "dsf"
            r2 = "jkl"
            stnew = r1+word[1:]+word[0]+r2
            nwords.append(stnew)
        else:
            nwords.append(word[::-1])
    print(" ".join(nwords))
        
else:
    nwords = []
    for word in words:
        if(len(word)>=3):
            stnew = word[-4] + word[3:-4]
            nwords.append(stnew)
        else:
            nwords.append(word[::-1])
    print(" ".join(nwords))

        