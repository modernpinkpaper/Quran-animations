# LET A SMALL HURT GO (script type 2: real-life role-play with a KIND CORRECTION). Surah An-Nur 24:22 (part of the verse: "let them pardon and overlook. Would you not like that Allah should forgive you?"). Audience: GENERAL.
# Dalia is hurt that a friend forgot her birthday and has muted the chat; Amina kindly shows the verse. ONE easy way: pick ONE small hurt and send ONE kind message today (for small hurts only). Lina is made up. Quran only, no hadith, no rulings: we only say what the verse says.
# Each scene: lines (who, text, emotion, gap-before[, spoken-text-if-different]), shots, cards (id, start, end), pops, phones (id, start, end). No 1 or 2 word English sentences for the cloned voices. Voice emotions allowed: deadpan, dramatic, excited, happy, laugh, neutral, sad, shock, smug, stern, sweet, tired, worried.
TOTAL = None
SCENES = [
 dict(id='open', set='room', pre=0.12, post=0.4, lines=[
   ('DALIA', "Lina forgot my birthday again, so I'm not texting her first.", 'stern', 0.5),
   ('DALIA', "I muted her chat. If she wants me, she can say sorry.", 'stern', 2.4),
   ('AMINA', "Hey, you've been staring at that chat for an hour.", 'sweet', 2.6),
   ('DALIA', "It's not a big deal. I just don't care anymore.", 'sad', 0.6),
   ('AMINA', "That sounds like it really hurt. Can I show you something from the Quran?", 'sweet', 0.6)],
  shots=[('twoShot', 0), ('daliaCu2', 'L0+3.0'), ('daliaCu', 'L1'), ('aminaCuS', 'L2'), ('daliaCu2', 'L3'), ('pushAminaS', 'L4')], cards=[], pops=[],
  phones=[('chat', 0.4, 'L0+3.2'), ('bday', 'L1-0.2', 'L1+3.8')]),
 dict(id='verse', set='room', pre=0.5, post=0.5, lines=[
   ('AMINA', "Chapter twenty-four, verse twenty-two. Let's read it together.", 'neutral', 0),
   ('AMINA', "Let them pardon and overlook. Would you not like Allah to forgive you?", 'sweet', 0.4),
   ('AMINA', "We all hope to be forgiven. So we forgive first, even the small things.", 'sweet', 0.5),
   ('DALIA', "I do want Allah to forgive me.", 'sad', 0.6)],
  shots=[('lowAmina', 0), ('verseZoom', 'L1'), ('aminaLow', 'L2'), ('daliaCu2', 'L3-0.1'), ('twoShot', 'L3+1.2')], cards=[], pops=[], phones=[('quran', 'L1-0.1', 'L2-0.3')]),
 dict(id='habit', set='room', pre=0.5, post=0.5, lines=[
   ('AMINA', "Here's your easy way. Pick one small hurt, and send one kind message today.", 'sweet', 0),
   ('DALIA', "Okay. I'll text her: I missed you, dinner Friday?", 'neutral', 0.5),
   ('DALIA', "No speech, and no sorry first. Just small and kind.", 'happy', 3.0),
   ('AMINA', "And you'll feel lighter, whatever she says.", 'sweet', 0.6)],
  shots=[('daliaMed', 0), ('aminaLow', 'L1-0.2'), ('daliaCu', 'L1+0.8'), ('daliaCu2', 'L2'), ('aminaCu', 'L3')], cards=[('copy', 'L0+3.8', 'L1+1.4')], pops=[], phones=[('send', 'L1+1.5', 'L2-0.1')]),
 dict(id='close', set='room', pre=0.6, post=1.6, lines=[
   ('AMINA', "Try it today, before the hurt grows.", 'sweet', 0),
   ('DALIA', "Okay. One small hurt, one kind message.", 'happy', 0.6)],
  shots=[('aminaCu', 0), ('daliaMed', 'L1-0.2'), ('finalPull', 'L1+0.8')], cards=[('recap', 0.3, 'E')], pops=[], phones=[]),
]
