def getvowels(name):
    vowels = "aeiouAEIOU"
    for character in name:
        if character in vowels:
            yield character

if __name__ == "__main__":
    name = input("Enter name: ")
    print("Vowels:", " ".join(getvowels(name)))
