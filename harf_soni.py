def harf_soni(matn, harf):
    sana=0
    for i in matn:
        if i == harf:
            sana+=1
    return sana

print(harf_soni("assalom", "s")) 


