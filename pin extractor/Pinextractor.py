#buat pin extractor pakai puisi
#build a pin extractor dari python curriculum freecodecamp bagian loops and sequences

def pin_extractor(puisi):
    secret_codes = []
    for puisis in puisi:
        secret_code = ''
        lines = puisis.strip().split('\n')
        for index, line in enumerate(lines):
            words = line.split()
            if len(words) > index:
                secret_code += str(len(words[index]))
            else:
                secret_code += '0'
        secret_codes.append(secret_code)
    return secret_codes

puisi = """
I watch the moon descend
When I close my eyes, memories return
And then I remember everything
The quiet moon is watching
Silence holds what matters
Dreams drift beyond the horizon
And stars will softly guide our journey
"""
print(pin_extractor([puisi]))