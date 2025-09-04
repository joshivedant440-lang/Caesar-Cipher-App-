import string

al = {ch: i for i, ch in enumerate(string.ascii_lowercase, start=1)}
rev_al = {i: ch for ch, i in al.items()}



# def caesarencrypt(text, key):
#     result=[]
#     for ch in text:
#         if ch in al:   
#             shift=al[ch]+key
#             if shift >26:
#                 shift-=26
#             result.append(rev_al[shift])
#         else:

#             result.append(rev_al[shift])
#     return "".join(result)

# def caesardecrypt(text, key):
#     result = []
#     for ch in text:
#         if ch in al: 
#             shift = al[ch] - key
#             if shift < 1:
#                 shift += 26
#             result.append(rev_al[shift])
#         else:
            
#             result.append(ch)
#     return "".join(result)

def caesarencrypt(text, key):
    result = []
    for ch in text.lower():
        if ch in al: 
            shift = al[ch] + key
            if shift > 26:
                shift -= 26
            result.append(rev_al[shift])
        else:
            result.append(ch)   # keep unchanged
    return "".join(result)


def caesardecrypt(text, key):
    result = []
    for ch in text.lower():
        if ch in al:
            shift = al[ch] - key
            if shift < 1:
                shift += 26
            result.append(rev_al[shift])
        else:
            result.append(ch)   # keep unchanged
    return "".join(result)


