import regex
emoji_cipher = {
    'a': '🍎', 'b': '🐝', 'c': '🐱', 'd': '🐶', 'e': '🦅', 'f': '🐸',
    'g': '🦒', 'h': '🏠', 'i': '🍦', 'j': '🕹️', 'k': '🔑', 'l': '🦁',
    'm': '🌝', 'n': '🎶', 'o': '🐙', 'p': '🅿️', 'q': '❓', 'r': '🤖',
    's': '🐍', 't': '🌴', 'u': '☂️', 'v': '🎻', 'w': '🌊', 'x': '❌',
    'y': '🛳️', 'z': '⚡',


    '0': '0️⃣', '1': '1️⃣', '2': '2️⃣', '3': '3️⃣', '4': '4️⃣',
    '5': '5️⃣', '6': '6️⃣', '7': '7️⃣', '8': '8️⃣', '9': '9️⃣',

    '.': '🔸', ',': '🔹', '?': '❓', '!': '❗',
    ':': '⏰', ';': '🧭', '"': '💬',
    '(': '👐', ')': '🙌', '-': '➖', 
    '+': '➕', '=': '🟰', '/': '➗', '\\': '🛡️',
    '@': '📧', '#': '🎯', '$': '💵', '%': '📊',
    '&': '🤝', '*': '🌟', '[': '🧱', ']': '🧱',
    '{': '🧩', '<': '🔽', '>': '🔼',
    '^': '🎩', '`': '📎', '~': '🌪️',


    ' ': '⬜'
}
def encode_emoji(text):
    text=text.lower()
    result=""
    for char in text:
        if char in emoji_cipher:
            result+=emoji_cipher[char]
        else:
            print(f"Error this character does not exist in emoji: {char}")
            result+=char
    return result
def decrypt_emoji(text):
    rev_emoji_cipher={v: k for k,v in emoji_cipher.items()}
    res=""
    grapheme=regex.findall(r'\X',text)#unicode:A single emoji can be made up of multiple unicode unlike a character which is made up of only one unicode and while reading a emoji text one unicode is read at a time so there can be issue while decrypting which is why i used regularexpression to include all unicode in a single emoji to be read at once.
    for emo in grapheme:
        if emo in rev_emoji_cipher:
            res+=rev_emoji_cipher[emo]
        else:
            print(f"Error this emoji does not reprensent anything: {emo}")
            res+=emo
    return res
if __name__=='__main__':
    try:
        num=int(input("Enter 1.Encrypt \n2.Decrypt: "))
    except ValueError:
        print("Enter 1 or 2")
        exit()
    text=input("Enter string: ")
    if(num==1):
        print(f"Encrypted: {encode_emoji(text)}")
    elif(num==2):
        print(f"Decrypted: {decrypt_emoji(text)}")
    