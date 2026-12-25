# Script format (Gemini TTS)

The user pastes each block into AI Studio's speech generator: STYLE into the Style field, TEXT into the text field, the
same voice for every block. Tell them so in Bangla the first time.

## Shape
1. `টাইটেল:` the question people would search.
2. 9 to 10 blocks, about 125 to 175 Bangla words in all (delivered videos: 56 to 72 s at 2.1 to 2.4 words per second).
3. Block 1: a question that catches "আপনি". No greeting, no intro.
4. Blocks 2-3: stakes and the first piece of how it works.
5. Middle: a quiz with 2 or 3 options and "তিন, দুই, এক!".
6. Then the answer, the why, a story or test that proves it, what to do.
7. Last block: like and subscribe, then one warm or playful spoken sentence tied back to the opening.
- Plain spoken Bangla. Write numbers as words when they are to be read aloud (উনিশশো চুয়ান্ন).
- STYLE in English: the voice, pace ("brisk pace, no long pauses") and the feeling for that block, naming the word to
  stress. Pauses as `<short pause>`, `<long pause>`, `<laugh>` inside TEXT.
- Put the source links under the script.

## Real delivered script (video 6, 70 s)
```
টাইটেল: বিমানের জানালা গোল কেন?

[ব্লক ১]
STYLE: Bengali (Bangladesh) young YouTube storyteller, brisk pace, no long pauses. Curious, teasing.
TEXT: বিমানে আপনার পাশের জানালাটা যদি চৌকো হতো, সাহস করে বসতেন?

[ব্লক ২]
STYLE: Same voice, serious, building tension, brisk. Stress "মাঝ আকাশে".
TEXT: উনিশশো চুয়ান্ন সালে, দুনিয়ার প্রথম যাত্রীবাহী জেট, কমেট, দুইবার মাঝ আকাশে ভেঙে পড়ল। মারা গেলেন ছাপ্পান্ন জন।

[ব্লক ৩]
STYLE: Clear, lively explainer. Stress "বেলুনের মতো".
TEXT: আকাশে বিমানের ভেতরে বাতাস চেপে রাখা হয়। তাই ওড়ার সময় বিমানের গা বেলুনের মতো একটু ফোলে, নামলে চুপসে যায়।

[ব্লক ৪]
STYLE: Friendly, everyday example, brisk.
TEXT: এই টানটা গিয়ে ভিড় করে কোণায়। চিপসের প্যাকেট যেমন ছোট্ট খাঁজ থেকেই ফড়ফড় করে ছিঁড়ে যায়!

[ব্লক ৫]
STYLE: Energetic quiz host, fast countdown, very short gaps.
TEXT: এবার কুইজ! প্রথম ফাটলটা ধরেছিল কোথায়? যাত্রীর জানালায়, নাকি ছাদের ওপর অ্যান্টেনার জানালায়? <short pause> তিন, দুই, এক!

[ব্লক ৬]
STYLE: Excited reveal. Stress "ছাদের ওপরে".
TEXT: ছাদের ওপরে! অনেকে ভাবেন যাত্রীর জানালা, আসলে তা না। তবে দোষটা একই, চৌকোমতো কোণা।

[ব্লক ৭]
STYLE: Dramatic, detective tone, brisk.
TEXT: ইঞ্জিনিয়াররা আস্ত একটা কমেটের বডি পানির ট্যাংকে ডুবিয়ে বারবার চাপ দিলেন। ফেটে গেল ঠিক এক চৌকোমতো জানালার কোণা থেকে!

[ব্লক ৮]
STYLE: Satisfied, clear, slightly slower on the first sentence.
TEXT: গোল কোণায় টানটা এক জায়গায় জমতে পারে না, চারপাশ দিয়ে সহজে সরে যায়। তাই এখন যাত্রীবাহী বিমানের জানালা গোলমতো।

[ব্লক ৯]
STYLE: Casual, smiling, warm ending.
TEXT: ভালো লাগলে লাইক দিন, সাবস্ক্রাইব করুন। আর পরের বার জানালার পাশে বসলে, গোল কোণাটাকে একটা ধন্যবাদ দিয়েন!
```

## Real delivered script (video 3, 56 s)
```
টাইটেল: চোরাবালিতে পড়লে বাঁচবেন কীভাবে?

[ব্লক ১]
STYLE: Bengali (Bangladesh) YouTube storyteller, same young voice, brisk pace, no long pauses. Urgent and alarmed, strong warning on "খবরদার".
TEXT: চোরাবালিতে পা আটকে গেছে? খবরদার, টেনে তুলতে যাবেন না!

[ব্লক ২]
STYLE: Brisk, amazed. Stress "মাঝারি গাড়ি".
TEXT: কারণ, সেকেন্ডে মাত্র এক সেন্টিমিটার করে পা তুলতেও প্রায় একটা মাঝারি গাড়ি তোলার মতো জোর লাগে!

[ব্লক ৩]
STYLE: Quick, clear explanation, lively.
TEXT: চোরাবালি হলো বালি আর পানির ফাঁদ। পা পড়লেই গলে যায়, তারপর জমাট বেঁধে পা চেপে ধরে।

[ব্লক ৪]
STYLE: Energetic quiz host, fast countdown, very short gaps.
TEXT: বলুন তো, আপনি কি পুরো তলিয়ে যাবেন? <short pause> তিন, দুই, এক!

[ব্লক ৫]
STYLE: Excited reveal on "না", then confident and reassuring.
TEXT: না! চোরাবালি শরীরের চেয়ে প্রায় দ্বিগুণ ঘন। তাই সাধারণত কোমরের কাছাকাছিই থেমে যাবেন।

[ব্লক ৬]
STYLE: Calm but quick coach, one clear step at a time.
TEXT: বাঁচবেন কীভাবে? মাথা ঠান্ডা রাখুন, ভারী ব্যাগ ছুড়ে ফেলুন, আর পেছনে হেলে চিত হয়ে ভাসুন।

[ব্লক ৭]
STYLE: Calm, encouraging, steady pace.
TEXT: এবার পা ধীরে ধীরে নাড়ান। ফাঁকে পানি ঢুকে বাঁধন আলগা হবে। পা উঠলে আস্তে আস্তে শক্ত মাটিতে সরে যান।

[ব্লক ৮]
STYLE: Serious and grounded, then clear emergency advice.
TEXT: আসল বিপদ কিন্তু ধেয়ে আসা জোয়ার। তাই সঙ্গী টানাটানি না করে আগে ৯৯৯-এ ফোন দিক।

[ব্লক ৯]
STYLE: Casual, smiling, warm ending.
TEXT: কাজে লাগলে লাইক দিন, সাবস্ক্রাইব করুন। আর নদীর চরে পা ফেলবেন দেখেশুনে!
```
