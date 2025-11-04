import random 
import string 
 
def generate_random_string(length=3): 
    return ''.join(random.choices(string.ascii_lowercase, k=length)) 
 
st = input("Enter message: ") 
words = st.split(" ") 
coding = input("Enter 1 for Coding or 0 for Decoding: ") 
coding = True if (coding == "1") else False 
 
if coding:   # Encoding 
    nwords = [] 
    for word in words: 
        if len(word) >= 3: 
            r1 = generate_random_string() 
            r2 = generate_random_string() 
            stnew = r1 + word[1:] + word[0] + r2 
            nwords.append(stnew) 
        else: 
            nwords.append(word[::-1]) 
    print("Encoded message:", " ".join(nwords)) 
 
else:   # Decoding 
    nwords = [] 
    for word in words: 
        if len(word) >= 3: 
            stnew = word[3:-3]  # remove first and last 3 chars 
            stnew = stnew[-1] + stnew[:-1]  # bring last char to front 
            nwords.append(stnew) 
        else: 
            nwords.append(word[::-1]) 
    print("Decoded message:", " ".join(nwords))