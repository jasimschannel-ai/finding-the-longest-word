words = ['panasonic', 'sansui', 'sony', 'fujitsu', 'toshiba']
longest = ""
for w in words:
    if len(w)>len(longest):
        longest = w
print(longest)