# 3 THINGS THE QURAN TEACHES ABOUT FORGIVING (DEEP LESSON: conflict, main verse, word study, same idea in other verses, daily life, reflection). An-Nur 24:22 (main), Aal-Imran 3:134, Ash-Shura 42:40, Fussilat 41:34. Audience: GENERAL.
# Amina teaches (comforting voice), Dalia learns. Mara plays the sister, the friend and the coworker in the acted situations. Quran only, no hadith, no rulings, no tafsir: we only say what the verses say.
# Each scene: lines (who, text, emotion, gap-before[, spoken-text-if-different]), shots (camera name, start), cards (card id, start, end).
# Arabic words are written {ar:...} in the spoken text (5th field): spoken in Arabic by the same character voice. Lines for the cloned voices are never 1 or 2 word sentences.
# shot/card time: number = seconds from scene start | 'L1' = when line 1 starts | 'L1+0.5' | 'E-1.0' = 1s before scene end | 'E' = scene end
TOTAL = None
SCENES = [
 dict(id='open', set='room', pre=0.12, post=0.4, lines=[
   ('DALIA', "My sister said something harsh to me at dinner, in front of everyone.", 'sad', 0),
   ('DALIA', "I keep replaying it. I can't let it go.", 'sad', 0.5),
   ('AMINA', "That is a heavy thing to carry. The Quran gives us three things for this exact moment.", 'sweet', 0.45),
   ('DALIA', "Honestly, I just want her to say sorry first.", 'stern', 0.5),
   ('AMINA', "I know. Let's start with why we forgive at all. Listen.", 'sweet', 0.4)],
  shots=[('daliaHook', 0), ('aminaCuS', 'L2'), ('daliaCu2', 'L3'), ('pushAminaS', 'L4')], cards=[]),
 dict(id='verse', set='room', pre=0.5, post=2.0, lines=[
   ('AMINA', "Chapter twenty-four, verse twenty-two.", 'neutral', 0),
   ('AMINA', "Let them pardon, and let them overlook.", 'sweet', 0.4),
   ('AMINA', "Would you not like that Allah should forgive you?", 'sweet', 0.5),
   ('DALIA', "That question really got me.", 'sad', 0.8),
   ('AMINA', "Look at who it speaks to. People who had sworn to stop helping their relatives.", 'sweet', 0.6),
   ('AMINA', "Even then, it says pardon and overlook. We keep our good, and we let go of the grudge.", 'sweet', 0.5),
   ('DALIA', "So even when it hurts, we keep doing good?", 'neutral', 0.7),
   ('AMINA', "We forgive, hoping that Allah forgives us.", 'sweet', 0.5)],
  shots=[('lowAmina', 0), ('verseZoom', 'L1'), ('aminaCu', 'L2'), ('daliaCu2', 'L3-0.1'), ('orbitTwo', 'L4'), ('aminaLow', 'L5'), ('daliaCu', 'L6-0.1'), ('aminaCu', 'L7')],
  cards=[('v2422', 0.2, 'L4'), ('refrain', 'L7', 'E')]),
 dict(id='words', set='room', pre=0.5, post=0.4, lines=[
   ('AMINA', "Two phrases to know. Say them with me. First: let them pardon, and let them overlook.", 'neutral', 0, "Two phrases to know. Say them with me. First: let them pardon, and let them overlook. {ar:وَلْيَعْفُوا۟ وَلْيَصْفَحُوٓا۟}."),
   ('DALIA', "Walya'fu walyasfahu.", 'neutral', 0.35, "{ar:وَلْيَعْفُوا۟ وَلْيَصْفَحُوٓا۟}."),
   ('AMINA', "Pardon means you let the wrong go. Overlook means you stop going back to it.", 'sweet', 0.4),
   ('AMINA', "Second: would you not like that Allah should forgive you?", 'neutral', 0.5, "Second: would you not like that Allah should forgive you? {ar:أَلَا تُحِبُّونَ أَن يَغْفِرَ ٱللَّهُ لَكُمْ}."),
   ('DALIA', "Ala tuhibbuna an yaghfira Allahu lakum.", 'neutral', 0.35, "{ar:أَلَا تُحِبُّونَ أَن يَغْفِرَ ٱللَّهُ لَكُمْ}."),
   ('AMINA', "You just said the Quran's own words about forgiving.", 'sweet', 0.4),
   ('DALIA', "It feels different when I say it myself.", 'happy', 0.6)],
  shots=[('pushAmina', 0), ('daliaCu', 'L1-0.1'), ('aminaLow', 'L2'), ('wordZoom', 'L3-0.1'), ('daliaCu2', 'L4-0.1'), ('aminaCu', 'L5'), ('daliaMed', 'L6-0.2')],
  cards=[('w_pardon', 'L0+3.0', 'L3-0.2'), ('w_forgive', 'L3-0.1', 'L5-0.2')]),
 dict(id='bridge', set='room', pre=0.5, post=0.4, lines=[
   ('DALIA', "But how do I do this with my sister, in real life?", 'worried', 0),
   ('AMINA', "The Quran shows us three steps in three more verses. Let's watch each one happen.", 'sweet', 0.5)],
  shots=[('daliaMed', 0), ('aminaLow', 'L1'), ('pushAmina', 'L1+2.0')], cards=[]),
 dict(id='act1', set='room', pre=0.6, post=0.5, lines=[
   ('MARA', "You always make the rice too salty. Honestly, why do you even try?", 'stern', 0),
   ('DALIA', "That hurt. I'm going to take a breath before I answer.", 'sad', 0.6),
   ('AMINA', "One: HOLD. The Quran praises people who restrain their anger and pardon the people.", 'neutral', 0.5),
   ('AMINA', "And it says: Allah loves the doers of good.", 'sweet', 0.4),
   ('DALIA', "Give me a moment, and then we can talk.", 'neutral', 0.6)],
  shots=[('v1Wide', 0), ('v1Mara', 'L0+0.4'), ('v1Dalia', 'L1'), ('v1Push', 'L2'), ('v1Dalia', 'L3'), ('v1Wide', 'L4')], cards=[('step1', 'L2+0.4', 'E')]),
 dict(id='act2', set='park', pre=0.6, post=0.5, lines=[
   ('DALIA', "I felt hurt when you forgot my birthday.", 'sad', 0),
   ('MARA', "I'm so sorry. I had a hard week, and I forgot.", 'worried', 0.6),
   ('AMINA', "Two: REPAIR. The Quran says whoever pardons and makes things right, their reward is with Allah.", 'neutral', 0.5),
   ('DALIA', "Thank you for telling me. Let's get dinner on Friday.", 'happy', 0.6),
   ('AMINA', "Forgiving and fixing go together. Talk, forgive, and make it right.", 'sweet', 0.5)],
  shots=[('p2Wide', 0), ('p2Dalia', 'L0+0.3'), ('p2Mara', 'L1'), ('p2Wide', 'L2'), ('p2Dalia', 'L3'), ('p2Orbit', 'L4')], cards=[('step2', 'L2+0.4', 'E')]),
 dict(id='act3', set='store', pre=0.6, post=0.5, lines=[
   ('MARA', "You're late again. I did your part, as usual.", 'stern', 0),
   ('DALIA', "You're right, and thank you for covering for me. Can I help with the rest?", 'sweet', 0.6),
   ('MARA', "Oh. Thanks. I'm just stressed today.", 'worried', 0.6),
   ('AMINA', "Three: ANSWER BETTER. The Quran says to answer with what is better.", 'neutral', 0.5),
   ('AMINA', "And the one who was an enemy can become like a devoted friend.", 'sweet', 0.4)],
  shots=[('s3Wide', 0), ('s3Mara', 'L0+0.3'), ('s3Dalia', 'L1'), ('s3Mara', 'L2'), ('s3Orbit', 'L3'), ('s3Dalia', 'L4')], cards=[('step3', 'L3+0.4', 'E')]),
 dict(id='reflect', set='room', pre=0.5, post=0.4, lines=[
   ('AMINA', "Which of the three is hardest for you right now?", 'sweet', 0),
   ('DALIA', "Holding my anger. I answer too fast.", 'worried', 0.8),
   ('AMINA', "Then start there. Next time, take one slow breath before you answer.", 'sweet', 0.5),
   ('DALIA', "And after that, I pardon the small things, and make the big ones right.", 'neutral', 0.6)],
  shots=[('aminaCu', 0), ('daliaCu2', 'L1-0.1'), ('aminaLow', 'L2'), ('twoShot', 'L3')], cards=[]),
 dict(id='close', set='room', pre=0.7, post=1.8, lines=[
   ('AMINA', "Quick check. Can you name the three?", 'sweet', 0),
   ('DALIA', "Hold my anger, repair with a kind talk, and answer better.", 'happy', 2.2),
   ('AMINA', "And why do we forgive?", 'sweet', 0.45),
   ('DALIA', "Because I hope that Allah forgives me.", 'happy', 0.6),
   ('AMINA', "These are for everyday hurts. If someone is truly harming you, stay safe and ask a trusted person for help.", 'sweet', 0.55),
   ('AMINA', "Try one this week. Seven days, one small act of forgiving.", 'sweet', 0.5),
   ('DALIA', "Okay. I'll start with my sister tonight.", 'sweet', 0.6)],
  shots=[('aminaCu', 0), ('daliaMed', 'L1-0.2'), ('twoShot', 'L2'), ('daliaCu2', 'L3-0.1'), ('aminaCu', 'L4'), ('aminaLow', 'L5'), ('finalPull', 'L6+0.4')], cards=[('recap', 'L5-0.4', 'E')]),
]
