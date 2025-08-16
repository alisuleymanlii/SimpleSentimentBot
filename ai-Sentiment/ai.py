from textblob import TextBlob

print("Sadə sentiment botuna xos geldiniz")
print("Cix yazaraq süni intellektdən çıxa bilərsiz.")


while True:
    metn = input("Mətn daxil edin: ")
    if metn.lower() == "cix":
        print("Dayandirildi")
        break

    blob = TextBlob(metn)
    polarity = blob.sentiment.polarity 
    faiz = round(polarity * 100, 2)

    if polarity > 0:
        print(f"Müsbet | {faiz}\n")
    elif polarity < 0:
        print(f"Menfi | {faiz}\n")
    else:
        print(f"Neytral | {faiz}\n")
