# pip install pydub
# pip install audioop-lts
from pydub import AudioSegment

original = AudioSegment.from_wav("beat.wav")
# print(type(original))
# print(original)

# reverse audio
# reversed = original.reverse()
# reversed.export('')

# increase volume
# reversed = reversed + 15

# slice audio into 2 seconds
# first_two = original[0:2000]
# first_two.export("first_two.wav")

# print(len(original))

# merged = original + reversed
# merged = original + AudioSegment.silent(1000) + reversed
# merged = original * 2 + AudioSegment.silent(1000) + reversed
# merged.export('merged.wav')

