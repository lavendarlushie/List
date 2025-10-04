def match_words(words):
    ctr=0
    List=[]
    for word in words :
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            List.append(word)

    print("List of words with first and last characters same :",List)
    return ctr

count= match_words(["abc","cfc","xyz","aba","1221"])
print("Number of words with same alphabet : ",count)