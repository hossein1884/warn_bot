bad=["خر", "حیوان", "احمق", "نادان","گاو", "بی‌شعور", "کثافت", "لاشی", "جاکش",
    "بیناموس", "حرومزاده","fuck", "shit", "cunt", "whore", "slut", "bastard", "idiot", "moron",
    "nigga", "nigger", "fag", "faggot", "douchebag", "retard","کافر","شیطان", "یهود"]

with open("badwords.txt","w","utf-8") as f:

    for i in bad:
        f.write(str(i)+" ")